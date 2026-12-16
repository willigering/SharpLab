using CSharpLernen.Engine;
using Xunit;

namespace CSharpLernen.Tests;

public class AufgabenKommentarTests
{
    [Fact]
    public void Lernpfad_Kommentare_enthalten_Auftrag_und_Beispiele_ohne_Startcode_zu_veraendern()
    {
        foreach (var a in KursLader.Laden().Lektionen.SelectMany(l => l.Aufgaben))
        {
            string code = AufgabenKommentar.MitKopf(a, a.Startcode);
            string kopf = code[..(code.Length - a.Startcode.Length)];
            Assert.All(kopf.Split('\n').Where(z => z.Length > 0), z => Assert.StartsWith("//", z));
            Assert.Contains(a.Titel, kopf);
            Assert.Contains("Erwartete Ausgabe", kopf);
            Assert.Equal(a.Startcode, AufgabenKommentar.OhneKopf(code));
            Assert.Equal(code, AufgabenKommentar.MitKopf(a, code));
        }
    }

    [Fact]
    public void Eigene_Kommentare_und_CRLF_bleiben_erhalten()
    {
        var a = new Aufgabe { Titel = "Test", Arbeitsauftrag = "Schreibe einen Kommentar." };
        const string code = "// Mein Kommentar\r\nConsole.WriteLine(1);\r\n";
        string mitKopf = AufgabenKommentar.MitKopf(a, code);
        Assert.Equal(code, AufgabenKommentar.OhneKopf(mitKopf));
        Assert.Equal(code, AufgabenKommentar.OhneKopf(code));
        Assert.Equal(code, AufgabenKommentar.OhneKopf(mitKopf.Replace("\r\n", "\n").Replace("\n", "\r\n")));
    }

    [Fact]
    public async Task Automatischer_Kopf_erfuellt_kein_Kommentar_Lernziel()
    {
        var a = new Aufgabe
        {
            Titel = "Kommentar",
            Arbeitsauftrag = "Schreibe einen eigenen Kommentar und gib 1 aus.",
            Tests = { new Testfall { Erwartet = "1" } },
            Anforderungen = { new Anforderung { Muster = @"//", MitKommentaren = true, Pflicht = true, Meldung = "Ein eigener Kommentar fehlt." } },
        };
        var falsch = await AufgabenPruefer.PruefenAsync(a, AufgabenKommentar.MitKopf(a, "Console.WriteLine(1);"));
        Assert.True(falsch.AusgabeBestanden);
        Assert.False(falsch.Bestanden);
        var richtig = await AufgabenPruefer.PruefenAsync(a, AufgabenKommentar.MitKopf(a, "// Eigener Kommentar\nConsole.WriteLine(1);"));
        Assert.True(richtig.Bestanden, richtig.Details);
    }
}
