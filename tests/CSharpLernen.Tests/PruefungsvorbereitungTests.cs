using System.Text;
using System.Text.Json;
using System.Text.RegularExpressions;
using CSharpLernen.Engine;
using Xunit;
using Xunit.Abstractions;

namespace CSharpLernen.Tests;

/// <summary>
/// Reiter „Prüfungsvorbereitung“: Klassen bauen nach Vorgabe. Jede Aufgabe wird wie in der App geprüft
/// (verstecktes Prüfprogramm mit Reflection). Musterlösung besteht, Startcode und typische Fehllösungen fallen durch.
/// </summary>
public class PruefungsvorbereitungTests
{
    readonly ITestOutputHelper log;
    public PruefungsvorbereitungTests(ITestOutputHelper log) => this.log = log;

    static readonly FreieAufgabenKatalog Katalog = FreieAufgabenLader.LadenPruefung();

    static string RohJson()
    {
        using var s = typeof(FreieAufgabenLader).Assembly.GetManifestResourceStream(FreieAufgabenLader.PruefungRessource)!;
        using var r = new StreamReader(s, Encoding.UTF8);
        return r.ReadToEnd();
    }

    static readonly Dictionary<string, List<string>> Fehlloesungen = LadeFehlloesungen();

    static Dictionary<string, List<string>> LadeFehlloesungen()
    {
        var d = new Dictionary<string, List<string>>();
        using var doc = JsonDocument.Parse(RohJson());
        foreach (var stufe in doc.RootElement.GetProperty("levels").EnumerateArray())
            foreach (var a in stufe.GetProperty("exercises").EnumerateArray())
                d[a.GetProperty("id").GetString()!] = a.TryGetProperty("wrong", out var w)
                    ? w.EnumerateArray().Select(x => x.GetString()!).ToList()
                    : new List<string>();
        return d;
    }

    public static IEnumerable<object[]> AlleAufgaben() => Katalog.Alle.Select(a => new object[] { a.Id });

    public static IEnumerable<object[]> AlleFehlloesungen() =>
        Fehlloesungen.SelectMany(kv => kv.Value.Select((_, i) => new object[] { kv.Key, i }));

    static Aufgabe Finde(string id) => Katalog.Alle.Single(a => a.Id == id);

    /// <summary>Willi will nie abgeschnittene Texte: Startcode passt ohne seitliches Scrollen in den Editor.</summary>
    [Fact]
    public void Startcode_hat_keine_ueberlangen_Zeilen()
    {
        var zuLang = new List<string>();
        foreach (var a in Katalog.Alle)
            foreach (var zeile in a.Startcode.Replace("\r", "").Split('\n'))
            {
                bool kommentar = zeile.TrimStart().StartsWith("//");
                if (zeile.Length > 80 || (kommentar && zeile.Length > 70))
                    zuLang.Add($"{a.Id} ({zeile.Length} Zeichen): {zeile.Trim()}");
            }
        Assert.True(zuLang.Count == 0, "Zu lange Startcode-Zeilen:\n" + string.Join("\n", zuLang));
    }

    [Fact]
    public void Katalog_ist_vollstaendig()
    {
        Assert.InRange(Katalog.Stufen.Count, 5, 8);
        Assert.True(Katalog.Alle.Count() >= 60, $"Nur {Katalog.Alle.Count()} Aufgaben, gewünscht sind mindestens 60.");
        var andereIds = KursLader.Laden().Lektionen.SelectMany(l => l.Aufgaben).Concat(FreieAufgabenLader.Laden().Alle).Select(a => a.Id).ToHashSet();
        foreach (var s in Katalog.Stufen)
        {
            Assert.False(string.IsNullOrWhiteSpace(s.Titel), s.Id);
            Assert.False(string.IsNullOrWhiteSpace(s.Beschreibung), s.Id);
            Assert.InRange(s.Aufgaben.Count, 8, 15);
            foreach (var a in s.Aufgaben)
            {
                Assert.Matches(@"^p[a-f]\d\d$", a.Id);
                Assert.DoesNotContain(a.Id, andereIds);
                Assert.False(string.IsNullOrWhiteSpace(a.Titel), a.Id + " Titel");
                Assert.False(string.IsNullOrWhiteSpace(a.Thema), a.Id + " Thema");
                Assert.False(string.IsNullOrWhiteSpace(a.Aufgabentext), a.Id + " Text");
                Assert.False(string.IsNullOrWhiteSpace(a.Tipp), a.Id + " Tipp");
                Assert.False(string.IsNullOrWhiteSpace(a.Loesung), a.Id + " Lösung");
                Assert.False(string.IsNullOrWhiteSpace(a.Startcode), a.Id + " Startcode");
                Assert.False(string.IsNullOrWhiteSpace(a.Pruefcode), a.Id + " Prüfprogramm");
                Assert.NotEmpty(Fehlloesungen[a.Id]);
            }
        }
        var ids = Katalog.Alle.Select(a => a.Id).ToList();
        Assert.Equal(ids.Count, ids.Distinct().Count());
        Assert.Equal(Katalog.Alle.Count(), Katalog.Alle.Select(a => a.Titel).Distinct().Count());
    }

    [Theory]
    [MemberData(nameof(AlleAufgaben))]
    public async Task Musterloesung_besteht(string id)
    {
        var a = Finde(id);
        var r = await AufgabenPruefer.PruefenAsync(a, a.Loesung);
        if (!r.Bestanden)
        {
            log.WriteLine(r.Titel + "\n" + r.Details);
            foreach (var m in r.Lauf?.Meldungen ?? Array.Empty<CompilerMeldung>()) log.WriteLine(m.Anzeige);
            log.WriteLine("Ausgabe:\n" + r.Lauf?.Ausgabe);
        }
        Assert.True(r.Bestanden, $"{id}: {r.Titel} – {r.Details} {string.Join("; ", r.Lauf?.Meldungen.Select(m => m.Anzeige) ?? Array.Empty<string>())}");
        // Die Musterlösung läuft auch allein (mit ihren Probezeilen oben) ohne Fehler.
        var lauf = await CodeAusfuehrer.AusfuehrenAsync(a.Loesung, new Laufoptionen { Zeitlimit = TimeSpan.FromSeconds(5) });
        Assert.True(lauf.Ausgang == Ausgang.Erfolg, $"{id}: Musterlösung allein: {lauf.Ausgang} {lauf.FehlerText} {string.Join("; ", lauf.Meldungen.Select(m => m.Anzeige))}");
        Assert.False(string.IsNullOrWhiteSpace(lauf.Ausgabe), id + ": Die Musterlösung soll beim Ausführen etwas zeigen.");
    }

    [Theory]
    [MemberData(nameof(AlleAufgaben))]
    public async Task Startcode_besteht_nicht(string id)
    {
        var a = Finde(id);
        var r = await AufgabenPruefer.PruefenAsync(a, a.Startcode);
        Assert.False(r.Bestanden, id + ": der Startcode darf die Aufgabe noch nicht lösen");
        // Kein Start mit roten Fehlern: Der Startcode übersetzt und lässt sich auch direkt ausführen.
        Assert.NotEqual(Ausgang.Kompilierfehler, r.Lauf?.Ausgang);
        Assert.Equal("Noch nicht ganz", r.Titel);
        var k = CodeAusfuehrer.Kompilieren(a.Startcode);
        Assert.True(k.Ok, id + ": Startcode soll sich direkt ausführen lassen: " + string.Join("; ", k.Meldungen.Select(m => m.Anzeige)));
    }

    [Theory]
    [MemberData(nameof(AlleFehlloesungen))]
    public async Task Typische_Fehlloesung_faellt_durch(string id, int nr)
    {
        var a = Finde(id);
        string code = Fehlloesungen[id][nr];
        var r = await AufgabenPruefer.PruefenAsync(a, code);
        Assert.NotEqual(Ausgang.Kompilierfehler, r.Lauf?.Ausgang);
        Assert.False(r.Bestanden, $"{id}: Fehllösung {nr + 1} wurde fälschlich akzeptiert");
        Assert.False(string.IsNullOrWhiteSpace(r.Details), id + ": Fehllösung ohne Rückmeldung");
        log.WriteLine($"{id} Fehllösung {nr + 1}: {r.Details}");
    }

    /// <summary>Rückmeldungen verraten nicht den fertigen Code (keine C#-Schlüsselwörter zum Abschreiben).</summary>
    [Theory]
    [MemberData(nameof(AlleFehlloesungen))]
    public async Task Rueckmeldung_verraet_keinen_Code(string id, int nr)
    {
        var r = await AufgabenPruefer.PruefenAsync(Finde(id), Fehlloesungen[id][nr]);
        foreach (var m in new[] { @"\bget\s*;", @"\bset\s*;", @"\bprivate\b", @"\boverride\b", @"\bvirtual\b", @"\babstract\b", @"\bstatic\b", @"\breturn\b", @"\bthis\b", @"\bbase\b", @"\{\s*get" })
            Assert.DoesNotMatch(m, r.Details);
    }

    [Fact]
    public async Task Leeres_Programm_meldet_fehlende_Klasse_verstaendlich()
    {
        var a = Katalog.Alle.First();
        var r = await AufgabenPruefer.PruefenAsync(a, "Console.WriteLine(\"Hallo\");");
        Assert.False(r.Bestanden);
        Assert.Contains("fehlt noch", r.Details);
        Assert.DoesNotContain(Pruefprogramm.FehlerMarke, r.Lauf!.Ausgabe);
        Assert.DoesNotContain(Pruefprogramm.OkMarke, r.Lauf!.Ausgabe);
    }

    [Fact]
    public async Task Kompilierfehler_zeigen_Zeilen_des_Nutzercodes()
    {
        var a = Katalog.Alle.First();
        var r = await AufgabenPruefer.PruefenAsync(a, "Console.WriteLine(\"x\");\npublic class Drucker\n{\n    public string Name { get; set; }\n    int x = ;\n}\n");
        Assert.Equal(Ausgang.Kompilierfehler, r.Lauf!.Ausgang);
        Assert.Contains(r.Lauf.Meldungen, m => m.Zeile == 5);
        Assert.All(r.Lauf.Meldungen, m => Assert.InRange(m.Zeile, 0, 6));
        // Fehlende schließende Klammer: Die Meldung zeigt auf den Nutzercode, nicht auf das Prüfprogramm.
        var r2 = await AufgabenPruefer.PruefenAsync(a, "public class Drucker\n{\n    public string Name { get; set; }\n");
        Assert.Equal(Ausgang.Kompilierfehler, r2.Lauf!.Ausgang);
        Assert.NotEmpty(r2.Lauf.Meldungen);
        Assert.All(r2.Lauf.Meldungen, m => Assert.InRange(m.Zeile, 0, 4));
    }

    [Fact]
    public async Task Eigene_Main_Methode_und_Probezeilen_stoeren_nicht()
    {
        var a = Finde("pa01");
        string code = "Console.WriteLine(\"oben\");\npublic class Drucker { public string Name { get; set; } public string Standort { get; set; } public int SeitenGesamt { get; set; } }\n"
                      + "class Programm { static void Main() { System.Console.WriteLine(\"main\"); } }\n";
        var r = await AufgabenPruefer.PruefenAsync(a, code);
        Assert.True(r.Bestanden, r.Details);
    }

    [Fact]
    public async Task Endlosschleife_im_Nutzercode_wird_abgebrochen()
    {
        var a = Finde("pa03");
        string code = "public class Raum { public string Nummer { get; set; } public int Plaetze { get; set; } public bool Beamer { get; set; }\n"
                      + "public string Beschreibung() { while (true) { } } }\n";
        AufgabenPruefer.Zeitlimit = TimeSpan.FromSeconds(2);
        try
        {
            var r = await AufgabenPruefer.PruefenAsync(a, code);
            Assert.False(r.Bestanden);
            Assert.Equal(Ausgang.Zeitueberschreitung, r.Lauf!.Ausgang);
        }
        finally { AufgabenPruefer.Zeitlimit = TimeSpan.FromSeconds(5); }
    }

    [Fact]
    public void Ansicht_zeigt_keine_Ausgabebeispiele()
    {
        foreach (var a in Katalog.Alle)
        {
            var v = AufgabenAnsicht.Bauen(a);
            Assert.Empty(v.Beispiele);
            Assert.NotEmpty(v.Pflicht);
        }
    }

    /// <summary>Rechtschreibung wie bei den freien Aufgaben, kein Bezug zu Lage, kein Name im Text.</summary>
    [Fact]
    public void Texte_sauber()
    {
        string[] ersatz =
        {
            @"\bfuer\b", @"\bueber", @"\bUeber", @"\b[Gg]roess", @"\b[Gg]ross\b", @"\bUebung", @"\b[Ll]oesung", @"\b[Nn]aechst", @"\b[Mm]oeglich",
            @"\bkoenn", @"\bmuess", @"\b[Zz]urueck", @"\b[Ww]aehl", @"\b[Ss]tueck", @"\b[Hh]oechst", @"\b[Zz]aehl", @"\b[Ll]aeng", @"\b[Pp]ruef",
            @"\bheisst\b", @"\bweiss\b", @"\b[Ss]chluessel", @"\bausser", @"\bgemaess", @"\b[Ff]uell", @"\b[Gg]aenge\b", @"\b[Pp]laetze\b",
        };
        var fehler = new List<string>();
        foreach (var s in Katalog.Stufen)
            Pruefe(s.Id, s.Titel + " " + s.Beschreibung);
        foreach (var a in Katalog.Alle)
        {
            string text = Regex.Replace(a.Aufgabentext, "```[\\s\\S]*?```", "CODE");
            text = Regex.Replace(text, "`[^`]*`", "CODE");
            Pruefe(a.Id, a.Titel + " " + a.Thema + " " + text + " " + a.Tipp);
            foreach (var teil in new[] { a.Aufgabentext, a.Loesung, a.Startcode, a.Pruefcode, a.Tipp })
            {
                if (Regex.IsMatch(teil, @"\bLage\b")) fehler.Add($"{a.Id}: Bezug zu Lage");
                if (Regex.IsMatch(teil, @"willi", RegexOptions.IgnoreCase)) fehler.Add($"{a.Id}: Name im Text");
            }
        }
        Assert.True(fehler.Count == 0, string.Join(Environment.NewLine, fehler));

        void Pruefe(string id, string text)
        {
            foreach (var m in ersatz)
                if (Regex.IsMatch(text, m)) fehler.Add($"{id}: Ersatzschreibweise ({m})");
            if (Regex.IsMatch(text, @"[^\s|] {2,}[^\s|]")) fehler.Add($"{id}: doppeltes Leerzeichen");
            if (Regex.IsMatch(text, @"\s[,.;:!?](\s|$)")) fehler.Add($"{id}: Leerzeichen vor Satzzeichen");
            if (text.Contains('"')) fehler.Add($"{id}: gerade Anführungszeichen im Fließtext (bitte „…“)");
        }
    }

    [Fact]
    public void Erledigte_Pruefungsaufgaben_werden_gespeichert_und_geladen()
    {
        var f = new Fortschritt();
        f.ErledigtePruefungsaufgaben.Add("pa01");
        f.LetztePruefungsaufgabe = "pa01";
        var geladen = Fortschritt.AusJson(f.LernstandJson());
        Assert.Equal(new[] { "pa01" }, geladen.ErledigtePruefungsaufgaben);
        Assert.Equal("pa01", geladen.LetztePruefungsaufgabe);
        // Alte Lernstände ohne diese Felder laden ohne Fehler.
        var alt = Fortschritt.AusJson("{}");
        Assert.Empty(alt.ErledigtePruefungsaufgaben);
        Assert.Null(alt.LetztePruefungsaufgabe);
    }
}
