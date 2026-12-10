using CSharpLernen.Engine;
using Xunit;

namespace CSharpLernen.Tests;

public class FreieAufgabenImportTests
{
    const string Paket = """
        {"levels":[{"id":"leicht","exercises":[{
            "id":"import-doppelt","title":"Verdoppeln","task":"Implementiere Verdoppeln.",
            "starter":"int Verdoppeln(int n) { throw new System.NotImplementedException(); }",
            "solution":"int n = int.Parse(Console.ReadLine()!); Console.WriteLine(Verdoppeln(n)); int Verdoppeln(int x) => 2 * x;",
            "tests":[{"input":["-4"],"expected":"-8"},{"input":["3"],"expected":"6"}]
        }]}]}
        """;

    [Fact]
    public async Task Importierte_Aufgabe_wird_mit_Lernstand_gespeichert_und_geprueft()
    {
        var stufe = Assert.Single(FreieAufgabenImport.Lesen(Paket, ["leicht"]).Stufen);
        var fortschritt = new Fortschritt();
        fortschritt.ImportierteAufgaben.Add(stufe.Id, stufe.Aufgaben);
        var gespeichert = Fortschritt.AusJson(fortschritt.LernstandJson());
        var aufgabe = Assert.Single(gespeichert.ImportierteAufgaben["leicht"]);
        Assert.Equal("import-doppelt", aufgabe.Id);
        Assert.Equal(2, aufgabe.Tests.Count);
        Assert.True((await AufgabenPruefer.PruefenAsync(aufgabe, aufgabe.Loesung)).Bestanden);
    }

    [Theory]
    [InlineData("\"leicht\"", "\"unbekannt\"")]
    [InlineData("\"import-doppelt\"", "\"fl01\"")]
    [InlineData("\"expected\":\"-8\"", "\"expected\":null")]
    [InlineData("\"input\":[\"-4\"]", "\"input\":[null]")]
    [InlineData("\"tests\":[", "\"tests\":null,\"ignoriert\":[")]
    public void Ungueltige_Pakete_werden_abgelehnt(string vorher, string nachher)
    {
        Assert.Throws<InvalidDataException>(() =>
            FreieAufgabenImport.Lesen(Paket.Replace(vorher, nachher), ["leicht"]));
    }

    [Fact]
    public void Doppelte_Aufgaben_Id_im_Paket_wird_abgelehnt()
    {
        int start = Paket.IndexOf('{', Paket.IndexOf("\"exercises\"", StringComparison.Ordinal));
        var zweiteStufe = ",{\"id\":\"mittel\",\"exercises\":[" + Paket[start..^2];
        var doppelt = Paket[..^2] + zweiteStufe + "]}";

        Assert.Throws<InvalidDataException>(() =>
            FreieAufgabenImport.Lesen(doppelt, ["leicht", "mittel"]));
    }
}
