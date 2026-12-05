using System.Diagnostics;
using System.IO;
using System.Windows;
using CSharpLernen.Engine;
using Microsoft.Win32;

namespace CSharpLernen;

public partial class MainWindow
{
    const string SdkDownload = "https://dotnet.microsoft.com/download/dotnet/10.0";

    async void SdkDownload_Click(object sender, RoutedEventArgs e) => await SdkDownloadOeffnen();

    async Task SdkDownloadOeffnen()
    {
        try { Process.Start(new ProcessStartInfo(SdkDownload) { UseShellExecute = true }); }
        catch (Exception ex)
        {
            Fortschritt.Protokoll(ex, "SDK-Download öffnen");
            await DialogService.ShowAsync("Downloadseite nicht geöffnet", SdkDownload, DialogKind.Warnung, "OK");
        }
    }

    void TerminalAuswahl_Click(object sender, RoutedEventArgs e)
    {
        fortschritt.ExternesTerminal = TerminalAuswahl.IsChecked == true;
        fortschritt.Speichern();
    }

    async Task ImTerminalAusfuehren(string code)
    {
        int nr = LaufStart();
        TabAusgabe.IsChecked = true;
        Status("Kompiliere für das externe Terminal …", "TextMittel");
        var token = laufCts.Token;
        string ordner = null;
        try
        {
            ordner = Directory.CreateTempSubdirectory("SharpLab-Terminal-").FullName;
            string datei = Path.Combine(ordner, "Programm.dll");
            var kompiliert = await Task.Run(() => CodeAusfuehrer.KompilierenFuerTerminal(code, datei), token);
            token.ThrowIfCancellationRequested();
            if (nr != laufNr) return;
            ZeigeMeldungen(kompiliert.Meldungen);
            if (!kompiliert.Ok)
            {
                TabFehler.IsChecked = true;
                Status("Kompilierung fehlgeschlagen.", "Rot");
                return;
            }

            var start = new ProcessStartInfo(Environment.ProcessPath)
            {
                UseShellExecute = false,
                ArgumentList = { ExternesTerminal.Argument, datei },
            };
            using var prozess = Process.Start(start) ?? throw new InvalidOperationException("Das Terminal konnte nicht gestartet werden.");
            Status("Externes Terminal geöffnet. Ausgabe und Eingabe erfolgen dort.", "Akzent");
            using var abbruch = token.Register(() =>
            {
                try { prozess.Kill(entireProcessTree: true); }
                catch (InvalidOperationException) { }
                catch (System.ComponentModel.Win32Exception ex) { Fortschritt.Protokoll(ex, "Externes Terminal stoppen"); }
            });
            await prozess.WaitForExitAsync();
            token.ThrowIfCancellationRequested();
            if (nr != laufNr) return;

            fortschritt.Ausfuehrungen++;
            if (editorSchluessel == "spielwiese") fortschritt.SpielwieseLaeufe++;
            if (prozess.ExitCode == 0) fortschritt.ErfolgreicheLaeufe++;
            fortschritt.Speichern();
            PruefeErfolge();
            Status($"Externes Terminal geschlossen · Exitcode {prozess.ExitCode}", prozess.ExitCode == 0 ? "Gruen" : "Gelb");
        }
        catch (OperationCanceledException)
        {
            if (nr == laufNr) Status("Externes Terminal gestoppt.", "TextGedimmt");
        }
        catch (Exception ex)
        {
            Fortschritt.Protokoll(ex, "Externes Terminal");
            if (nr == laufNr) Status("Externes Terminal: " + ex.Message, "Rot");
        }
        finally
        {
            TemporaerenOrdnerLoeschen(ordner);
            LaufEnde();
        }
    }

    async void ExeExport_Click(object sender, RoutedEventArgs e)
    {
        var dlg = new SaveFileDialog
        {
            Filter = "Windows-Programm (*.exe)|*.exe",
            FileName = "Programm.exe",
            DefaultExt = ".exe",
            Title = "Programm als Windows-EXE exportieren",
        };
        if (dlg.ShowDialog(this) != true) return;

        string code = Editor.Text;
        string ordner = null;
        ExeExportKnopf.IsEnabled = false;
        ExportBalken.Value = 5;
        ExportBalken.Visibility = Visibility.Visible;
        try
        {
            ordner = Directory.CreateTempSubdirectory("SharpLab-Exe-").FullName;
            Status("Erstelle Windows-EXE …", "TextMittel");
            string dotnet = Path.Combine(Environment.GetFolderPath(Environment.SpecialFolder.ProgramFiles), "dotnet", "dotnet.exe");
            if (!File.Exists(dotnet)) dotnet = "dotnet.exe";

            string projekt = Path.Combine(ordner, "Export.csproj");
            await File.WriteAllTextAsync(projekt, """
                <Project Sdk="Microsoft.NET.Sdk">
                  <PropertyGroup>
                    <OutputType>Exe</OutputType>
                    <TargetFramework>net10.0</TargetFramework>
                    <LangVersion>14.0</LangVersion>
                    <ImplicitUsings>enable</ImplicitUsings>
                    <AssemblyName>CSharpLabProgramm</AssemblyName>
                    <PublishSingleFile>true</PublishSingleFile>
                    <IncludeNativeLibrariesForSelfExtract>true</IncludeNativeLibrariesForSelfExtract>
                    <EnableCompressionInSingleFile>true</EnableCompressionInSingleFile>
                    <DebugType>none</DebugType>
                  </PropertyGroup>
                </Project>
                """);
            await File.WriteAllTextAsync(Path.Combine(ordner, "Program.cs"), code);

            var start = new ProcessStartInfo(dotnet)
            {
                WorkingDirectory = ordner,
                UseShellExecute = false,
                CreateNoWindow = true,
                RedirectStandardOutput = true,
                RedirectStandardError = true,
            };
            string zielOrdner = Path.Combine(ordner, "publish");
            foreach (string arg in new[] { "publish", projekt, "-c", "Release", "-r", "win-x64", "--self-contained", "true",
                       "-o", zielOrdner, "-p:ImportDirectoryBuildProps=false", "-p:ImportDirectoryBuildTargets=false" })
                start.ArgumentList.Add(arg);

            using var prozess = Process.Start(start) ?? throw new InvalidOperationException("Das .NET SDK konnte nicht gestartet werden.");
            var ausgabeText = new System.Text.StringBuilder();
            int pfeile = 0;
            var ausgabe = Task.Run(async () =>
            {
                string zeile;
                while ((zeile = await prozess.StandardOutput.ReadLineAsync()) != null)
                {
                    ausgabeText.AppendLine(zeile);
                    double ziel = 0;
                    if (zeile.Contains(" -> ")) ziel = ++pfeile == 1 ? 65 : 90;
                    else if (zeile.Contains("estor", StringComparison.OrdinalIgnoreCase) || zeile.Contains("iederherstell", StringComparison.OrdinalIgnoreCase)) ziel = 30;
                    if (ziel > 0) Dispatcher.Invoke(() => { if (ziel > ExportBalken.Value) ExportBalken.Value = ziel; });
                }
                return ausgabeText.ToString();
            });
            var fehler = prozess.StandardError.ReadToEndAsync();
            await prozess.WaitForExitAsync();
            LogZeile(await ausgabe);
            string diagnose = await fehler;
            if (!string.IsNullOrWhiteSpace(diagnose)) LogZeile(diagnose);
            string ergebnis = Path.Combine(zielOrdner, "CSharpLabProgramm.exe");
            if (prozess.ExitCode != 0 || !File.Exists(ergebnis))
            {
                TabLog.IsChecked = true;
                throw new InvalidOperationException("Der Build ist fehlgeschlagen. Details stehen im Compiler-Log.");
            }

            string temporaer = dlg.FileName + "." + Guid.NewGuid().ToString("N") + ".tmp";
            try
            {
                File.Copy(ergebnis, temporaer);
                File.Move(temporaer, dlg.FileName, overwrite: true);
            }
            finally
            {
                try { File.Delete(temporaer); } catch (IOException) { } catch (UnauthorizedAccessException) { }
            }
            ExportBalken.Value = 100;
            Status("EXE gespeichert: " + Path.GetFileName(dlg.FileName), "Gruen");
        }
        catch (Exception ex)
        {
            Fortschritt.Protokoll(ex, "EXE exportieren");
            if (await DialogService.ShowAsync("EXE-Export fehlgeschlagen", ex.Message, DialogKind.Warnung,
                    "SDK-Download öffnen", "Schließen",
                    hint: "Für den Export brauchst du ein .NET SDK. Wähle auf der Microsoft-Seite unter SDK den Windows-x64-Installer.")
                == DialogAntwort.Primaer)
                await SdkDownloadOeffnen();
        }
        finally
        {
            TemporaerenOrdnerLoeschen(ordner);
            ExeExportKnopf.IsEnabled = true;
            ExportBalken.Visibility = Visibility.Collapsed;
            ExportBalken.Value = 0;
        }
    }

    static void TemporaerenOrdnerLoeschen(string ordner)
    {
        if (ordner == null) return;
        try { Directory.Delete(ordner, recursive: true); }
        catch (IOException) { }
        catch (UnauthorizedAccessException) { }
    }
}
