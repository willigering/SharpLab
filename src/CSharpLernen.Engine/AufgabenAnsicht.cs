using System.Text.RegularExpressions;

namespace CSharpLernen.Engine;

/// <summary>Ein Beispiel „Eingabe → Ausgabe“, das vor dem ersten Lauf sichtbar ist.</summary>
public sealed record AufgabenBeispiel(string Eingabe, string Ausgabe);

/// <summary>
/// Die Teile der Aufgabenansicht: „Deine Aufgabe“, „Beispiele“ und „Das wird geprüft“.
/// Importierte Aufgaben ohne eigene Angaben (ID mit „import-“) zeigen weiter ihren vollen Text, ohne abgeleitete Teile.
/// </summary>
public sealed class AufgabenAnsicht
{
    public bool Gegliedert { get; init; }
    /// <summary>Arbeitsauftrag in Markdown.</summary>
    public string Auftrag { get; init; } = "";
    public IReadOnlyList<AufgabenBeispiel> Beispiele { get; init; } = Array.Empty<AufgabenBeispiel>();
    /// <summary>Pflicht: Das muss stimmen, damit die Aufgabe als gelöst zählt.</summary>
    public IReadOnlyList<string> Pflicht { get; init; } = Array.Empty<string>();
    /// <summary>Empfehlungen: Hinweise zum Code, die eine richtige Ausgabe nicht verhindern.</summary>
    public IReadOnlyList<string> Empfehlungen { get; init; } = Array.Empty<string>();
    public string Varianten { get; init; } = "";

    public static AufgabenAnsicht Bauen(Aufgabe a)
    {
        bool import = a.Id.StartsWith("import-", StringComparison.Ordinal);
        if (import && a.Arbeitsauftrag.Length == 0)
            return new AufgabenAnsicht { Auftrag = a.Aufgabentext };

        if (!string.IsNullOrWhiteSpace(a.Pruefcode))
            return new AufgabenAnsicht
            {
                Gegliedert = true,
                Auftrag = a.Arbeitsauftrag.Length > 0 ? a.Arbeitsauftrag : a.Aufgabentext,
                Pflicht = new[]
                {
                    "Die App untersucht deine Klassen automatisch: Namen, Datentypen, Sichtbarkeit und Parameter müssen zur Vorgabe passen.",
                    "Danach erzeugt sie Objekte, ruft deine Methoden auf und vergleicht die Ergebnisse.",
                },
                Empfehlungen = a.Anforderungen.Where(r => !r.Pflicht && !string.IsNullOrWhiteSpace(r.Meldung)).Select(r => r.Meldung).Distinct().ToList(),
                Varianten = "Was du oberhalb deiner Klassen zum Ausprobieren schreibst, beachtet die Prüfung nicht. Andere richtige Lösungswege zählen genauso.",
            };

        var tests = a.Tests.Where(t => t != null).ToList();
        // Bis zu vier Fälle. Bei mehr Tests: zuerst ein typischer Fall, dann Fälle mit anderem Ergebnis (Fehleingaben, leere Eingabe).
        var kandidaten = tests.Where(t => AufgabenPruefer.Normalisieren(t.Erwartet).Length > 0).ToList();
        var auswahl = new List<Testfall>();
        if (kandidaten.Count <= 4) auswahl.AddRange(kandidaten);
        else
        {
            var gesehen = new HashSet<string>(StringComparer.Ordinal);
            foreach (var t in kandidaten)
                if (auswahl.Count < 4 && gesehen.Add(AufgabenPruefer.Normalisieren(t.Erwartet))) auswahl.Add(t);
            foreach (var t in kandidaten)
                if (auswahl.Count < 4 && !auswahl.Contains(t)) auswahl.Add(t);
        }
        var beispiele = auswahl.Select(t => new AufgabenBeispiel(
            t.Eingabe.Count == 0 ? "" : string.Join("\n", t.Eingabe.Select(e => e.Length == 0 ? "(leere Zeile)" : e)),
            AufgabenPruefer.Normalisieren(t.Erwartet))).ToList();

        var pflicht = new List<string>();
        int n = Math.Max(1, tests.Count);
        pflicht.Add(n == 1
            ? "Die Ausgabe stimmt mit dem Beispiel überein."
            : $"Die Ausgabe stimmt in allen {n} Testfällen" + (tests.Any(t => t.Eingabe.Count > 0) ? " (jeweils mit anderen Eingaben)." : "."));
        if (a.Vergleich == "lenient" && tests.Any(t => t.Eingabe.Count > 0))
            pflicht.Add("Eine Frage vor der Eingabe, zum Beispiel „Zahl:“, ist erlaubt. Geprüft werden nur die geforderten Zeilen.");
        pflicht.AddRange(a.Anforderungen.Where(r => r.Pflicht && !string.IsNullOrWhiteSpace(r.Meldung)).Select(r => r.Meldung).Distinct());
        var empfehlungen = a.Anforderungen.Where(r => !r.Pflicht && !string.IsNullOrWhiteSpace(r.Meldung)).Select(r => r.Meldung).Distinct().ToList();

        return new AufgabenAnsicht
        {
            Gegliedert = true,
            Auftrag = a.Arbeitsauftrag.Length > 0 ? a.Arbeitsauftrag : a.Aufgabentext,
            Beispiele = beispiele,
            Pflicht = pflicht,
            Empfehlungen = empfehlungen,
            Varianten = "Wie du es löst, ist deine Sache: Andere richtige Lösungswege zählen, solange die Pflichtpunkte erfüllt sind.",
        };
    }
}
