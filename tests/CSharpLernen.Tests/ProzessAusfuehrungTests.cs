using System.Diagnostics;
using CSharpLernen.Engine;
using Xunit;

namespace CSharpLernen.Tests;

/// <summary>„Ausführen“ und „Aufgabe prüfen“ laufen in einem eigenen Prozess, der bei Zeitüberschreitung oder Abbruch sicher endet.</summary>
public class ProzessAusfuehrungTests
{
    static (string Datei, string[] Args) Laeufer()
    {
        var ordner = AppContext.BaseDirectory;
        var exe = Path.Combine(ordner, OperatingSystem.IsWindows() ? "CSharpLernen.Laeufer.exe" : "CSharpLernen.Laeufer");
        if (File.Exists(exe)) return (exe, new[] { LaufHost.Argument });
        return ("dotnet", new[] { Path.Combine(ordner, "CSharpLernen.Laeufer.dll"), LaufHost.Argument });
    }

    static Task<Laufergebnis> Lauf(string code, Laufoptionen? o = null)
    {
        var (datei, args) = Laeufer();
        return ProzessAusfuehrer.AusfuehrenAsync(code, o, datei, args);
    }

    [Fact]
    public async Task Ausgabe_und_Vorabeingabe_funktionieren_im_Kindprozess()
    {
        var r = await Lauf("var n = Console.ReadLine(); Console.WriteLine(\"Hallo \" + n);", new Laufoptionen { Eingabe = new[] { "Anna" } });
        Assert.Equal(Ausgang.Erfolg, r.Ausgang);
        Assert.Equal("Hallo Anna", r.Ausgabe.Trim());
    }

    [Fact]
    public async Task Interaktive_Eingabe_kommt_beim_Programm_an()
    {
        var gefragt = 0;
        var r = await Lauf("Console.Write(\"Zahl: \"); var z = int.Parse(Console.ReadLine()); Console.WriteLine(z * 2);",
            new Laufoptionen { InteraktiveEingabe = _ => { gefragt++; return "21"; } });
        Assert.Equal(Ausgang.Erfolg, r.Ausgang);
        Assert.Equal(1, gefragt);
        Assert.Contains("42", r.Ausgabe);
    }

    [Fact]
    public async Task Compilerfehler_haben_Zeilennummern_ohne_Prozess()
    {
        var r = await Lauf("int x = 1;\nConsole.WriteLine(y);");
        Assert.Equal(Ausgang.Kompilierfehler, r.Ausgang);
        Assert.Contains(r.Meldungen, m => m.Zeile == 2);
    }

    [Fact]
    public async Task Laufzeitfehler_melden_die_Zeile()
    {
        var r = await Lauf("int[] a = new int[3];\nConsole.WriteLine(\"vorher\");\na[3] = 1;");
        Assert.Equal(Ausgang.Laufzeitfehler, r.Ausgang);
        Assert.Equal(3, r.FehlerZeile);
        Assert.Contains("vorher", r.Ausgabe);
    }

    [Fact]
    public async Task Endlosschleife_wird_nach_dem_Zeitlimit_beendet()
    {
        var uhr = Stopwatch.StartNew();
        var r = await Lauf("while (true) { }", new Laufoptionen { Zeitlimit = TimeSpan.FromSeconds(1) });
        Assert.Equal(Ausgang.Zeitueberschreitung, r.Ausgang);
        Assert.True(uhr.Elapsed < TimeSpan.FromSeconds(15), uhr.Elapsed.ToString());
    }

    [Fact]
    public async Task Blockierender_Aufruf_wird_beendet_und_der_naechste_Lauf_klappt()
    {
        var uhr = Stopwatch.StartNew();
        var r = await Lauf("Console.WriteLine(\"start\"); Thread.Sleep(Timeout.Infinite);", new Laufoptionen { Zeitlimit = TimeSpan.FromSeconds(1) });
        Assert.Equal(Ausgang.Zeitueberschreitung, r.Ausgang);
        Assert.Contains("start", r.Ausgabe);
        Assert.True(uhr.Elapsed < TimeSpan.FromSeconds(15), uhr.Elapsed.ToString());

        var danach = await Lauf("Console.WriteLine(\"wieder da\");");
        Assert.Equal(Ausgang.Erfolg, danach.Ausgang);
        Assert.Equal("wieder da", danach.Ausgabe.Trim());
    }

    [Fact]
    public async Task Abbruch_beendet_den_Prozess_wirklich()
    {
        using var cts = new CancellationTokenSource();
        var pid = new TaskCompletionSource<int>();
        var lauf = Lauf("Console.WriteLine(Environment.ProcessId); Thread.Sleep(Timeout.Infinite);", new Laufoptionen
        {
            Zeitlimit = TimeSpan.FromSeconds(60),
            Abbruch = cts.Token,
            BeiAusgabe = s => { if (int.TryParse(s.Trim(), out var p)) pid.TrySetResult(p); },
        });
        var prozessId = await pid.Task.WaitAsync(TimeSpan.FromSeconds(30));
        cts.Cancel();
        var r = await lauf.WaitAsync(TimeSpan.FromSeconds(15));
        Assert.Equal(Ausgang.Abgebrochen, r.Ausgang);
        for (var i = 0; i < 50; i++)
        {
            try { Process.GetProcessById(prozessId).Refresh(); await Task.Delay(100); }
            catch (ArgumentException) { return; }
        }
        Assert.Fail("Der Prozess des Nutzerprogramms läuft nach dem Abbruch noch.");
    }

    [Fact]
    public async Task Zu_viel_Ausgabe_stoppt_das_Programm()
    {
        var r = await Lauf("while (true) Console.WriteLine(\"x\");", new Laufoptionen { Zeitlimit = TimeSpan.FromSeconds(5), MaxAusgabeZeichen = 10_000 });
        Assert.Equal(Ausgang.ZuVielAusgabe, r.Ausgang);
    }

    [Fact]
    public async Task Ohne_Ausfuehrer_laeuft_es_im_eigenen_Prozess()
    {
        var r = await ProzessAusfuehrer.AusfuehrenAsync("Console.WriteLine(1 + 1);", null, null, Array.Empty<string>());
        Assert.Equal(Ausgang.Erfolg, r.Ausgang);
        Assert.Equal("2", r.Ausgabe.Trim());
    }
}
