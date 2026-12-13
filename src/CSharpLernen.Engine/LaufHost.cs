using System.Text;
using System.Text.Json;

namespace CSharpLernen.Engine;

/// <summary>
/// Die Seite des Kindprozesses: Er bekommt das fertig übersetzte Programm über die Standardeingabe,
/// führt es aus und meldet Ausgabe, Eingabewünsche und Ergebnis zeilenweise (JSON) auf der Standardausgabe.
/// Hängt das Nutzerprogramm, beendet der Elternprozess diesen Prozess samt Unterprozessen.
/// </summary>
public static class LaufHost
{
    /// <summary>Kommandozeilenargument, mit dem sich die App selbst als Ausführer startet.</summary>
    public const string Argument = "--sharplab-lauf";

    internal static readonly JsonSerializerOptions Json = new() { PropertyNameCaseInsensitive = true };

    sealed class Auftrag
    {
        public string Pe { get; set; } = "";
        public string Pdb { get; set; } = "";
        public double ZeitlimitMs { get; set; }
        public int MaxZeichen { get; set; }
        public List<string> Eingabe { get; set; } = new();
        public bool Interaktiv { get; set; }
    }

    public static int Hauptprogramm()
    {
        var utf8 = new UTF8Encoding(false);
        using var ein = new StreamReader(Console.OpenStandardInput(), utf8);
        using var aus = new StreamWriter(Console.OpenStandardOutput(), utf8) { AutoFlush = true, NewLine = "\n" };
        var sperre = new object();
        void Senden(object nachricht)
        {
            var zeile = JsonSerializer.Serialize(nachricht, Json);
            lock (sperre) aus.WriteLine(zeile);
        }

        try
        {
            var kopf = ein.ReadLine();
            if (kopf == null) return 2;
            var auftrag = JsonSerializer.Deserialize<Auftrag>(kopf, Json)!;
            var kompilat = new Kompilat { Ok = true, Pe = Convert.FromBase64String(auftrag.Pe), Pdb = Convert.FromBase64String(auftrag.Pdb) };

            Task<string?>? offeneZeile = null;
            string? Eingabe(CancellationToken token)
            {
                Senden(new { t = "lies" });
                offeneZeile ??= Task.Run(() => ein.ReadLine());
                try { offeneZeile.Wait(token); }
                catch (OperationCanceledException) { return null; }
                var zeile = offeneZeile.Result;
                offeneZeile = null;
                if (zeile == null) return null;
                using var dok = JsonDocument.Parse(zeile);
                return dok.RootElement.TryGetProperty("eingabe", out var e) && e.ValueKind == JsonValueKind.String ? e.GetString() : null;
            }

            var optionen = new Laufoptionen
            {
                Eingabe = auftrag.Eingabe,
                InteraktiveEingabe = auftrag.Interaktiv ? Eingabe : null,
                BeiAusgabe = s => Senden(new { t = "aus", x = s }),
                BeiLoeschen = () => Senden(new { t = "clear" }),
                Zeitlimit = TimeSpan.FromMilliseconds(auftrag.ZeitlimitMs),
                MaxAusgabeZeichen = auftrag.MaxZeichen,
            };
            Senden(new { t = "start" });
            var ergebnis = CodeAusfuehrer.Ausfuehren(kompilat, optionen);
            Senden(new { t = "ende", r = ergebnis });
        }
        catch (Exception ex)
        {
            Senden(new { t = "fehler", x = ex.GetType().Name + ": " + ex.Message });
            return 3;
        }
        // Ein hängender Thread des Nutzerprogramms darf das Beenden nicht verhindern.
        Environment.Exit(0);
        return 0;
    }
}
