using System.Text.Json.Nodes;
using CSharpLernen.Engine;
using Xunit;

namespace CSharpLernen.Tests;

public class KiHilfeTests
{
    static KiAnfrage Anfrage(bool loesung = false) =>
        new("Gib Hallo aus.", "Console.WriteLine(\"Hi\");", "Hallo", "Hi", "Zeile 1 stimmt nicht.", loesung, "1.0.23");

    [Fact]
    public void Json_enthaelt_alle_Felder_und_Modus()
    {
        var o = JsonNode.Parse(KiHilfe.Json(Anfrage()))!.AsObject();
        Assert.Equal("hint", (string)o["mode"]!);
        Assert.Equal("Gib Hallo aus.", (string)o["task"]!);
        Assert.Equal("Hi", (string)o["actual"]!);
        Assert.Equal("", (string)o["website"]!);
        Assert.Equal("solution", (string)JsonNode.Parse(KiHilfe.Json(Anfrage(true)))!["mode"]!);
    }

    [Fact]
    public void Lange_Texte_werden_gekuerzt()
    {
        string lang = new('a', KiHilfe.MaxCode + 500);
        string k = KiHilfe.Kuerzen(lang, KiHilfe.MaxCode);
        Assert.StartsWith(new string('a', KiHilfe.MaxCode), k);
        Assert.EndsWith("[… gekürzt]", k);
        Assert.Equal("kurz", KiHilfe.Kuerzen("  kurz  ", 100));
    }

    [Fact]
    public void Antwort_wird_ausgewertet()
    {
        var ok = KiHilfe.AntwortAuswerten(200, "{\"ok\":true,\"text\":\" Schau auf Zeile 1. \"}");
        Assert.True(ok.Erfolg);
        Assert.Equal("Schau auf Zeile 1.", ok.Text);

        var fehler = KiHilfe.AntwortAuswerten(429, "{\"ok\":false,\"error\":\"Zu viele Anfragen.\"}");
        Assert.False(fehler.Erfolg);
        Assert.Equal("Zu viele Anfragen.", fehler.Text);

        Assert.Contains("nicht eingerichtet", KiHilfe.AntwortAuswerten(404, "<html>").Text);
        Assert.Contains("nicht lesbar", KiHilfe.AntwortAuswerten(200, "kein json").Text);
        Assert.False(KiHilfe.AntwortAuswerten(200, "{\"ok\":true,\"text\":\"\"}").Erfolg);
        Assert.Contains("500", KiHilfe.AntwortAuswerten(500, "").Text);
    }
}
