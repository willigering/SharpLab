using System.Text;
using System.Text.RegularExpressions;
using Microsoft.CodeAnalysis;
using Microsoft.CodeAnalysis.CSharp;
using Microsoft.CodeAnalysis.CSharp.Syntax;

namespace CSharpLernen.Engine;

public sealed class Pruefergebnis
{
    public bool Bestanden { get; init; }
    /// <summary>Kurze Zusammenfassung, z. B. "Richtig!" oder "Noch nicht ganz …".</summary>
    public string Titel { get; init; } = "";
    /// <summary>Ausführliche Erklärung (mehrzeilig).</summary>
    public string Details { get; init; } = "";
    public Laufergebnis? Lauf { get; init; }
    public int? FehlerTest { get; init; }
    public string? ErwarteteAusgabe { get; init; }
    public string? TatsaechlicheAusgabe { get; init; }
    public IReadOnlyList<string>? Eingabe { get; init; }
    /// <summary>Alle Ausgabetests stimmen (unabhängig davon, ob das Lernziel im Code erfüllt ist).</summary>
    public bool AusgabeBestanden { get; init; }
    /// <summary>Pflichtbestandteile des Codes (z. B. die geforderte Methode) fehlen: nur dann false.</summary>
    public bool LernzielErfuellt { get; init; } = true;
}

/// <summary>Prüft eine Aufgabe: Code mit den Test-Eingaben ausführen und die Ausgabe vergleichen.</summary>
public static class AufgabenPruefer
{
    public static TimeSpan Zeitlimit { get; set; } = TimeSpan.FromSeconds(5);

    public static async Task<Pruefergebnis> PruefenAsync(Aufgabe aufgabe, string code, CancellationToken abbruch = default)
    {
        var r = await PruefenKernAsync(aufgabe, code, abbruch).ConfigureAwait(false);

        // Anforderungen an den Code. Pflichtanforderungen gehören zum Lernziel: Stimmt nur die Ausgabe, ist die Aufgabe
        // noch nicht gelöst. Alle anderen sind Hinweise: Stimmt die Ausgabe, gilt die Aufgabe als gelöst.
        // Automatische Aufgabenbeschreibungen dürfen insbesondere Kommentar-Lernziele nicht erfüllen.
        string eigenerCode = AufgabenKommentar.OhneKopf(code);
        string ohneKommentare = OhneKommentare(eigenerCode);
        bool Fehlt(Anforderung a) => !AnforderungErfuellt(a, a.MitKommentaren ? eigenerCode : ohneKommentare);
        var fehlendePflicht = aufgabe.Anforderungen.Where(a => a.Pflicht && Fehlt(a))
            .Select(a => a.Meldung).Where(m => !string.IsNullOrWhiteSpace(m)).Distinct().ToList();
        var fehlend = aufgabe.Anforderungen.Where(a => !a.Pflicht && Fehlt(a))
            .Select(a => a.Meldung).Where(m => !string.IsNullOrWhiteSpace(m)).Distinct().ToList();
        if (r.Lauf?.Ausgang == Ausgang.Abgebrochen) return r;
        bool ausgabeOk = r.Bestanden;

        if (ausgabeOk && fehlendePflicht.Count > 0)
        {
            string anzahl = Math.Max(1, aufgabe.Tests.Count) > 1 ? "Alle Ausgabetests bestanden." : "Der Ausgabetest ist bestanden.";
            return new Pruefergebnis
            {
                Bestanden = false, AusgabeBestanden = true, LernzielErfuellt = false, Lauf = r.Lauf,
                Titel = "Die Ausgabe stimmt, das Lernziel fehlt noch",
                Details = anzahl + " " + string.Join(" ", fehlendePflicht)
                          + "\n\nGelöst ist die Aufgabe erst, wenn auch dieser Teil im Code steht. Es ist egal, wie du ihn genau umsetzt."
                          + (fehlend.Count > 0 ? "\n\nAußerdem ein Hinweis:\n" + string.Join("\n", fehlend.Select(m => "• " + m)) : ""),
            };
        }
        if (!ausgabeOk && fehlendePflicht.Count > 0)
            r = new Pruefergebnis
            {
                Bestanden = false, AusgabeBestanden = false, LernzielErfuellt = false, Titel = r.Titel, Lauf = r.Lauf, FehlerTest = r.FehlerTest,
                ErwarteteAusgabe = r.ErwarteteAusgabe, TatsaechlicheAusgabe = r.TatsaechlicheAusgabe, Eingabe = r.Eingabe,
                Details = r.Details + "\n\nAußerdem verlangt die Aufgabe:\n" + string.Join("\n", fehlendePflicht.Select(m => "• " + m)),
            };
        if (fehlend.Count == 0) return ausgabeOk ? Mit(r, ausgabe: true) : r;

        // Nur Ausgabe fest eingetippt oder Startcode unverändert? Dann bleibt die Anforderung eine echte Hürde.
        string rest = OhneFesteAusgaben(code);
        if (r.Bestanden && (rest.Trim().Length == 0 || rest == OhneFesteAusgaben(aufgabe.Startcode)))
            return new Pruefergebnis { Bestanden = false, AusgabeBestanden = true, Titel = "Noch nicht ganz", Details = fehlend[0] };

        string liste = string.Join("\n", fehlend.Select(m => "• " + m));
        if (r.Bestanden)
            return new Pruefergebnis
            {
                Bestanden = true, AusgabeBestanden = true, Titel = r.Titel, Lauf = r.Lauf,
                Details = r.Details + "\n\nDeine Ausgabe stimmt, deshalb zählt die Aufgabe als gelöst. Nur noch ein Hinweis zum Code:\n" + liste,
            };
        return new Pruefergebnis
        {
            Bestanden = false, Titel = r.Titel, Lauf = r.Lauf, FehlerTest = r.FehlerTest, ErwarteteAusgabe = r.ErwarteteAusgabe,
            TatsaechlicheAusgabe = r.TatsaechlicheAusgabe, Eingabe = r.Eingabe, LernzielErfuellt = fehlendePflicht.Count == 0,
            Details = r.Details + "\n\nHinweis zum Code:\n" + liste,
        };
    }

    static Pruefergebnis Mit(Pruefergebnis r, bool ausgabe) => new()
    {
        Bestanden = r.Bestanden, AusgabeBestanden = ausgabe, Titel = r.Titel, Details = r.Details, Lauf = r.Lauf, FehlerTest = r.FehlerTest,
        ErwarteteAusgabe = r.ErwarteteAusgabe, TatsaechlicheAusgabe = r.TatsaechlicheAusgabe, Eingabe = r.Eingabe,
    };

    static bool AnforderungErfuellt(Anforderung anforderung, string code)
    {
        try { return Regex.Matches(code, anforderung.Muster, RegexOptions.None, TimeSpan.FromMilliseconds(100)).Count >= Math.Max(1, anforderung.Mindestens); }
        catch (RegexMatchTimeoutException) { return false; }
    }

    /// <summary>
    /// Code ohne Kommentare und ohne Console.Write/WriteLine-Zeilen, die nur feste Texte oder Zahlen ausgeben.
    /// Gleicht der Code danach dem Startcode, hat jemand nur die Ausgabe eingetippt statt zu programmieren.
    /// </summary>
    internal static string OhneFesteAusgaben(string code)
    {
        var wurzel = CSharpSyntaxTree.ParseText(code ?? "").GetRoot();
        bool Fest(SyntaxNode n)
        {
            if (n is not ExpressionStatementSyntax { Expression: InvocationExpressionSyntax aufruf }) return false;
            string name = aufruf.Expression.ToString().Replace("System.", "").Replace(" ", "");
            if (name != "Console.WriteLine" && name != "Console.Write") return false;
            return aufruf.ArgumentList.Arguments.All(a => a.Expression is LiteralExpressionSyntax
                || (a.Expression is InterpolatedStringExpressionSyntax i && !i.Contents.OfType<InterpolationSyntax>().Any()));
        }
        var entfernen = wurzel.DescendantNodes()
            .Where(n => n is GlobalStatementSyntax g ? Fest(g.Statement) : Fest(n) && n.Parent is not GlobalStatementSyntax)
            .ToList();
        var rest = entfernen.Count > 0 ? wurzel.RemoveNodes(entfernen, SyntaxRemoveOptions.KeepNoTrivia)! : wurzel;
        return string.Concat(rest.DescendantTokens().Select(t => t.Text + " "));
    }

    static async Task<Pruefergebnis> PruefenKernAsync(Aufgabe aufgabe, string code, CancellationToken abbruch)
    {
        if (!string.IsNullOrWhiteSpace(aufgabe.Pruefcode))
            return await PruefprogrammAsync(aufgabe, code, abbruch).ConfigureAwait(false);
        var tests = aufgabe.Tests.Count > 0 ? aufgabe.Tests : new List<Testfall> { new() };
        Laufergebnis? letzterLauf = null;
        var schoenheit = new List<string>();
        for (int i = 0; i < tests.Count; i++)
        {
            var t = tests[i];
            var lauf = await ProzessAusfuehrer.AusfuehrenAsync(code, new Laufoptionen
            {
                Eingabe = t.Eingabe,
                Zeitlimit = Zeitlimit,
                Abbruch = abbruch,
            }).ConfigureAwait(false);
            letzterLauf = lauf;

            string testName = tests.Count > 1 ? $"Test {i + 1} von {tests.Count}" : "Test";
            string eingabeText = t.Eingabe.Count > 0 ? $"\nEingabe beim {testName}: {string.Join(" | ", t.Eingabe)}" : "";

            switch (lauf.Ausgang)
            {
                case Ausgang.Kompilierfehler:
                    return new Pruefergebnis
                    {
                        Bestanden = false, Titel = "Dein Code hat noch Fehler", Lauf = lauf,
                        Details = "Der Compiler meldet Fehler – siehe Liste unten. Klick auf einen Fehler, um zur Zeile zu springen.",
                    };
                case Ausgang.Abgebrochen:
                    return new Pruefergebnis { Bestanden = false, Titel = "Prüfung abgebrochen", Lauf = lauf };
                case Ausgang.Intern:
                    return new Pruefergebnis
                    {
                        Bestanden = false, Titel = "Interner Fehler von C#Lab", Lauf = lauf,
                        Details = (lauf.FehlerText ?? "C#Lab konnte das Programm nicht starten.") + "\nDein Code wurde nicht verändert.",
                    };
                case Ausgang.Erfolg:
                    break;
                default:
                    return new Pruefergebnis
                    {
                        Bestanden = false, Titel = "Fehler beim Ausführen", Lauf = lauf, FehlerTest = i, Eingabe = t.Eingabe,
                        Details = (lauf.FehlerText ?? "") + (lauf.FehlerZeile is int z ? $" (Zeile {z})" : "")
                                  + (lauf.Tipp != null ? "\nTipp: " + lauf.Tipp : "") + eingabeText,
                        TatsaechlicheAusgabe = lauf.Ausgabe, ErwarteteAusgabe = t.Erwartet,
                    };
            }

            var vergleich = Vergleichen(t.Erwartet, lauf.Ausgabe, aufgabe.Vergleich == "lenient", GrossKleinWichtig(aufgabe), SatzzeichenWichtig(aufgabe));
            if (!vergleich.Gleich)
            {
                return new Pruefergebnis
                {
                    Bestanden = false, Titel = "Noch nicht ganz", Lauf = lauf, FehlerTest = i, Eingabe = t.Eingabe,
                    Details = vergleich.Erklaerung + eingabeText,
                    ErwarteteAusgabe = Normalisieren(t.Erwartet), TatsaechlicheAusgabe = Normalisieren(lauf.Ausgabe),
                };
            }
            if (vergleich.Schoenheitshinweis != null && !schoenheit.Contains(vergleich.Schoenheitshinweis))
                schoenheit.Add(vergleich.Schoenheitshinweis);
        }

        string lob = tests.Count > 1 ? $"Alle {tests.Count} Tests bestanden. Super gemacht!" : "Deine Ausgabe stimmt. Super gemacht!";
        if (schoenheit.Count > 0)
            lob = Schoenheitssprueche.Einleitung() + " " + schoenheit[0] + "\n" + Schoenheitssprueche.Abschluss();

        return new Pruefergebnis
        {
            Bestanden = true,
            AusgabeBestanden = true,
            Titel = "Richtig! 🎉",
            Details = lob,
            // Die Konsole zeigt genau diesen Lauf. Ohne Lauf bliebe die Ausgabe nach „Richtig!“ leer.
            Lauf = letzterLauf,
        };
    }

    /// <summary>
    /// Aufgaben mit Prüfprogramm (Prüfungsvorbereitung): Klassen per Reflection und Aufrufen prüfen statt Ausgaben zu vergleichen.
    /// Die Meldungen nennen, was noch nicht passt, aber nicht, wie man es schreibt.
    /// </summary>
    static async Task<Pruefergebnis> PruefprogrammAsync(Aufgabe aufgabe, string code, CancellationToken abbruch)
    {
        string gesamt = Pruefprogramm.Zusammenbauen(code, aufgabe.Pruefcode);
        int zeilen = Pruefprogramm.Zeilen(code);
        var lauf = await ProzessAusfuehrer.AusfuehrenAsync(gesamt, new Laufoptionen { Zeitlimit = Zeitlimit, Abbruch = abbruch }).ConfigureAwait(false);
        // Meldungen aus dem versteckten Prüfprogramm gehören nicht zum Code des Nutzers.
        var meldungen = lauf.Meldungen.Where(m => m.Zeile <= zeilen).ToList();
        var auswertung = Pruefprogramm.Auswerten(lauf.Ausgabe);
        if (lauf.Ausgang == Ausgang.Kompilierfehler && !meldungen.Any(m => !m.IstWarnung))
            meldungen.Insert(0, new CompilerMeldung(zeilen, 1, "CS1513", "Dein Code ist noch nicht vollständig.", "Oft fehlt am Ende eine schließende Klammer }. Zu jeder { gehört genau eine }."));
        var sauber = new Laufergebnis
        {
            Ausgang = lauf.Ausgang, Meldungen = meldungen, Ausgabe = auswertung.Ausgabe, FehlerText = lauf.FehlerText, FehlerTyp = lauf.FehlerTyp,
            FehlerZeile = lauf.FehlerZeile is int z && z <= zeilen ? z : null, Tipp = lauf.Tipp, Dauer = lauf.Dauer, EingabeAufgebraucht = lauf.EingabeAufgebraucht,
        };

        switch (lauf.Ausgang)
        {
            case Ausgang.Kompilierfehler:
                return new Pruefergebnis
                {
                    Bestanden = false, Titel = "Dein Code hat noch Fehler", Lauf = sauber,
                    Details = "Der Compiler meldet Fehler – siehe Liste unten. Klick auf einen Fehler, um zur Zeile zu springen.",
                };
            case Ausgang.Abgebrochen:
                return new Pruefergebnis { Bestanden = false, Titel = "Prüfung abgebrochen", Lauf = sauber };
            case Ausgang.Intern:
                return new Pruefergebnis
                {
                    Bestanden = false, Titel = "Interner Fehler von C#Lab", Lauf = sauber,
                    Details = (lauf.FehlerText ?? "C#Lab konnte das Programm nicht starten.") + "\nDein Code wurde nicht verändert.",
                };
            case Ausgang.Erfolg:
                break;
            default:
                return new Pruefergebnis
                {
                    Bestanden = false, Titel = "Fehler beim Ausführen", Lauf = sauber,
                    Details = (lauf.FehlerText ?? "") + (sauber.FehlerZeile is int fz ? $" (Zeile {fz})" : "") + (lauf.Tipp != null ? "\nTipp: " + lauf.Tipp : ""),
                };
        }

        if (auswertung.Bestanden == true)
            return new Pruefergebnis
            {
                Bestanden = true, AusgabeBestanden = true, Titel = "Richtig! 🎉", Lauf = sauber,
                Details = "Aufbau und Verhalten deiner Klassen passen zur Vorgabe. Super gemacht!",
            };
        return new Pruefergebnis
        {
            Bestanden = false, Titel = "Noch nicht ganz", Lauf = sauber,
            Details = auswertung.Bestanden == false ? auswertung.Meldung : "Die Prüfung ist nicht bis zum Ende gelaufen. Beendet dein Code das Programm vorzeitig?",
        };
    }

    public static string Normalisieren(string s) => string.Join("\n", Zeilen(s));

    /// <summary>Zeilenenden vereinheitlichen, Leerzeichen am Zeilenende und leere Zeilen am Anfang/Ende entfernen.</summary>
    public static List<string> Zeilen(string s)
    {
        var zeilen = (s ?? "").Replace("\r\n", "\n").Replace('\r', '\n').Split('\n').Select(z => z.TrimEnd()).ToList();
        while (zeilen.Count > 0 && zeilen[0].Length == 0) zeilen.RemoveAt(0);
        while (zeilen.Count > 0 && zeilen[^1].Length == 0) zeilen.RemoveAt(zeilen.Count - 1);
        return zeilen;
    }

    /// <summary>
    /// Gleich = bestanden. Schoenheitshinweis ist gesetzt, wenn die Ausgabe nur in Leerzeichen oder Leerzeilen
    /// vom Erwarteten abweicht: das zählt als richtig, der Nutzer wird nur freundlich darauf hingewiesen.
    /// </summary>
    public sealed record Vergleichsergebnis(bool Gleich, string Erklaerung, string? Schoenheitshinweis = null);

    /// <summary>
    /// Geht es in der Aufgabe selbst um Groß-/Kleinschreibung (z. B. ToUpper/ToLower)? Nur dann zählt sie als Fehler,
    /// sonst gibt es bei abweichender Schreibweise nur einen Hinweis.
    /// </summary>
    public static bool GrossKleinWichtig(Aufgabe aufgabe)
    {
        const string muster = @"To(Upper|Lower)|Is(Upper|Lower)|Gro(ß|ss)buchstab|Kleinbuchstab|Gro(ß|ss)geschrieben|Gro(ß|ss)schreib|Kleinschreib|\bGROSS\b|\bGROß\b";
        string text = aufgabe.Loesung + " " + aufgabe.Aufgabentext + " " + string.Join(" ", aufgabe.Anforderungen.Select(a => a.Muster));
        return Regex.IsMatch(text, muster);
    }

    /// <summary>
    /// Sind Satzzeichen in der Aufgabe selbst das Thema (Komma, Trennzeichen, Doppelpunkt …)? Dann zählen sie als Fehler;
    /// sonst darf jedes Satzzeichen fehlen oder anders sein.
    /// </summary>
    public static bool SatzzeichenWichtig(Aufgabe aufgabe) =>
        Regex.IsMatch(aufgabe.Aufgabentext, @"Komma|Trennzeichen|getrennt|Semikolon|Doppelpunkt|Bindestrich|Satzzeichen|Ausrufezeichen|Fragezeichen|Anführungszeichen|Klammer|\bPunkt\b");

    public static Vergleichsergebnis Vergleichen(string erwartet, string tatsaechlich, bool nachsichtig, bool grossKleinStreng = false, bool satzzeichenStreng = false)
    {
        var e = Zeilen(erwartet);
        var t = Zeilen(tatsaechlich);

        if (nachsichtig)
        {
            int pos = 0;
            string? schoenheit = null;
            for (int i = 0; i < e.Count; i++)
            {
                int gefunden = -1;
                for (int j = pos; j < t.Count; j++)
                    if (t[j].EndsWith(e[i], StringComparison.Ordinal) && (e[i].Length > 0 || t[j].Length == 0)) { gefunden = j; break; }
                if (gefunden < 0)
                {
                    // Nur Kleinigkeiten anders (Leerzeichen, Satzzeichen am Ende, Tippfehler)? Dann gilt es als richtig.
                    int locker = -1; string? lockerHinweis = null;
                    for (int j = pos; j < t.Count && locker < 0; j++)
                        if (LockerEndet(e[i], t[j], out lockerHinweis, grossKleinStreng, satzzeichenStreng)) locker = j;
                    if (locker >= 0)
                    {
                        schoenheit ??= $"In Zeile {i + 1} {lockerHinweis}";
                        pos = locker + 1;
                        continue;
                    }
                    string? aehnlich = t.Skip(pos).FirstOrDefault(z => z.Trim().EndsWith(e[i].Trim(), StringComparison.OrdinalIgnoreCase));
                    string extra = aehnlich != null ? $"\nÄhnlich ist deine Zeile «{aehnlich}» – achte auf Groß-/Kleinschreibung und Leerzeichen." : "";
                    return new(false, $"In deiner Ausgabe fehlt diese Zeile (Zeile {i + 1} der erwarteten Ausgabe):\n«{e[i]}»{extra}");
                }
                pos = gefunden + 1;
            }
            return new(true, "", schoenheit);
        }

        // Exakter Vergleich. Rein ästhetische Abweichungen (Leerzeichen, Leerzeilen, . statt !, kleine Tippfehler) zählen nicht als Fehler.
        if (!e.SequenceEqual(t))
        {
            var eOrig = e.Where(z => z.Length > 0).ToList();
            var tOrig = t.Where(z => z.Length > 0).ToList();
            if (eOrig.Count == tOrig.Count)
            {
                string? erste = null; bool alleOk = true;
                for (int i = 0; i < eOrig.Count && alleOk; i++)
                {
                    if (eOrig[i] == tOrig[i]) continue;
                    if (ZeileAehnlich(eOrig[i], tOrig[i], out string? h, true, grossKleinStreng, satzzeichenStreng)) erste ??= $"In Zeile {i + 1} {h}";
                    else alleOk = false;
                }
                if (alleOk) return new(true, "", erste ?? "Bei den Leerzeilen weicht deine Ausgabe vom Beispiel ab.");
            }
        }
        int n = Math.Max(e.Count, t.Count);
        for (int i = 0; i < n; i++)
        {
            if (i >= t.Count)
                return new(false, $"Deine Ausgabe ist zu kurz. Ab Zeile {i + 1} fehlt noch:\n«{e[i]}»" + (e.Count - i > 1 ? $" (und {e.Count - i - 1} weitere Zeile(n))" : ""));
            if (i >= e.Count)
                return new(false, $"Deine Ausgabe hat zu viele Zeilen. Zeile {i + 1} ist zu viel:\n«{t[i]}»");
            if (e[i] != t[i])
            {
                var sb = new StringBuilder();
                sb.Append($"Zeile {i + 1} stimmt nicht.\nErwartet:      «{e[i]}»\nDeine Ausgabe: «{t[i]}»");
                if (string.Equals(e[i], t[i], StringComparison.OrdinalIgnoreCase))
                    sb.Append("\nTipp: Achte auf Groß- und Kleinschreibung.");
                else if (OhneLeer(e[i]) == OhneLeer(t[i]))
                    sb.Append("\nTipp: Es unterscheiden sich nur Leerzeichen – achte genau auf die Abstände.");
                else if (string.Equals(OhneLeer(e[i]), OhneLeer(t[i]), StringComparison.OrdinalIgnoreCase))
                    sb.Append("\nTipp: Achte auf Leerzeichen sowie Groß- und Kleinschreibung.");
                else
                {
                    int k = 0;
                    while (k < e[i].Length && k < t[i].Length && e[i][k] == t[i][k]) k++;
                    if (k > 0) sb.Append($"\nDie ersten {k} Zeichen stimmen, danach weicht es ab.");
                }
                return new(false, sb.ToString());
            }
        }
        return new(true, "");
    }

    /// <summary>
    /// Ist die Zeile „fast richtig“? Erlaubt: Leerzeichen anders, am Ende . statt ! (oder umgekehrt, oder weggelassen)
    /// und ein kleiner Tippfehler in Wörtern. Streng bleiben: Zahlen, Groß-/Kleinschreibung, kurze Zeilen.
    /// </summary>
    internal static bool ZeileAehnlich(string erwartet, string tatsaechlich, out string? hinweis, bool mitBeispiel = true, bool grossKleinStreng = false, bool satzzeichenStreng = false)
    {
        hinweis = null;
        string e = OhneLeer(erwartet), t = OhneLeer(tatsaechlich);
        int ve = erwartet.Count(char.IsWhiteSpace), vt = tatsaechlich.Count(char.IsWhiteSpace);
        string leerHinweis = vt < ve ? "fehlt ein Leerzeichen" : vt > ve ? "ist ein Leerzeichen zu viel" : "sitzt ein Leerzeichen an einer anderen Stelle";
        string beispiel = mitBeispiel ? $" (Beispiel: «{erwartet}», bei dir: «{tatsaechlich}»)." : ".";
        if (e == t) { hinweis = leerHinweis + beispiel; return true; }

        // Satzzeichen (. , ! ? : ; Anführungszeichen, Klammern) dürfen überall fehlen oder anders sein.
        string e2 = OhneSatzzeichen(e, satzzeichenStreng), t2 = OhneSatzzeichen(t, satzzeichenStreng);
        if (e2.Length > 0 && string.Equals(e2, t2, StringComparison.Ordinal))
        {
            hinweis = "weicht ein Satzzeichen ab oder fehlt (zum Beispiel . , ! ?)" + beispiel;
            return true;
        }
        // Groß-/Kleinschreibung: nur ein Hinweis (außer die Aufgabe prüft sie selbst).
        if (!grossKleinStreng && e2.Length > 0 && string.Equals(e2, t2, StringComparison.OrdinalIgnoreCase))
        {
            hinweis = (string.Equals(e, t, StringComparison.OrdinalIgnoreCase)
                ? "weicht die Groß-/Kleinschreibung ab"
                : "weichen Groß-/Kleinschreibung und Satzzeichen ab") + beispiel;
            return true;
        }

        // Kleiner Tippfehler (auch vertauschte Buchstaben): Zahlen und Rechenzeichen müssen exakt gleich sein, sehr kurze Zeilen sind streng.
        if (e2.Length >= 5 && KeineBuchstaben(e2) == KeineBuchstaben(t2))
        {
            string a = e2, b = t2;
            // Bewusst knapp: Zu großzügig würden verschiedene Wörter (gültig/ungültig, Namen) als „Tippfehler“ durchgehen.
            int erlaubt = e2.Length > 24 ? 2 : 1;
            bool nurGrossKlein = string.Equals(e2, t2, StringComparison.OrdinalIgnoreCase);
            if (a != b && !nurGrossKlein && Abstand(a, b, erlaubt) <= erlaubt)
            {
                hinweis = "steckt ein kleiner Tippfehler" + beispiel;
                return true;
            }
        }
        return false;
    }

    /// <summary>Für den nachsichtigen Vergleich: endet die Zeile (vor einer Eingabeaufforderung) „fast“ wie erwartet?</summary>
    static bool LockerEndet(string erwartet, string zeile, out string? hinweis, bool grossKleinStreng = false, bool satzzeichenStreng = false)
    {
        hinweis = null;
        string e = OhneLeer(erwartet);
        if (e.Length == 0) return false;
        string t = OhneLeer(zeile);
        for (int laenge = Math.Min(t.Length, e.Length + 1); laenge >= Math.Max(1, e.Length - 2); laenge--)
        {
            string ende = t[^laenge..];
            if (ZeileAehnlich(erwartet, ende, out hinweis, mitBeispiel: false, grossKleinStreng: grossKleinStreng, satzzeichenStreng: satzzeichenStreng)) return true;
        }
        return false;
    }

    static readonly Regex Satzzeichen = new(@"[!?:;""'«»„“”‚‘’()\[\]…]|(?<!\d)[.,]|[.,](?!\d)");
    /// <summary>Entfernt Satzzeichen, außer Punkt/Komma zwischen Ziffern (Dezimalzahlen) – Zahlen bleiben damit unverändert.</summary>
    static string OhneSatzzeichen(string s, bool streng = false) => streng ? s.TrimEnd('.', '!') : Satzzeichen.Replace(s, "");
    /// <summary>Alles außer Buchstaben (Zahlen, Rechenzeichen, Satzzeichen): muss bei Tippfehler-Toleranz identisch sein.</summary>
    static string KeineBuchstaben(string s) => new(s.Where(c => !char.IsLetter(c)).ToArray());

    /// <summary>Editierabstand (Levenshtein plus vertauschte Nachbarbuchstaben = 1 Fehler), bricht ab, wenn er sicher über der Grenze liegt.</summary>
    static int Abstand(string a, string b, int grenze)
    {
        if (Math.Abs(a.Length - b.Length) > grenze) return grenze + 1;
        var d = new int[a.Length + 1, b.Length + 1];
        for (int i = 0; i <= a.Length; i++) d[i, 0] = i;
        for (int j = 0; j <= b.Length; j++) d[0, j] = j;
        for (int i = 1; i <= a.Length; i++)
            for (int j = 1; j <= b.Length; j++)
            {
                int kosten = a[i - 1] == b[j - 1] ? 0 : 1;
                d[i, j] = Math.Min(Math.Min(d[i - 1, j] + 1, d[i, j - 1] + 1), d[i - 1, j - 1] + kosten);
                if (i > 1 && j > 1 && a[i - 1] == b[j - 2] && a[i - 2] == b[j - 1])
                    d[i, j] = Math.Min(d[i, j], d[i - 2, j - 2] + 1);
            }
        return d[a.Length, b.Length];
    }

    static string OhneLeer(string s) => new(s.Where(c => !char.IsWhiteSpace(c)).ToArray());

    /// <summary>Code ohne Kommentare (für die Anforderungs-Prüfung).</summary>
    public static string OhneKommentare(string code)
    {
        var baum = CSharpSyntaxTree.ParseText(code ?? "");
        var sb = new StringBuilder();
        foreach (var token in baum.GetRoot().DescendantTokens())
        {
            sb.Append(token.Text);
            sb.Append(' ');
        }
        return sb.ToString();
    }
}
