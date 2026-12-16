using CSharpLernen.Engine;
using Xunit;

namespace CSharpLernen.Tests;

/// <summary>
/// Der eingebaute Compiler muss gültigen Anfänger-Code ausführen und fehlerhaften Code
/// mit der originalen Compiler-Meldung melden, ohne den Quelltext zu verändern.
/// </summary>
public class CompilerFunktionenTests
{
    static Task<Laufergebnis> Lauf(string code, Laufoptionen? o = null) => CodeAusfuehrer.AusfuehrenAsync(code, o);

    [Fact]
    public async Task Alter_mit_Convert_und_interaktiver_Eingabe()
    {
        string code = """
            Console.WriteLine("Geben Sie Ihr Alter ein");
            int alter = Convert.ToInt32(Console.ReadLine());
            Console.WriteLine($"Sie sind {alter} Jahre alt.");
            """;
        var ausgabe = "";
        var gefragt = 0;
        var r = await Lauf(code, new Laufoptionen
        {
            BeiAusgabe = s => ausgabe += s,
            InteraktiveEingabe = _ =>
            {
                gefragt++;
                Assert.Contains("Geben Sie Ihr Alter ein", ausgabe);
                return "42";
            },
        });
        Assert.Equal(Ausgang.Erfolg, r.Ausgang);
        Assert.Equal(1, gefragt);
        Assert.Equal("Geben Sie Ihr Alter ein\nSie sind 42 Jahre alt.", AufgabenPruefer.Normalisieren(r.Ausgabe));
    }

    [Fact]
    public async Task Mehrere_Eingaben_nacheinander()
    {
        string code = """
            string name = Console.ReadLine();
            int jahr = int.Parse(Console.ReadLine());
            double note;
            double.TryParse(Console.ReadLine(), out note);
            Console.WriteLine($"{name} {jahr} {note}");
            """;
        var zeilen = new Queue<string>(new[] { "Ada", "2000", "1,5" });
        var r = await Lauf(code, new Laufoptionen { InteraktiveEingabe = _ => zeilen.Dequeue() });
        Assert.Equal(Ausgang.Erfolg, r.Ausgang);
        Assert.Equal("Ada 2000 1,5", r.Ausgabe.Trim());
    }

    [Fact]
    public async Task Kontrollstrukturen_Arrays_Methoden_und_Klassen()
    {
        string code = """
            int[] werte = { 2, 5, 9 };
            int summe = 0;
            for (int i = 0; i < werte.Length; i++) summe += werte[i];
            int n = 0;
            while (n < 2) n++;
            int m = 0;
            do { m++; } while (m < 3);
            string art = summe switch { 16 => "sechzehn", _ => "anders" };
            if (n == 2) art += "!";
            else art += "?";
            Console.WriteLine(art + " " + Verdoppeln(m) + " " + new Zaehler(4).Stand);

            static int Verdoppeln(int x) => x * 2;
            void Nichts() { }

            class Zaehler
            {
                public int Stand { get; }
                public Zaehler(int stand) { Stand = stand; }
            }
            """;
        var r = await Lauf(code);
        Assert.Equal(Ausgang.Erfolg, r.Ausgang);
        Assert.Equal("sechzehn! 6 4", r.Ausgabe.Trim());
    }

    [Fact]
    public async Task Klassisches_Main_und_zweiter_Lauf()
    {
        string code = """
            using System;
            class Programm
            {
                static void Main()
                {
                    Console.WriteLine("Main");
                }
            }
            """;
        var erst = await Lauf(code);
        var nochmal = await Lauf(code);
        Assert.Equal(Ausgang.Erfolg, erst.Ausgang);
        Assert.Equal(Ausgang.Erfolg, nochmal.Ausgang);
        Assert.Equal("Main", nochmal.Ausgabe.Trim());
    }

    [Fact]
    public async Task Ungueltiger_Code_behaelt_Compilercode_Zeile_und_Quelle()
    {
        string code = "Console.WriteLine(\"a\")\nConsole.WriteLine(\"b\");";
        string vorher = code;
        var k = CodeAusfuehrer.Kompilieren(code);
        Assert.False(k.Ok);
        Assert.Equal(vorher, code);
        var m = Assert.Single(k.Meldungen, x => !x.IstWarnung);
        Assert.Equal("CS1002", m.Code);
        Assert.Equal(1, m.Zeile);
        Assert.True(m.Spalte > 0);
        Assert.Contains(";", m.Text);
        Assert.False(string.IsNullOrWhiteSpace(m.Tipp));
    }

    [Fact]
    public async Task Laufzeitfehler_ist_kein_Compilerfehler()
    {
        var r = await Lauf("int alter = Convert.ToInt32(\"zehn\");");
        Assert.Equal(Ausgang.Laufzeitfehler, r.Ausgang);
        Assert.Equal("FormatException", r.FehlerTyp);
        Assert.DoesNotContain(r.Meldungen, m => m.Code.StartsWith("CS"));
        Assert.Contains("Zahl", r.Tipp);
    }

    [Fact]
    public async Task Endlosschleife_stoppt_und_der_naechste_Lauf_geht()
    {
        var stopp = await Lauf("while (true) { }", new Laufoptionen { Zeitlimit = TimeSpan.FromSeconds(1) });
        Assert.Equal(Ausgang.Zeitueberschreitung, stopp.Ausgang);
        var danach = await Lauf("Console.WriteLine(\"danach\");");
        Assert.Equal(Ausgang.Erfolg, danach.Ausgang);
        Assert.Equal("danach", danach.Ausgabe.Trim());
    }

    [Fact]
    public async Task Ausfuehrer_ohne_Protokoll_ist_ein_interner_Fehler()
    {
        if (!OperatingSystem.IsWindows()) return;
        var r = await ProzessAusfuehrer.AusfuehrenAsync(
            "Console.WriteLine(\"Hallo\");",
            new Laufoptionen { Zeitlimit = TimeSpan.FromSeconds(5) },
            "C:\\Windows\\System32\\cmd.exe",
            new[] { "/c", "exit", "1" });
        Assert.Equal(Ausgang.Intern, r.Ausgang);
        Assert.Equal("INTERN", r.FehlerTyp);
        Assert.Contains("nicht an deinem Code", r.FehlerText);
        Assert.DoesNotContain(r.Meldungen, m => m.Code.StartsWith("CS"));
    }
}
