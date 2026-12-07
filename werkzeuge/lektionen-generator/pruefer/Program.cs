using System.Globalization;
using System.Reflection;
using System.Runtime.Loader;
using System.Text;
using System.Text.Json;
using Microsoft.CodeAnalysis;
using Microsoft.CodeAnalysis.CSharp;

// Eingabe: JSON-Datei [{ "id", "code", "inputs": [] }]. Ausgabe: [{ "id", "ok", "fehler", "ausgabe" }].
var auftraege = JsonSerializer.Deserialize<List<Auftrag>>(File.ReadAllText(args[0]),
    new JsonSerializerOptions { PropertyNameCaseInsensitive = true });
var verweise = ((string)AppContext.GetData("TRUSTED_PLATFORM_ASSEMBLIES")).Split(Path.PathSeparator)
    .Where(p => !Path.GetFileName(p).StartsWith("Microsoft.CodeAnalysis") && Path.GetFileName(p) != "pruefer.dll")
    .Select(p => (MetadataReference)MetadataReference.CreateFromFile(p)).ToList();
var usings = CSharpSyntaxTree.ParseText("global using System; global using System.Collections.Generic; global using System.IO; global using System.Linq; global using System.Net.Http; global using System.Threading; global using System.Threading.Tasks;");
var de = CultureInfo.GetCultureInfo("de-DE");
var ergebnisse = new List<object>();
var echteAusgabe = Console.Out;

foreach (var a in auftraege)
{
    var bau = CSharpCompilation.Create("p" + Guid.NewGuid().ToString("N"),
        new[] { usings, CSharpSyntaxTree.ParseText(a.Code) }, verweise,
        new CSharpCompilationOptions(OutputKind.ConsoleApplication, nullableContextOptions: NullableContextOptions.Disable));
    using var speicher = new MemoryStream();
    var emit = bau.Emit(speicher);
    if (!emit.Success)
    {
        var f = string.Join("; ", emit.Diagnostics.Where(d => d.Severity == DiagnosticSeverity.Error).Select(d => d.Id + " " + d.GetMessage()));
        ergebnisse.Add(new { id = a.Id, ok = false, fehler = f, ausgabe = "" });
        continue;
    }
    speicher.Position = 0;
    var kontext = new AssemblyLoadContext(null, isCollectible: true);
    var start = kontext.LoadFromStream(speicher).EntryPoint;
    var aus = new StringWriter(de) { NewLine = "\n" };
    string fehler = "";
    var lauf = new Thread(() =>
    {
        Thread.CurrentThread.CurrentCulture = de;
        Console.SetOut(aus);
        Console.SetIn(new StringReader(string.Join("\n", a.Inputs ?? new()) + ((a.Inputs?.Count ?? 0) > 0 ? "\n" : "")));
        try { start.Invoke(null, start.GetParameters().Length == 0 ? null : new object[] { Array.Empty<string>() }); }
        catch (TargetInvocationException e) { fehler = e.InnerException.GetType().Name + ": " + e.InnerException.Message; }
    }) { IsBackground = true };
    lauf.Start();
    if (!lauf.Join(5000)) fehler = "Zeitlimit";
    Console.SetOut(echteAusgabe);
    ergebnisse.Add(new { id = a.Id, ok = fehler == "", fehler, ausgabe = aus.ToString() });
}
Console.WriteLine(JsonSerializer.Serialize(ergebnisse));

record Auftrag(string Id, string Code, List<string> Inputs);
