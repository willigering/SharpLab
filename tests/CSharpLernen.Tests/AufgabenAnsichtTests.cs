using CSharpLernen.Engine;
using Xunit;

namespace CSharpLernen.Tests;

public class AufgabenAnsichtTests
{
    static readonly Kurs Kurs = KursLader.Laden();
    static Aufgabe Finde(string id) => Kurs.Lektionen.SelectMany(l => l.Aufgaben).Single(a => a.Id == id);

    [Fact]
    public void ZahlOderNicht_zeigt_Beispiele_und_Pruefpunkte_vor_dem_ersten_Lauf()
    {
        var ansicht = AufgabenAnsicht.Bauen(Finde("l19a1"));
        Assert.True(ansicht.Gegliedert);
        Assert.Contains(ansicht.Beispiele, b => b.Eingabe == "7" && b.Ausgabe == "Das Doppelte ist 14");
        Assert.Contains(ansicht.Beispiele, b => b.Eingabe == "sieben" && b.Ausgabe == "Ungültige Eingabe");
        Assert.Contains(ansicht.Beispiele, b => b.Eingabe == "(leere Zeile)" && b.Ausgabe == "Ungültige Eingabe");
        Assert.Contains(ansicht.Pflicht, z => z.Contains("Testfällen"));
        Assert.Contains(ansicht.Pflicht, z => z.Contains("Zahl:"));
        Assert.Contains(ansicht.Pflicht, z => z.Contains("sicheren Methode"));
    }

    [Fact]
    public async Task ZahlOderNicht_richtige_Loesung_und_TryParse_Pflicht()
    {
        var aufgabe = Finde("l19a1");
        var ok = await AufgabenPruefer.PruefenAsync(aufgabe, aufgabe.Loesung);
        Assert.True(ok.Bestanden, ok.Details);

        const string mitFrage = "Console.Write(\"Zahl: \");\nstring e = Console.ReadLine();\nif (int.TryParse(e, out int z)) Console.WriteLine(\"Das Doppelte ist \" + z * 2);\nelse Console.WriteLine(\"Ungültige Eingabe\");";
        Assert.True((await AufgabenPruefer.PruefenAsync(aufgabe, mitFrage)).Bestanden);

        const string andereVariante = "var e = Console.ReadLine();\nif (Int32.TryParse(e, out var z)) { Console.WriteLine($\"Das Doppelte ist {z * 2}\"); return; }\nConsole.WriteLine(\"Ungültige Eingabe\");";
        Assert.True((await AufgabenPruefer.PruefenAsync(aufgabe, andereVariante)).Bestanden);
    }

    [Fact]
    public async Task ZahlOderNicht_nur_14_ausgeben_besteht_nicht()
    {
        var r = await AufgabenPruefer.PruefenAsync(Finde("l19a1"), "Console.WriteLine(\"Das Doppelte ist 14\");");
        Assert.False(r.Bestanden);
        Assert.False(r.AusgabeBestanden);
        Assert.NotNull(r.ErwarteteAusgabe);
        Assert.NotNull(r.TatsaechlicheAusgabe);
        Assert.NotNull(r.Eingabe);
    }

    [Fact]
    public async Task ZahlOderNicht_mit_try_catch_hat_richtige_Ausgabe_aber_nicht_das_Lernziel()
    {
        const string code = "string e = Console.ReadLine();\ntry { int z = int.Parse(e); Console.WriteLine(\"Das Doppelte ist \" + z * 2); }\ncatch { Console.WriteLine(\"Ungültige Eingabe\"); }";
        var r = await AufgabenPruefer.PruefenAsync(Finde("l19a1"), code);
        Assert.False(r.Bestanden);
        Assert.True(r.AusgabeBestanden);
        Assert.False(r.LernzielErfuellt);
        Assert.Contains("Alle Ausgabetests bestanden.", r.Details);
    }

    [Fact]
    public async Task ErsteMethode_zwei_direkte_Ausgaben_haben_richtige_Ausgabe_aber_keine_Methode()
    {
        var aufgabe = Finde("l16a1");
        var r = await AufgabenPruefer.PruefenAsync(aufgabe, "Console.WriteLine(\"Willkommen im Kurs!\");\nConsole.WriteLine(\"Willkommen im Kurs!\");");
        Assert.False(r.Bestanden);
        Assert.True(r.AusgabeBestanden);
        Assert.False(r.LernzielErfuellt);
        Assert.Contains("Ausgabetest", r.Details);
        Assert.Contains("Willkommen", r.Details);
    }

    [Fact]
    public async Task ErsteMethode_Methode_nur_definiert_aber_nie_aufgerufen_reicht_nicht()
    {
        const string code = "Console.WriteLine(\"Willkommen im Kurs!\");\nConsole.WriteLine(\"Willkommen im Kurs!\");\nstatic void Willkommen() { Console.WriteLine(\"Willkommen im Kurs!\"); }";
        var r = await AufgabenPruefer.PruefenAsync(Finde("l16a1"), code);
        Assert.False(r.Bestanden);
        Assert.Contains("zweimal", r.Details);
    }

    [Fact]
    public async Task ErsteMethode_verschiedene_richtige_Schreibweisen_zaehlen()
    {
        var aufgabe = Finde("l16a1");
        Assert.True((await AufgabenPruefer.PruefenAsync(aufgabe, aufgabe.Loesung)).Bestanden);
        const string ohneStatic = "Willkommen();\nWillkommen();\nvoid Willkommen()\n{\n    Console.WriteLine(\"Willkommen im Kurs!\");\n}";
        Assert.True((await AufgabenPruefer.PruefenAsync(aufgabe, ohneStatic)).Bestanden);
        const string kurz = "Willkommen(); Willkommen();\nstatic void Willkommen() => Console.WriteLine(\"Willkommen im Kurs!\");";
        Assert.True((await AufgabenPruefer.PruefenAsync(aufgabe, kurz)).Bestanden);
    }

    [Fact]
    public void Importierte_Aufgabe_ohne_eigene_Angaben_zeigt_den_vollen_Text()
    {
        var a = new Aufgabe { Id = "import-test", Titel = "Test", Aufgabentext = "Voller Text\n\n```ausgabe\nx\n```", Tests = { new Testfall { Erwartet = "x" } } };
        var ansicht = AufgabenAnsicht.Bauen(a);
        Assert.False(ansicht.Gegliedert);
        Assert.Equal(a.Aufgabentext, ansicht.Auftrag);
        Assert.Empty(ansicht.Beispiele);
    }

    [Fact]
    public void Alle_Aufgaben_haben_eine_Ansicht_mit_Auftrag()
    {
        foreach (var a in Kurs.Lektionen.SelectMany(l => l.Aufgaben))
        {
            var ansicht = AufgabenAnsicht.Bauen(a);
            Assert.False(string.IsNullOrWhiteSpace(ansicht.Auftrag), a.Id);
            Assert.NotEmpty(ansicht.Beispiele);
            Assert.NotEmpty(ansicht.Pflicht);
        }
    }

    [Fact]
    public async Task TicketProjekt_Loesungen_bestehen_und_feste_Ausgabe_nicht()
    {
        foreach (var id in new[] { "l29a1", "l29a2", "l29a3", "l29a4", "l29a5", "l29a6", "l29a7", "l29a8" })
        {
            var aufgabe = Finde(id);
            var r = await AufgabenPruefer.PruefenAsync(aufgabe, aufgabe.Loesung);
            Assert.True(r.Bestanden, id + ": " + r.Details);
            Assert.False((await AufgabenPruefer.PruefenAsync(aufgabe, "Console.WriteLine(\"fest\");")).Bestanden, id);
        }
    }

    [Fact]
    public async Task TicketProjekt_Ausgabe_richtig_aber_Methode_fehlt()
    {
        var aufgabe = Finde("l29a4");
        const string ohneMethode = "string e = Console.ReadLine();\nif (!int.TryParse(e, out int z)) Console.WriteLine(\"Keine Zahl\");\nelse if (z >= 1 && z <= 3) Console.WriteLine($\"Priorität {z} ist gültig\");\nelse Console.WriteLine($\"Priorität {z} ist ungültig\");";
        var r = await AufgabenPruefer.PruefenAsync(aufgabe, ohneMethode);
        Assert.False(r.Bestanden);
        Assert.True(r.AusgabeBestanden);
        Assert.False(r.LernzielErfuellt);
        Assert.Contains("Alle Ausgabetests bestanden", r.Details);
    }

    [Fact]
    public void TicketProjekt_hat_gestufte_Tipps()
    {
        foreach (var a in Kurs.Lektionen.Single(l => l.Id == "l29").Aufgaben)
            Assert.True(a.Tipp.Split("\n---\n").Length >= 3, a.Id);
    }
}
