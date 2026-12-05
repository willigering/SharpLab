using System.Text.RegularExpressions;
using CSharpLernen.Engine;
using Xunit;

namespace CSharpLernen.Tests;

/// <summary>
/// Umbenennung SharpLab → C#Lab (1.0.27): sichtbar heißt die App „C#Lab“. Alles, woran ältere Versionen,
/// Installationen oder der Lernstand hängen, behält den alten Namen.
/// </summary>
public class UmbenennungTests
{
    static string Wurzel()
    {
        var d = new DirectoryInfo(AppContext.BaseDirectory);
        while (d != null && !File.Exists(Path.Combine(d.FullName, "CSharpLernen.sln"))) d = d.Parent;
        return d?.FullName ?? throw new InvalidOperationException("Projektordner nicht gefunden");
    }

    static string Lies(params string[] teile) => File.ReadAllText(Path.Combine(new[] { Wurzel() }.Concat(teile).ToArray()));

    [Fact]
    public void Kompatible_Namen_bleiben()
    {
        Assert.Equal("C#Lab", Aktualisierung.AppName);
        Assert.Equal("SharpLab", Aktualisierung.AlterAppName);
        Assert.Equal("willigering/SharpLab", Aktualisierung.Repo);
        Assert.Equal("SharpLab-Windows.zip", Aktualisierung.AssetName);
        Assert.Equal("SharpLab.exe", Aktualisierung.ExeName);
        Assert.EndsWith(@"\Uninstall\SharpLab", Aktualisierung.UninstallSchluessel);
        Assert.Contains("<AssemblyName>SharpLab</AssemblyName>", Lies("src", "CSharpLernen", "CSharpLernen.csproj"));
        string nsi = Lies("installer", "SharpLab.nsi");
        Assert.Contains(@"InstallDir ""$LOCALAPPDATA\Programs\SharpLab""", nsi);
        Assert.Contains(@"Uninstall\SharpLab""", nsi);
        Assert.Contains(@"!define EXE       ""SharpLab.exe""", nsi);
        string paket = Lies("installer", "release-bauen.sh");
        Assert.Contains("SharpLab-Windows.zip", paket);
        Assert.Contains("SharpLab-Setup.exe", paket);
    }

    [Fact]
    public void Sichtbarer_Name_ist_CSharpLab()
    {
        string xaml = Lies("src", "CSharpLernen", "MainWindow.xaml");
        Assert.Contains(@"Title=""C#Lab – Der interaktive C#-Trainer""", xaml);
        Assert.Contains(@"<TextBlock Text=""C#Lab"" FontSize=""16""", xaml);
        Assert.Contains(@"!define APPNAME   ""C#Lab""", Lies("installer", "SharpLab.nsi"));
        Assert.Contains("<Product>C#Lab", Lies("src", "CSharpLernen", "CSharpLernen.csproj"));
        // In Oberflächentexten (C#-Quellcode der App) kein „SharpLab“ mehr außer in den bewusst behaltenen Namen.
        foreach (var datei in Directory.GetFiles(Path.Combine(Wurzel(), "src"), "*.cs", SearchOption.AllDirectories))
            foreach (Match m in Regex.Matches(File.ReadAllText(datei), @"""[^""\n]*SharpLab[^""\n]*"""))
                Assert.Matches(@"SharpLab(\.exe|-Windows|-Setup|-Update-|-Terminal-|-Exe-|Programm|"")|willigering/SharpLab|\\SharpLab|„SharpLab“|X-SharpLab|\^\(SharpLab", m.Value);
    }

    [Fact]
    public void Menue_hat_die_gewuenschte_Reihenfolge()
    {
        string xaml = Lies("src", "CSharpLernen", "MainWindow.xaml");
        int a = xaml.IndexOf(@"<StackPanel x:Name=""NavListe"">"), e = xaml.IndexOf("</StackPanel>", a);
        var eintraege = Regex.Matches(xaml[a..e], @"x:Name=""Nav(\w+)""|<Border Height=""\d+"" IsHitTestVisible=""False""")
            .Select(m => m.Groups[1].Success ? m.Groups[1].Value : "|").ToArray();
        Assert.Equal(new[] { "Liste", "Lernpfad", "Uebungen", "FreieAufgaben", "Editor", "Notizen", "Projekte", "Einstellungen", "|",
            "Feedback", "|", "Compiler", "Begriffe", "Fortschritt", "Erfolge", "Design" }, eintraege);
    }
}
