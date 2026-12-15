using System.Text;
using Microsoft.CodeAnalysis;
using Microsoft.CodeAnalysis.CSharp;
using Microsoft.CodeAnalysis.CSharp.Syntax;

namespace CSharpLernen.Engine;

/// <summary>
/// Prüfprogramme für Aufgaben, in denen Klassen gebaut werden (Reiter „Prüfungsvorbereitung“).
/// Der Code des Nutzers wird ohne seine eigenen Anweisungen auf oberster Ebene übersetzt; dazu kommt ein verstecktes
/// Prüfprogramm, das die Klassen per Reflection untersucht (gibt es die Klasse, Eigenschaft, Methode mit passender
/// Signatur?) und ihr Verhalten testet. Zeilennummern im Nutzercode bleiben dabei unverändert.
/// </summary>
public static class Pruefprogramm
{
    public const string OkMarke = "⟦PRÜFUNG:OK⟧";
    public const string FehlerMarke = "⟦PRÜFUNG:FEHLER⟧";
    const string Umbruch = "⏎";

    /// <summary>Nutzercode (ohne eigene Hauptanweisungen und Main-Methoden) plus verstecktes Prüfprogramm.</summary>
    public static string Zusammenbauen(string nutzerCode, string pruefcode)
    {
        string code = nutzerCode ?? "";
        var wurzel = CSharpSyntaxTree.ParseText(code, CodeAusfuehrer.ParseOptionen).GetRoot();
        var bereiche = new List<Microsoft.CodeAnalysis.Text.TextSpan>();
        foreach (var n in wurzel.DescendantNodes(d => d is CompilationUnitSyntax or BaseNamespaceDeclarationSyntax or TypeDeclarationSyntax))
        {
            if (n is GlobalStatementSyntax g) bereiche.Add(g.Span);
            else if (n is MethodDeclarationSyntax m && m.Identifier.Text == "Main" && m.Modifiers.Any(SyntaxKind.StaticKeyword)) bereiche.Add(m.Span);
        }
        var sb = new StringBuilder(code);
        foreach (var b in bereiche)
            for (int i = b.Start; i < b.End && i < sb.Length; i++)
                if (sb[i] != '\n' && sb[i] != '\r') sb[i] = ' ';
        sb.Append('\n');
        sb.Append(Rahmen(pruefcode));
        return sb.ToString();
    }

    /// <summary>Anzahl der Zeilen des Nutzercodes: Meldungen dahinter gehören zum Prüfprogramm.</summary>
    public static int Zeilen(string nutzerCode) => (nutzerCode ?? "").Split('\n').Length;

    public sealed record Auswertung(bool? Bestanden, string Meldung, string Ausgabe);

    /// <summary>Liest das Ergebnis aus der Ausgabe und entfernt die Marken.</summary>
    public static Auswertung Auswerten(string ausgabe)
    {
        bool? bestanden = null;
        string meldung = "";
        var rest = new List<string>();
        foreach (var zeile in (ausgabe ?? "").Replace("\r\n", "\n").Split('\n'))
        {
            int ok = zeile.IndexOf(OkMarke, StringComparison.Ordinal);
            int f = zeile.IndexOf(FehlerMarke, StringComparison.Ordinal);
            if (ok >= 0) { bestanden = true; if (ok > 0) rest.Add(zeile[..ok]); continue; }
            if (f >= 0) { bestanden = false; meldung = zeile[(f + FehlerMarke.Length)..].Replace(Umbruch, "\n").Trim(); if (f > 0) rest.Add(zeile[..f]); continue; }
            rest.Add(zeile);
        }
        return new Auswertung(bestanden, meldung, string.Join("\n", rest).TrimEnd());
    }

    static string Rahmen(string pruefcode) => """
internal sealed class __Pruefung : __PH
{
    static void Main()
    {
        var aus = System.Console.Out;
        System.Console.SetOut(new System.IO.StringWriter(System.Globalization.CultureInfo.GetCultureInfo("de-DE")));
        try
        {
            Pruefen();
            System.Console.SetOut(aus);
            aus.WriteLine(Punkte == 1 ? "Der Prüfpunkt ist erfüllt." : "Alle " + Punkte + " Prüfpunkte sind erfüllt.");
            aus.WriteLine("
""" + OkMarke + """
");
        }
        catch (__PFehler f)
        {
            System.Console.SetOut(aus);
            if (Punkte > 0) aus.WriteLine(Punkte == 1 ? "1 Prüfpunkt ist erfüllt, danach hakt es:" : Punkte + " Prüfpunkte sind erfüllt, danach hakt es:");
            aus.WriteLine(f.Message);
            aus.WriteLine("
""" + FehlerMarke + """
" + f.Message.Replace("\n", "
""" + Umbruch + """
"));
        }
    }

    static void Pruefen()
    {

""" + pruefcode + """

    }
}

""" + Helfer;

    /// <summary>Werkzeuge für die Prüfprogramme: Struktur per Reflection, Verhalten per Aufruf, Meldungen auf Deutsch.</summary>
    internal const string Helfer = """
internal sealed class __PFehler : System.Exception { public __PFehler(string m) : base(m) { } }

internal class __PH
{
    const System.Reflection.BindingFlags Oeff = System.Reflection.BindingFlags.Public | System.Reflection.BindingFlags.Instance;
    const System.Reflection.BindingFlags Alle = System.Reflection.BindingFlags.Public | System.Reflection.BindingFlags.NonPublic | System.Reflection.BindingFlags.Instance | System.Reflection.BindingFlags.Static | System.Reflection.BindingFlags.FlattenHierarchy;
    static readonly System.Globalization.CultureInfo De = System.Globalization.CultureInfo.GetCultureInfo("de-DE");
    protected static int Punkte;

    protected static void Ok() => Punkte++;
    protected static void Fail(string meldung) { throw new __PFehler(meldung); }
    protected static void Wahr(bool bedingung, string meldung) { if (!bedingung) Fail(meldung); Ok(); }

    // ------------------------------------------------------------ Namen

    protected static string N(System.Type t)
    {
        if (t == null || t == typeof(void)) return "void";
        if (t == typeof(int)) return "int";
        if (t == typeof(string)) return "string";
        if (t == typeof(double)) return "double";
        if (t == typeof(decimal)) return "decimal";
        if (t == typeof(bool)) return "bool";
        if (t == typeof(char)) return "char";
        if (t == typeof(long)) return "long";
        if (t == typeof(float)) return "float";
        if (t == typeof(object)) return "object";
        if (t.IsArray) return N(t.GetElementType()) + "[]";
        if (t.IsGenericType)
        {
            string name = t.Name;
            int i = name.IndexOf((char)96);
            if (i >= 0) name = name.Substring(0, i);
            var args = t.GetGenericArguments();
            var teile = new string[args.Length];
            for (int k = 0; k < args.Length; k++) teile[k] = N(args[k]);
            return name + "<" + string.Join(", ", teile) + ">";
        }
        return t.Name;
    }

    static string W(object o)
    {
        if (o == null) return "nichts (null)";
        if (o is string s) return "„" + s + "“";
        if (o is bool b) return b ? "true" : "false";
        if (o is System.IFormattable f) return f.ToString(null, De);
        return o.ToString();
    }

    static string Liste(System.Type[] p)
    {
        if (p.Length == 0) return "ohne Parameter";
        var teile = new string[p.Length];
        for (int i = 0; i < p.Length; i++) teile[i] = N(p[i]);
        return "(" + string.Join(", ", teile) + ")";
    }

    // ------------------------------------------------------------ Typen

    static System.Collections.Generic.List<System.Type> Typen()
    {
        var liste = new System.Collections.Generic.List<System.Type>();
        foreach (var t in typeof(__PH).Assembly.GetTypes())
        {
            if (t.Name.StartsWith("__") || t.Name.Contains("<")) continue;
            if (t.IsDefined(typeof(System.Runtime.CompilerServices.CompilerGeneratedAttribute), false)) continue;
            if (t.Namespace == "Microsoft.CodeAnalysis" || t.Namespace == "System.Runtime.CompilerServices") continue;
            liste.Add(t);
        }
        return liste;
    }

    static System.Type Typ(string name, string art)
    {
        var alle = Typen();
        foreach (var t in alle) if (t.Name == name) return t;
        foreach (var t in alle)
            if (string.Equals(t.Name, name, System.StringComparison.OrdinalIgnoreCase))
                Fail("Ich finde " + art + " „" + name + "“ nicht. Es gibt aber „" + t.Name + "“: Achte auf die genaue Schreibweise mit Groß- und Kleinbuchstaben.");
        Fail(char.ToUpper(art[0]) + art.Substring(1) + " „" + name + "“ fehlt noch.");
        return null;
    }

    /// <summary>Klasse (auch abstrakt oder statisch).</summary>
    protected static System.Type K(string name)
    {
        var t = Typ(name, "die Klasse");
        if (!t.IsClass) Fail("„" + name + "“ soll eine Klasse sein.");
        Ok();
        return t;
    }

    /// <summary>Interface.</summary>
    protected static System.Type I(string name)
    {
        var t = Typ(name, "das Interface");
        if (!t.IsInterface) Fail("„" + name + "“ soll ein Interface (eine Schnittstelle) sein.");
        Ok();
        return t;
    }

    /// <summary>Aufzählung (enum) mit genau diesen Werten in dieser Reihenfolge.</summary>
    protected static System.Type En(string name, params string[] werte)
    {
        var t = Typ(name, "die Aufzählung");
        if (!t.IsEnum) Fail("„" + name + "“ soll eine Aufzählung (enum) sein.");
        var namen = System.Enum.GetNames(t);
        if (string.Join(",", namen) != string.Join(",", werte))
            Fail("Die Aufzählung „" + name + "“ hat noch nicht die geforderten Werte in der geforderten Reihenfolge.");
        Ok();
        return t;
    }

    protected static object EnWert(System.Type t, string name) => System.Enum.Parse(t, name);

    protected static void Abstrakt(System.Type t)
    {
        if (!t.IsAbstract || t.IsSealed || t.IsInterface) Fail("Von der Klasse „" + t.Name + "“ sollen sich keine Objekte direkt erzeugen lassen. Sie dient nur als Grundlage für andere Klassen.");
        Ok();
    }

    protected static void NichtAbstrakt(System.Type t)
    {
        if (t.IsAbstract) Fail("Von der Klasse „" + t.Name + "“ sollen sich Objekte erzeugen lassen.");
        Ok();
    }

    protected static void Statisch(System.Type t)
    {
        if (!(t.IsAbstract && t.IsSealed)) Fail("Die Klasse „" + t.Name + "“ soll nur Mitglieder haben, die zur Klasse selbst gehören. Objekte davon soll man nicht erzeugen können.");
        Ok();
    }

    protected static void Erbt(System.Type t, System.Type basis)
    {
        if (t.BaseType != basis) Fail("Die Klasse „" + t.Name + "“ soll direkt von „" + basis.Name + "“ erben.");
        Ok();
    }

    protected static void Impl(System.Type t, System.Type schnittstelle)
    {
        if (!schnittstelle.IsAssignableFrom(t)) Fail("Die Klasse „" + t.Name + "“ soll das Interface „" + schnittstelle.Name + "“ umsetzen.");
        Ok();
    }

    // ------------------------------------------------------------ Mitglieder

    /// <summary>Öffentliche Eigenschaft. schreibbar: true = öffentlich änderbar, false = von außen nur lesbar, null = egal.</summary>
    protected static System.Reflection.PropertyInfo Eig(System.Type t, string name, System.Type typ, bool? schreibbar = true, bool statisch = false)
    {
        System.Reflection.PropertyInfo p = null;
        foreach (var x in t.GetProperties(Alle)) if (x.Name == name) { p = x; break; }
        if (p == null)
        {
            foreach (var f in t.GetFields(Alle))
                if (f.Name == name) Fail("„" + t.Name + "." + name + "“ ist bei dir ein Feld. Laut Vorgabe ist es eine Eigenschaft.");
            foreach (var x in t.GetProperties(Alle))
                if (string.Equals(x.Name, name, System.StringComparison.OrdinalIgnoreCase))
                    Fail("Die Eigenschaft „" + name + "“ fehlt in „" + t.Name + "“. Es gibt aber „" + x.Name + "“: Achte auf die Schreibweise.");
            Fail("Der Klasse „" + t.Name + "“ fehlt noch die Eigenschaft „" + name + "“.");
        }
        var get = p.GetGetMethod(true);
        if (get == null || !get.IsPublic) Fail("Die Eigenschaft „" + t.Name + "." + name + "“ soll von außen lesbar sein.");
        if (get.IsStatic != statisch)
            Fail(statisch ? "Die Eigenschaft „" + t.Name + "." + name + "“ soll zur Klasse selbst gehören, nicht zu einzelnen Objekten."
                          : "Die Eigenschaft „" + t.Name + "." + name + "“ soll zu jedem einzelnen Objekt gehören, nicht zur Klasse selbst.");
        if (p.PropertyType != typ) Fail("Die Eigenschaft „" + t.Name + "." + name + "“ hat bei dir den Datentyp " + N(p.PropertyType) + ". Vergleiche ihn mit der Vorgabe.");
        var set = p.GetSetMethod(true);
        bool oeffentlichSchreibbar = set != null && set.IsPublic && !IstInit(set);
        if (schreibbar == true && !oeffentlichSchreibbar) Fail("Die Eigenschaft „" + t.Name + "." + name + "“ soll sich auch von außen ändern lassen.");
        if (schreibbar == false && oeffentlichSchreibbar) Fail("Die Eigenschaft „" + t.Name + "." + name + "“ soll sich von außen nur lesen, aber nicht ändern lassen.");
        Ok();
        return p;
    }

    static bool IstInit(System.Reflection.MethodInfo set)
    {
        foreach (var m in set.ReturnParameter.GetRequiredCustomModifiers())
            if (m.Name == "IsExternalInit") return true;
        return false;
    }

    /// <summary>Feld. privat: true = von außen unsichtbar (private), false = öffentlich, null = egal.</summary>
    protected static System.Reflection.FieldInfo Feld(System.Type t, string name, System.Type typ, bool? privat = true, bool statisch = false)
    {
        System.Reflection.FieldInfo f = null;
        foreach (var x in t.GetFields(Alle)) if (x.Name == name) { f = x; break; }
        if (f == null)
        {
            foreach (var x in t.GetProperties(Alle))
                if (x.Name == name) Fail("„" + t.Name + "." + name + "“ ist bei dir eine Eigenschaft. Laut Vorgabe ist es ein Feld.");
            foreach (var x in t.GetFields(Alle))
                if (!x.Name.Contains("<") && string.Equals(x.Name, name, System.StringComparison.OrdinalIgnoreCase))
                    Fail("Das Feld „" + name + "“ fehlt in „" + t.Name + "“. Es gibt aber „" + x.Name + "“: Achte auf die Schreibweise.");
            Fail("Der Klasse „" + t.Name + "“ fehlt noch das Feld „" + name + "“.");
        }
        if (f.FieldType != typ) Fail("Das Feld „" + t.Name + "." + name + "“ hat bei dir den Datentyp " + N(f.FieldType) + ". Vergleiche ihn mit der Vorgabe.");
        if (f.IsStatic != statisch)
            Fail(statisch ? "Das Feld „" + t.Name + "." + name + "“ soll zur Klasse selbst gehören und für alle Objekte gemeinsam gelten."
                          : "Das Feld „" + t.Name + "." + name + "“ soll zu jedem einzelnen Objekt gehören.");
        if (privat == true && !f.IsPrivate) Fail("Das Feld „" + t.Name + "." + name + "“ ist bei dir von außen erreichbar. Laut Vorgabe soll es privat sein.");
        if (privat == false && !f.IsPublic) Fail("Das Feld „" + t.Name + "." + name + "“ soll von außen erreichbar sein.");
        Ok();
        return f;
    }

    /// <summary>Keine öffentlichen Felder: Daten nur über Eigenschaften und Methoden erreichbar.</summary>
    protected static void Gekapselt(System.Type t)
    {
        foreach (var f in t.GetFields(System.Reflection.BindingFlags.Public | System.Reflection.BindingFlags.Instance | System.Reflection.BindingFlags.DeclaredOnly))
            Fail("Das Feld „" + t.Name + "." + f.Name + "“ ist von außen direkt erreichbar. Die Daten sollen geschützt sein.");
        Ok();
    }

    protected static System.Reflection.ConstructorInfo Ktor(System.Type t, params System.Type[] p)
    {
        var k = t.GetConstructor(System.Reflection.BindingFlags.Public | System.Reflection.BindingFlags.NonPublic | System.Reflection.BindingFlags.Instance, null, p, null);
        if (k == null || !(k.IsPublic || (t.IsAbstract && k.IsFamily)))
            Fail("Der Klasse „" + t.Name + "“ fehlt noch ein öffentlicher Konstruktor " + (p.Length == 0 ? "ohne Parameter" : "mit den Parametern " + Liste(p)) + ".");
        Ok();
        return k;
    }

    /// <summary>Objekte nur mit Startwerten: kein öffentlicher Konstruktor ohne Parameter.</summary>
    protected static void OhneLeerKtor(System.Type t)
    {
        var k = t.GetConstructor(System.Type.EmptyTypes);
        if (k != null && k.IsPublic) Fail("Ein Objekt von „" + t.Name + "“ soll sich nur mit Startwerten erzeugen lassen, nicht ganz ohne Angaben.");
        Ok();
    }

    static System.Reflection.MethodInfo Suche(System.Type t, string name, System.Type rueck, System.Type[] p, bool statisch)
    {
        var namensgleich = new System.Collections.Generic.List<System.Reflection.MethodInfo>();
        foreach (var m in t.GetMethods(Alle)) if (m.Name == name && !m.IsSpecialName) namensgleich.Add(m);
        if (namensgleich.Count == 0)
        {
            foreach (var m in t.GetMethods(Alle))
                if (string.Equals(m.Name, name, System.StringComparison.OrdinalIgnoreCase))
                    Fail("Die Methode „" + name + "“ fehlt in „" + t.Name + "“. Es gibt aber „" + m.Name + "“: Achte auf die Schreibweise.");
            Fail("Der Klasse „" + t.Name + "“ fehlt noch die Methode „" + name + "“.");
        }
        System.Reflection.MethodInfo treffer = null;
        foreach (var m in namensgleich)
        {
            var ps = m.GetParameters();
            if (ps.Length != p.Length) continue;
            bool gleich = true;
            for (int i = 0; i < p.Length; i++) if (ps[i].ParameterType != p[i]) gleich = false;
            if (gleich) { treffer = m; break; }
        }
        if (treffer == null)
            Fail(namensgleich.Count == 1
                ? "Die Methode „" + t.Name + "." + name + "“ hat noch nicht die geforderten Parameter. Vergleiche Anzahl, Reihenfolge und Datentypen mit der Vorgabe."
                : "Die Methode „" + t.Name + "." + name + "“ mit den Parametern " + Liste(p) + " fehlt noch.");
        if (!treffer.IsPublic) Fail("Die Methode „" + t.Name + "." + name + "“ ist von außen nicht aufrufbar.");
        if (treffer.ReturnType != (rueck ?? typeof(void)))
            Fail("Die Methode „" + t.Name + "." + name + "“ hat bei dir den Rückgabetyp " + N(treffer.ReturnType) + ". Vergleiche ihn mit der Vorgabe.");
        if (treffer.IsStatic != statisch)
            Fail(statisch ? "Die Methode „" + t.Name + "." + name + "“ soll ohne Objekt direkt über die Klasse aufrufbar sein."
                          : "Die Methode „" + t.Name + "." + name + "“ soll zu jedem einzelnen Objekt gehören, nicht zur Klasse selbst.");
        Ok();
        return treffer;
    }

    /// <summary>Öffentliche Objektmethode mit Rückgabetyp (null = void) und Parametertypen.</summary>
    protected static System.Reflection.MethodInfo M(System.Type t, string name, System.Type rueck, params System.Type[] p) => Suche(t, name, rueck, p, false);

    /// <summary>Öffentliche Klassenmethode (static).</summary>
    protected static System.Reflection.MethodInfo MS(System.Type t, string name, System.Type rueck, params System.Type[] p) => Suche(t, name, rueck, p, true);

    protected static void Virtuell(System.Reflection.MethodInfo m)
    {
        if (!m.IsVirtual || m.IsFinal || m.IsAbstract) Fail("Die Methode „" + m.DeclaringType.Name + "." + m.Name + "“ soll eine Umsetzung haben, die abgeleitete Klassen ersetzen dürfen.");
        Ok();
    }

    protected static void AbstraktM(System.Reflection.MethodInfo m)
    {
        if (!m.IsAbstract || m.DeclaringType.IsInterface) Fail("Die Methode „" + m.DeclaringType.Name + "." + m.Name + "“ soll in dieser Klasse keine eigene Umsetzung haben. Jede abgeleitete Klasse liefert ihre eigene.");
        Ok();
    }

    /// <summary>Die Klasse überschreibt die Methode der Basisklasse selbst.</summary>
    protected static void Ueberschreibt(System.Type t, string name, params System.Type[] p)
    {
        var m = t.GetMethod(name, System.Reflection.BindingFlags.Public | System.Reflection.BindingFlags.Instance | System.Reflection.BindingFlags.DeclaredOnly, null, p, null);
        if (m == null) Fail("Die Klasse „" + t.Name + "“ soll für „" + name + "“ eine eigene Umsetzung mitbringen.");
        if (!m.IsVirtual || m.GetBaseDefinition().DeclaringType == t)
            Fail("„" + t.Name + "." + name + "“ verdeckt die Methode der Basisklasse nur. Sie soll sie überschreiben, damit auch über eine Variable vom Typ der Basisklasse die neue Umsetzung läuft.");
        Ok();
    }

    protected static void UeberschreibtEig(System.Type t, string name)
    {
        var p = t.GetProperty(name, System.Reflection.BindingFlags.Public | System.Reflection.BindingFlags.Instance | System.Reflection.BindingFlags.DeclaredOnly);
        var g = p?.GetGetMethod();
        if (g == null) Fail("Die Klasse „" + t.Name + "“ soll für die Eigenschaft „" + name + "“ eine eigene Umsetzung mitbringen.");
        if (!g.IsVirtual || g.GetBaseDefinition().DeclaringType == t)
            Fail("„" + t.Name + "." + name + "“ verdeckt die Eigenschaft der Basisklasse nur. Sie soll sie überschreiben.");
        Ok();
    }

    // ------------------------------------------------------------ Verhalten

    static System.Exception Innen(System.Reflection.TargetInvocationException e)
    {
        System.Exception x = e.InnerException ?? e;
        while (x is System.Reflection.TargetInvocationException t2 && t2.InnerException != null) x = t2.InnerException;
        if (x is System.OperationCanceledException || x is System.InsufficientExecutionStackException || x.GetType().Name == "__ProgrammEnde" || x is __PFehler)
            System.Runtime.ExceptionServices.ExceptionDispatchInfo.Capture(x).Throw();
        return x;
    }

    static string Erklaerung(System.Exception x)
    {
        if (x is System.NullReferenceException) return "Ein Objekt oder eine Liste wird benutzt, die noch gar nicht erzeugt wurde (null).";
        if (x is System.IndexOutOfRangeException || x is System.ArgumentOutOfRangeException && x.Message.Contains("index", System.StringComparison.OrdinalIgnoreCase))
            return "Es wurde auf eine Position außerhalb des Arrays oder der Liste zugegriffen.";
        if (x is System.DivideByZeroException) return "Es wurde durch 0 geteilt.";
        if (x is System.InvalidCastException) return "Ein Wert ließ sich nicht in den gewünschten Datentyp umwandeln.";
        if (x is System.StackOverflowException) return "Eine Methode ruft sich endlos selbst auf.";
        return x.Message;
    }

    static void Melden(System.Exception x, string wo)
    {
        var f = new __PFehler(wo + " ist ein Fehler aufgetreten: " + x.GetType().Name + " – " + Erklaerung(x));
        f.Data["innen"] = x;
        throw f;
    }

    protected static object Neu(System.Type t, params object[] a)
    {
        try { return System.Activator.CreateInstance(t, System.Reflection.BindingFlags.Public | System.Reflection.BindingFlags.Instance, null, a, De); }
        catch (System.Reflection.TargetInvocationException e) { Melden(Innen(e), "Beim Erzeugen eines „" + t.Name + "“-Objekts"); }
        catch (System.MissingMethodException) { Fail("Ich kann kein „" + t.Name + "“-Objekt mit " + (a.Length == 0 ? "leeren Klammern" : a.Length == 1 ? "einem Wert" : a.Length + " Werten") + " erzeugen: Der passende Konstruktor fehlt."); }
        catch (System.MemberAccessException) { Fail("Von „" + t.Name + "“ lassen sich keine Objekte erzeugen."); }
        return null;
    }

    protected static object Ruf(object o, string name, params object[] a) => Rufen(o.GetType(), o, name, a, false);
    protected static object RufS(System.Type t, string name, params object[] a) => Rufen(t, null, name, a, true);

    static object Rufen(System.Type t, object o, string name, object[] a, bool statisch)
    {
        var flags = System.Reflection.BindingFlags.Public | System.Reflection.BindingFlags.InvokeMethod | System.Reflection.BindingFlags.FlattenHierarchy
                    | (statisch ? System.Reflection.BindingFlags.Static : System.Reflection.BindingFlags.Instance);
        try { return t.InvokeMember(name, flags, null, o, a, De); }
        catch (System.Reflection.TargetInvocationException e) { Melden(Innen(e), "Beim Aufruf von „" + t.Name + "." + name + "“"); }
        catch (System.MissingMethodException) { Fail("Ich kann „" + t.Name + "." + name + "“ mit " + (a.Length == 0 ? "leeren Klammern" : a.Length == 1 ? "einem Wert" : a.Length + " Werten") + " nicht aufrufen. Prüfe Name, Parameter und Sichtbarkeit."); }
        catch (System.Reflection.AmbiguousMatchException) { Fail("Für „" + t.Name + "." + name + "“ passen mehrere Methoden gleichzeitig. Prüfe die Datentypen der Parameter."); }
        return null;
    }

    /// <summary>Ruft die Methode so auf, als stünde das Objekt in einer Variablen vom Typ typ (z. B. der Basisklasse).</summary>
    protected static object RufAls(System.Type typ, object o, string name, params object[] a)
    {
        System.Reflection.MethodInfo m = null;
        foreach (var x in typ.GetMethods(System.Reflection.BindingFlags.Public | System.Reflection.BindingFlags.Instance))
            if (x.Name == name && x.GetParameters().Length == a.Length) { m = x; break; }
        if (m == null && typ.IsInterface)
            foreach (var i in typ.GetInterfaces())
                foreach (var x in i.GetMethods())
                    if (x.Name == name && x.GetParameters().Length == a.Length) { m = x; break; }
        if (m == null) Fail("Über den Typ „" + typ.Name + "“ lässt sich „" + name + "“ nicht aufrufen.");
        try { return m.Invoke(o, System.Reflection.BindingFlags.Default, null, a, De); }
        catch (System.Reflection.TargetInvocationException e) { Melden(Innen(e), "Beim Aufruf von „" + typ.Name + "." + name + "“"); }
        catch (System.ArgumentException) { Fail("Die Werte passen nicht zu den Parametern von „" + typ.Name + "." + name + "“."); }
        return null;
    }

    protected static object Lies(object o, string name)
    {
        var p = o.GetType().GetProperty(name, Oeff | System.Reflection.BindingFlags.FlattenHierarchy);
        if (p == null || p.GetGetMethod() == null) Fail("Ich kann „" + o.GetType().Name + "." + name + "“ von außen nicht lesen.");
        try { return p.GetValue(o); }
        catch (System.Reflection.TargetInvocationException e) { Melden(Innen(e), "Beim Lesen von „" + o.GetType().Name + "." + name + "“"); }
        return null;
    }

    protected static object LiesS(System.Type t, string name)
    {
        var p = t.GetProperty(name, System.Reflection.BindingFlags.Public | System.Reflection.BindingFlags.Static | System.Reflection.BindingFlags.FlattenHierarchy);
        if (p != null) { try { return p.GetValue(null); } catch (System.Reflection.TargetInvocationException e) { Melden(Innen(e), "Beim Lesen von „" + t.Name + "." + name + "“"); } }
        var f = t.GetField(name, System.Reflection.BindingFlags.Public | System.Reflection.BindingFlags.Static | System.Reflection.BindingFlags.FlattenHierarchy);
        if (f != null) return f.GetValue(null);
        Fail("Ich kann „" + t.Name + "." + name + "“ von außen nicht lesen.");
        return null;
    }

    /// <summary>Privates oder öffentliches Feld lesen (für Kapselungs-Aufgaben).</summary>
    protected static object LiesFeld(object o, string name)
    {
        var t = o.GetType();
        while (t != null)
        {
            var f = t.GetField(name, System.Reflection.BindingFlags.Public | System.Reflection.BindingFlags.NonPublic | System.Reflection.BindingFlags.Instance | System.Reflection.BindingFlags.DeclaredOnly);
            if (f != null) return f.GetValue(o);
            t = t.BaseType;
        }
        Fail("Das Feld „" + name + "“ fehlt in „" + o.GetType().Name + "“.");
        return null;
    }

    protected static void Setz(object o, string name, object wert)
    {
        var p = o.GetType().GetProperty(name, Oeff | System.Reflection.BindingFlags.FlattenHierarchy);
        if (p == null || p.GetSetMethod() == null) Fail("Ich kann „" + o.GetType().Name + "." + name + "“ von außen nicht ändern.");
        try { p.SetValue(o, wert); }
        catch (System.Reflection.TargetInvocationException e) { Melden(Innen(e), "Beim Ändern von „" + o.GetType().Name + "." + name + "“"); }
    }

    /// <summary>Nutzercode soll hier einen Fehler auslösen (z. B. bei ungültigen Werten).</summary>
    protected static void Wirft(System.Action a, string meldung)
    {
        bool geworfen = false;
        try { a(); }
        catch (__PFehler f) when (f.Data["innen"] != null) { geworfen = true; }
        if (!geworfen) Fail(meldung);
        Ok();
    }

    /// <summary>Fängt alles ab, was der Nutzercode auf die Konsole schreibt.</summary>
    protected static string Ausgabe(System.Action a)
    {
        var alt = System.Console.Out;
        var sw = new System.IO.StringWriter(De);
        System.Console.SetOut(sw);
        try { a(); }
        finally { System.Console.SetOut(alt); }
        var zeilen = sw.ToString().Replace("\r\n", "\n").Split('\n');
        for (int i = 0; i < zeilen.Length; i++) zeilen[i] = zeilen[i].TrimEnd();
        return string.Join("\n", zeilen).Trim('\n');
    }

    static bool Zahl(object o) => o is int || o is long || o is double || o is decimal || o is float || o is short;

    protected static void Gleich(object erwartet, object ist, string was)
    {
        bool gleich;
        if (Zahl(erwartet) && Zahl(ist))
            gleich = System.Math.Abs(System.Convert.ToDouble(erwartet) - System.Convert.ToDouble(ist)) < 1e-9;
        else gleich = object.Equals(erwartet, ist);
        if (!gleich)
        {
            string text = was + ": erwartet " + W(erwartet) + ", bei dir " + W(ist) + ".";
            if (erwartet is string e && ist is string s && string.Equals(e.Trim(), s.Trim(), System.StringComparison.OrdinalIgnoreCase))
                text += " Achte auf Groß- und Kleinschreibung und Leerzeichen.";
            Fail(text);
        }
        Ok();
    }

    /// <summary>List&lt;T&gt; zu einem Typ aus dem Nutzercode.</summary>
    protected static System.Type ListeVon(System.Type t) => typeof(System.Collections.Generic.List<>).MakeGenericType(t);

    protected static int Anzahl(object sammlung)
    {
        if (sammlung == null) Fail("Die Liste fehlt noch: Sie ist null.");
        if (sammlung is System.Collections.ICollection c) return c.Count;
        int n = 0;
        foreach (var _ in (System.Collections.IEnumerable)sammlung) n++;
        return n;
    }

    protected static object Element(object sammlung, int index)
    {
        int i = 0;
        foreach (var x in (System.Collections.IEnumerable)sammlung) { if (i == index) return x; i++; }
        Fail("Die Liste hat weniger Einträge als erwartet.");
        return null;
    }
}
""";
}
