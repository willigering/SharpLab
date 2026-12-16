using System.Diagnostics;
using System.Text;
using System.Text.Json;

namespace CSharpLernen.Engine;

/// <summary>
/// Führt Nutzerprogramme in einem eigenen Prozess aus. Das Übersetzen bleibt im (warmen) Hauptprozess,
/// im Kindprozess läuft nur das fertige Programm. Zeitüberschreitung und Abbruch beenden den ganzen Prozess,
/// auch wenn das Programm in einer Endlosschleife oder in einem blockierenden Aufruf hängt.
/// </summary>
public static class ProzessAusfuehrer
{
    /// <summary>Programm, das den Kindprozess startet (die App selbst oder ein Hilfsprogramm). null = im eigenen Prozess ausführen.</summary>
    public static string? Startdatei { get; set; }
    public static IReadOnlyList<string> Startargumente { get; set; } = new[] { LaufHost.Argument };

    /// <summary>Zusätzliche Wartezeit über das Zeitlimit hinaus, bevor der Prozess hart beendet wird.</summary>
    public static TimeSpan Gnadenfrist { get; set; } = TimeSpan.FromSeconds(3);

    public static Task<Laufergebnis> AusfuehrenAsync(string code, Laufoptionen? optionen = null)
        => AusfuehrenAsync(code, optionen, Startdatei, Startargumente);

    /// <summary>Wie oben, mit ausdrücklichem Ausführer (für Tests mit eigenem Hilfsprogramm).</summary>
    public static async Task<Laufergebnis> AusfuehrenAsync(string code, Laufoptionen? optionen, string? startdatei, IReadOnlyList<string> startargumente)
    {
        optionen ??= new Laufoptionen();
        if (startdatei == null) return await CodeAusfuehrer.AusfuehrenAsync(code, optionen).ConfigureAwait(false);

        var gesamt = Stopwatch.StartNew();
        Kompilat k;
        try { k = await Task.Run(() => CodeAusfuehrer.Kompilieren(code, waechter: true)).ConfigureAwait(false); }
        catch (Exception ex)
        {
            return new Laufergebnis { Ausgang = Ausgang.Kompilierfehler, Meldungen = new[] { new CompilerMeldung(0, 0, "INTERN", "Interner Fehler beim Übersetzen: " + ex.Message, null) } };
        }
        if (!k.Ok) return new Laufergebnis { Ausgang = Ausgang.Kompilierfehler, Meldungen = k.Meldungen, Dauer = gesamt.Elapsed };
        if (optionen.Abbruch.IsCancellationRequested) return new Laufergebnis { Ausgang = Ausgang.Abgebrochen, Meldungen = k.Meldungen };

        var start = new ProcessStartInfo(startdatei)
        {
            UseShellExecute = false,
            CreateNoWindow = true,
            RedirectStandardInput = true,
            RedirectStandardOutput = true,
            RedirectStandardError = true,
            StandardInputEncoding = new UTF8Encoding(false),
            StandardOutputEncoding = new UTF8Encoding(false),
        };
        foreach (var a in startargumente) start.ArgumentList.Add(a);

        Process prozess;
        try { prozess = Process.Start(start) ?? throw new InvalidOperationException("Prozess nicht gestartet."); }
        catch (Exception)
        {
            // Ohne Kindprozess bleibt das Programm benutzbar: Ausführung im eigenen Prozess.
            return await CodeAusfuehrer.AusfuehrenAsync(code, optionen).ConfigureAwait(false);
        }

        using (prozess)
        {
            var stderrTask = Task.Run(() => { try { return prozess.StandardError.ReadToEnd(); } catch { return ""; } });
            var ausgabe = new StringBuilder();
            Laufergebnis? ergebnis = null;
            string? hostFehler = null;
            var wartetAufEingabe = false;
            var rechenzeit = new Stopwatch();
            var eingabeSperre = new object();

            void Schreiben(object nachricht)
            {
                var zeile = JsonSerializer.Serialize(nachricht, LaufHost.Json);
                lock (eingabeSperre)
                {
                    try { prozess.StandardInput.WriteLine(zeile); prozess.StandardInput.Flush(); } catch { }
                }
            }

            Schreiben(new
            {
                pe = Convert.ToBase64String(k.Pe!),
                pdb = Convert.ToBase64String(k.Pdb!),
                zeitlimitMs = optionen.Zeitlimit.TotalMilliseconds,
                maxZeichen = optionen.MaxAusgabeZeichen,
                eingabe = optionen.Eingabe,
                interaktiv = optionen.InteraktiveEingabe != null,
            });

            var leser = Task.Run(() =>
            {
                try
                {
                    string? zeile;
                    while ((zeile = prozess.StandardOutput.ReadLine()) != null)
                    {
                        using var dok = JsonDocument.Parse(zeile);
                        var wurzel = dok.RootElement;
                        switch (wurzel.GetProperty("t").GetString())
                        {
                            case "start":
                                rechenzeit.Start();
                                optionen.BeiStart?.Invoke();
                                break;
                            case "aus":
                                var text = wurzel.GetProperty("x").GetString() ?? "";
                                lock (ausgabe) ausgabe.Append(text);
                                optionen.BeiAusgabe?.Invoke(text);
                                break;
                            case "clear":
                                lock (ausgabe) ausgabe.Clear();
                                optionen.BeiLoeschen?.Invoke();
                                break;
                            case "lies":
                                // Die Wartezeit auf den Menschen zählt nicht zur Rechenzeit.
                                wartetAufEingabe = true;
                                rechenzeit.Stop();
                                string? antwort = null;
                                try { antwort = optionen.InteraktiveEingabe?.Invoke(optionen.Abbruch); }
                                catch (OperationCanceledException) { }
                                Schreiben(new { eingabe = antwort });
                                wartetAufEingabe = false;
                                rechenzeit.Start();
                                break;
                            case "ende":
                                ergebnis = wurzel.GetProperty("r").Deserialize<Laufergebnis>(LaufHost.Json);
                                return;
                            case "fehler":
                                hostFehler = wurzel.GetProperty("x").GetString();
                                return;
                        }
                    }
                }
                catch (Exception ex) { hostFehler ??= ex.Message; }
            });

            var zeitUeberschritten = false;
            var abgebrochen = false;
            while (!leser.IsCompleted)
            {
                if (optionen.Abbruch.IsCancellationRequested) { abgebrochen = true; break; }
                if (!wartetAufEingabe && rechenzeit.Elapsed > optionen.Zeitlimit + Gnadenfrist) { zeitUeberschritten = true; break; }
                await Task.WhenAny(leser, Task.Delay(20)).ConfigureAwait(false);
            }

            if (!leser.IsCompleted || ergebnis == null)
            {
                BeendeBaum(prozess);
                try { await leser.WaitAsync(TimeSpan.FromSeconds(2)).ConfigureAwait(false); } catch { }
            }
            else
            {
                try { if (!prozess.WaitForExit(2000)) BeendeBaum(prozess); } catch { }
            }

            string teil;
            lock (ausgabe) teil = ausgabe.ToString();
            if (ergebnis != null && !abgebrochen && !zeitUeberschritten)
                return new Laufergebnis
                {
                    Ausgang = ergebnis.Ausgang, Meldungen = ergebnis.Meldungen.Count > 0 ? ergebnis.Meldungen : k.Meldungen,
                    Ausgabe = ergebnis.Ausgabe, FehlerText = ergebnis.FehlerText, FehlerTyp = ergebnis.FehlerTyp, FehlerZeile = ergebnis.FehlerZeile,
                    Tipp = ergebnis.Tipp, Dauer = ergebnis.Dauer, EingabeAufgebraucht = ergebnis.EingabeAufgebraucht,
                };
            if (abgebrochen)
                return new Laufergebnis { Ausgang = Ausgang.Abgebrochen, Ausgabe = teil, Meldungen = k.Meldungen, Dauer = gesamt.Elapsed, FehlerText = "Programm gestoppt." };
            if (zeitUeberschritten)
                return new Laufergebnis
                {
                    Ausgang = Ausgang.Zeitueberschreitung, Ausgabe = teil, Meldungen = k.Meldungen, Dauer = gesamt.Elapsed,
                    FehlerText = $"Dein Programm lief länger als {optionen.Zeitlimit.TotalSeconds:0} Sekunden und wurde gestoppt.",
                    Tipp = "Wahrscheinlich eine Endlosschleife oder ein Aufruf, der nie zurückkehrt: Ändert sich die Bedingung deiner Schleife irgendwann?",
                };
            string stderr = "";
            try { stderr = await stderrTask.WaitAsync(TimeSpan.FromSeconds(2)).ConfigureAwait(false); } catch { }
            string? einzelheit = ErsteZeile(stderr) ?? hostFehler;
            return new Laufergebnis
            {
                Ausgang = Ausgang.Intern, Ausgabe = teil, Dauer = gesamt.Elapsed, FehlerTyp = "INTERN",
                Meldungen = new[]
                {
                    new CompilerMeldung(0, 0, "INTERN",
                        "C#Lab konnte dein Programm nicht starten. Das liegt an C#Lab, nicht an deinem Code.",
                        "Dein Code wurde nicht verändert. Führ ihn noch einmal aus. Wenn es wieder passiert, ist das ein Fehler in C#Lab."),
                },
                FehlerText = "C#Lab konnte dein Programm nicht starten. Das liegt an C#Lab, nicht an deinem Code.",
                Tipp = einzelheit == null ? "Dein Code wurde nicht verändert. Führ ihn noch einmal aus." : "Technische Einzelheit: " + einzelheit,
            };
        }
    }

    static string? ErsteZeile(string? text)
    {
        if (string.IsNullOrWhiteSpace(text)) return null;
        foreach (var roh in text.Split('\n'))
        {
            string zeile = roh.Trim();
            if (zeile.Length == 0) continue;
            return zeile.Length <= 300 ? zeile : zeile[..300];
        }
        return null;
    }

    static void BeendeBaum(Process p)
    {
        try { if (!p.HasExited) p.Kill(entireProcessTree: true); } catch { }
    }
}
