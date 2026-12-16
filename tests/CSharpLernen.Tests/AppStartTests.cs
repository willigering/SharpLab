using System.Text.RegularExpressions;
using CSharpLernen.Engine;
using Xunit;

namespace CSharpLernen.Tests;

/// <summary>
/// „Ausführen“ startet SharpLab.exe erneut als Kindprozess. StartupUri darf dabei nicht
/// auf null gesetzt werden: der Setter wirft, der Prozess stirbt, und kein Programm läuft.
/// </summary>
public class AppStartTests
{
    static string Wurzel()
    {
        var d = new DirectoryInfo(AppContext.BaseDirectory);
        while (d != null && !File.Exists(Path.Combine(d.FullName, "CSharpLernen.sln"))) d = d.Parent;
        Assert.NotNull(d);
        return d!.FullName;
    }

    static string App(string name) => File.ReadAllText(Path.Combine(Wurzel(), "src", "CSharpLernen", name));

    [Fact]
    public void Hintergrundstart_setzt_StartupUri_nicht_auf_null()
    {
        string xaml = App("App.xaml");
        string code = App("App.xaml.cs");
        Assert.DoesNotContain("StartupUri=", xaml);
        Assert.DoesNotMatch(new Regex(@"StartupUri\s*=\s*null"), code);
        Assert.Contains("LaufHost.Hauptprogramm()", code);
        Assert.Contains("new MainWindow().Show()", code);
        int lauf = code.IndexOf("LaufHost.Hauptprogramm()", StringComparison.Ordinal);
        int fenster = code.IndexOf("new MainWindow().Show()", StringComparison.Ordinal);
        Assert.True(lauf >= 0 && lauf < fenster, "Der Kindprozess muss enden, bevor ein Fenster entstehen kann.");
    }

    static string? AppExe()
    {
        string? env = Environment.GetEnvironmentVariable("SHARPLAB_EXE");
        if (!string.IsNullOrWhiteSpace(env)) return File.Exists(env) ? env : null;
        string pfad = Path.Combine(Wurzel(), "src", "CSharpLernen", "bin", "Release", "net10.0-windows", "SharpLab.exe");
        return File.Exists(pfad) ? pfad : null;
    }

    [Fact]
    public async Task Echte_Windows_App_fuehrt_Benutzercode_aus()
    {
        if (!OperatingSystem.IsWindows()) return;
        string? exe = AppExe();
        if (exe == null)
        {
            if (Environment.GetEnvironmentVariable("SHARPLAB_REQUIRE_APP") == "1")
                Assert.Fail("SharpLab.exe wurde nicht gefunden. Vor diesem Test die App bauen.");
            return;
        }

        string alter = """
            Console.WriteLine("Geben Sie Ihr Alter ein");
            int alter = Convert.ToInt32(Console.ReadLine());
            Console.WriteLine($"Sie sind {alter} Jahre alt.");
            """;
        var prompt = "";
        var erst = await ProzessAusfuehrer.AusfuehrenAsync(alter, new Laufoptionen
        {
            Zeitlimit = TimeSpan.FromSeconds(15),
            BeiAusgabe = s => prompt += s,
            InteraktiveEingabe = _ =>
            {
                Assert.Contains("Geben Sie Ihr Alter ein", prompt);
                return "42";
            },
        }, exe, new[] { LaufHost.Argument });
        Assert.Equal(Ausgang.Erfolg, erst.Ausgang);
        Assert.Equal("Geben Sie Ihr Alter ein\nSie sind 42 Jahre alt.", AufgabenPruefer.Normalisieren(erst.Ausgabe));

        var nochmal = await ProzessAusfuehrer.AusfuehrenAsync(alter, new Laufoptionen
        {
            Zeitlimit = TimeSpan.FromSeconds(15),
            InteraktiveEingabe = _ => "7",
        }, exe, new[] { LaufHost.Argument });
        Assert.Equal(Ausgang.Erfolg, nochmal.Ausgang);
        Assert.Contains("7 Jahre", nochmal.Ausgabe);

        var fehler = await ProzessAusfuehrer.AusfuehrenAsync("Console.WriteLine(\"a\")", null, exe, new[] { LaufHost.Argument });
        Assert.Equal(Ausgang.Kompilierfehler, fehler.Ausgang);
        Assert.Contains(fehler.Meldungen, m => m.Code == "CS1002" && m.Zeile == 1);

        var schleife = await ProzessAusfuehrer.AusfuehrenAsync("while (true) { }", new Laufoptionen { Zeitlimit = TimeSpan.FromSeconds(1) }, exe, new[] { LaufHost.Argument });
        Assert.Equal(Ausgang.Zeitueberschreitung, schleife.Ausgang);
        var danach = await ProzessAusfuehrer.AusfuehrenAsync("Console.WriteLine(\"wieder\");", null, exe, new[] { LaufHost.Argument });
        Assert.Equal(Ausgang.Erfolg, danach.Ausgang);
        Assert.Equal("wieder", danach.Ausgabe.Trim());
    }
}
