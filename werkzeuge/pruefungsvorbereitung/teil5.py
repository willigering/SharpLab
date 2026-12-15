from basis import block, aufgabe, uml, START

block("vererbung", "Vererbung, abstract und Interfaces",
      "Basisklassen und abgeleitete Klassen, Methoden überschreiben, abstrakte Klassen und Schnittstellen.")

aufgabe("pe01", "Geräte erben", "Vererbung",
r"""
**Situation:** Im Inventar gibt es Laptops und Drucker. Beide haben eine Inventarnummer und eine Bezeichnung, dazu jeweils eigene Angaben.

**Auftrag:** Setze die drei Diagramme um. `Laptop` und `Drucker` erben von `Geraet`.

""" + uml("Geraet", ["+ Inventarnummer: string", "+ Bezeichnung: string"], legende=False) + r"""

""" + uml("Laptop", ["+ AkkuStunden: int"], legende=False) + r"""

""" + uml("Drucker", ["+ Farbe: bool"]) + r"""

Alle Attribute sind öffentliche Eigenschaften. Die gemeinsamen Eigenschaften stehen nur in `Geraet`.
""",
r"""
var l = new Laptop();
l.Inventarnummer = "INV-100";
l.AkkuStunden = 9;
Console.WriteLine($"{l.Inventarnummer}: {l.AkkuStunden} Stunden Akku");

public class Geraet
{
    public string Inventarnummer { get; set; }
    public string Bezeichnung { get; set; }
}

public class Laptop : Geraet
{
    public int AkkuStunden { get; set; }
}

public class Drucker : Geraet
{
    public bool Farbe { get; set; }
}
""",
r"""
var tg = K("Geraet");
Eig(tg, "Inventarnummer", typeof(string));
Eig(tg, "Bezeichnung", typeof(string));
var tl = K("Laptop");
var td = K("Drucker");
Erbt(tl, tg);
Erbt(td, tg);
Eig(tl, "AkkuStunden", typeof(int));
Eig(td, "Farbe", typeof(bool));
var flags = System.Reflection.BindingFlags.Public | System.Reflection.BindingFlags.Instance | System.Reflection.BindingFlags.DeclaredOnly;
Wahr(tl.GetProperty("Inventarnummer", flags) == null && td.GetProperty("Inventarnummer", flags) == null,
    "Inventarnummer soll nur in Geraet stehen und von dort geerbt werden.");
var l = Neu(tl);
Setz(l, "Inventarnummer", "INV-100");
Setz(l, "AkkuStunden", 9);
Gleich("INV-100", Lies(l, "Inventarnummer"), "geerbte Inventarnummer eines Laptops");
Gleich(9, Lies(l, "AkkuStunden"), "AkkuStunden eines Laptops");
""",
[r"""
public class Geraet
{
    public string Inventarnummer { get; set; }
    public string Bezeichnung { get; set; }
}

public class Laptop
{
    public string Inventarnummer { get; set; }
    public string Bezeichnung { get; set; }
    public int AkkuStunden { get; set; }
}

public class Drucker : Geraet
{
    public bool Farbe { get; set; }
}
""", r"""
public class Geraet
{
    public string Inventarnummer { get; set; }
    public string Bezeichnung { get; set; }
}

public class Laptop : Geraet
{
    public string Inventarnummer { get; set; }
    public int AkkuStunden { get; set; }
}

public class Drucker : Geraet
{
    public bool Farbe { get; set; }
}
"""],
"Hinter dem Klassennamen gibst du an, von welcher Klasse geerbt wird. Was die Basisklasse schon hat, schreibst du kein zweites Mal.")

aufgabe("pe02", "Azubi ist eine Person", "Konstruktor der Basisklasse",
r"""
**Situation:** Im Ausbildungsportal ist jeder Azubi auch eine Person. Den Namen legt die Basisklasse fest.

**Auftrag:** Setze beide Diagramme um. `Azubi` erbt von `Person`.

""" + uml("Person", ["+ Name: string «Eigenschaft, von außen nur lesen»"], ["+ Person(name: string)", "+ Vorstellen(): string"], legende=False) + r"""

""" + uml("Azubi", ["+ Lehrjahr: int «Eigenschaft, von außen nur lesen»"], ["+ Azubi(name: string, lehrjahr: int)", "+ Status(): string"]) + r"""

- `Vorstellen` liefert zum Beispiel `Ich bin Kaya.`
- `Status` liefert zum Beispiel `Kaya, 2. Lehrjahr`.
- Liegt das Lehrjahr nicht zwischen 1 und 4, löst der Konstruktor von `Azubi` eine `ArgumentException` aus.
- Der Name kommt über den Konstruktor von `Person` ins Objekt.
""",
r"""
var a = new Azubi("Kaya", 2);
Console.WriteLine(a.Vorstellen());
Console.WriteLine(a.Status());

public class Person
{
    public string Name { get; private set; }

    public Person(string name)
    {
        Name = name;
    }

    public string Vorstellen()
    {
        return $"Ich bin {Name}.";
    }
}

public class Azubi : Person
{
    public int Lehrjahr { get; private set; }

    public Azubi(string name, int lehrjahr) : base(name)
    {
        if (lehrjahr < 1 || lehrjahr > 4)
            throw new ArgumentException("Das Lehrjahr muss zwischen 1 und 4 liegen.");
        Lehrjahr = lehrjahr;
    }

    public string Status()
    {
        return $"{Name}, {Lehrjahr}. Lehrjahr";
    }
}
""",
r"""
var tp = K("Person");
Eig(tp, "Name", typeof(string), false);
Ktor(tp, typeof(string));
M(tp, "Vorstellen", typeof(string));
var ta = K("Azubi");
Erbt(ta, tp);
Eig(ta, "Lehrjahr", typeof(int), false);
Ktor(ta, typeof(string), typeof(int));
M(ta, "Status", typeof(string));
Wahr(ta.GetProperty("Name", System.Reflection.BindingFlags.Public | System.Reflection.BindingFlags.Instance | System.Reflection.BindingFlags.DeclaredOnly) == null,
    "Name soll nur in Person stehen und an Azubi vererbt werden.");
var a = Neu(ta, "Kaya", 2);
Gleich("Kaya", Lies(a, "Name"), "Name eines neuen Azubis");
Gleich("Ich bin Kaya.", Ruf(a, "Vorstellen"), "Vorstellen() eines Azubis");
Gleich("Kaya, 2. Lehrjahr", Ruf(a, "Status"), "Status() von Kaya im 2. Lehrjahr");
Gleich("Ich bin Ott.", Ruf(Neu(tp, "Ott"), "Vorstellen"), "Vorstellen() einer Person");
Wirft(() => Neu(ta, "Ben", 0), "Ein Azubi im Lehrjahr 0 soll einen Fehler auslösen.");
Wirft(() => Neu(ta, "Ben", 5), "Ein Azubi im Lehrjahr 5 soll einen Fehler auslösen.");
""",
[r"""
public class Person
{
    public string Name { get; protected set; }
    public Person() { }
    public Person(string name) { Name = name; }
    public string Vorstellen() { return $"Ich bin {Name}."; }
}

public class Azubi : Person
{
    public int Lehrjahr { get; private set; }
    public Azubi(string name, int lehrjahr)
    {
        if (lehrjahr < 1 || lehrjahr > 4) throw new ArgumentException("ungültig");
        Lehrjahr = lehrjahr;
    }
    public string Status() { return $"{Name}, {Lehrjahr}. Lehrjahr"; }
}
"""],
"Der Konstruktor der abgeleiteten Klasse kann den Konstruktor der Basisklasse aufrufen und ihm den Namen weiterreichen.")

aufgabe("pe03", "Lkw beschreibt sich selbst", "virtual und override",
r"""
**Situation:** Der Fuhrpark beschreibt seine Fahrzeuge. Ein Lkw soll dabei zusätzlich seine Nutzlast nennen, auch wenn er in einer Variablen vom Typ `Fahrzeug` steckt.

**Auftrag:** Setze beide Diagramme um. `Lkw` erbt von `Fahrzeug`. Die Methode `Beschreibung` darf in abgeleiteten Klassen ersetzt werden, und `Lkw` ersetzt sie.

""" + uml("Fahrzeug", ["+ Kennzeichen: string"], ["+ Beschreibung(): string «überschreibbar»"], legende=False) + r"""

""" + uml("Lkw", ["+ NutzlastT: double"], ["+ Beschreibung(): string «überschreibt»"]) + r"""

| Objekt | Rückgabe von `Beschreibung()` |
|---|---|
| Fahrzeug LIP-X 1 | Fahrzeug LIP-X 1 |
| Lkw LIP-L 7 mit 7,5 t | Lkw LIP-L 7 mit 7,5 t Nutzlast |
""",
r"""
Fahrzeug f = new Lkw { Kennzeichen = "LIP-L 7", NutzlastT = 7.5 };
Console.WriteLine(f.Beschreibung());

public class Fahrzeug
{
    public string Kennzeichen { get; set; }

    public virtual string Beschreibung()
    {
        return $"Fahrzeug {Kennzeichen}";
    }
}

public class Lkw : Fahrzeug
{
    public double NutzlastT { get; set; }

    public override string Beschreibung()
    {
        return $"Lkw {Kennzeichen} mit {NutzlastT} t Nutzlast";
    }
}
""",
r"""
var tf = K("Fahrzeug");
Eig(tf, "Kennzeichen", typeof(string));
Virtuell(M(tf, "Beschreibung", typeof(string)));
var tl = K("Lkw");
Erbt(tl, tf);
Eig(tl, "NutzlastT", typeof(double));
Ueberschreibt(tl, "Beschreibung");
var f = Neu(tf);
Setz(f, "Kennzeichen", "LIP-X 1");
Gleich("Fahrzeug LIP-X 1", Ruf(f, "Beschreibung"), "Beschreibung eines Fahrzeugs");
var l = Neu(tl);
Setz(l, "Kennzeichen", "LIP-L 7"); Setz(l, "NutzlastT", 7.5);
Gleich("Lkw LIP-L 7 mit 7,5 t Nutzlast", RufAls(tf, l, "Beschreibung"), "Beschreibung eines Lkw in einer Variablen vom Typ Fahrzeug");
""",
[r"""
public class Fahrzeug
{
    public string Kennzeichen { get; set; }
    public string Beschreibung() { return $"Fahrzeug {Kennzeichen}"; }
}

public class Lkw : Fahrzeug
{
    public double NutzlastT { get; set; }
    public new string Beschreibung() { return $"Lkw {Kennzeichen} mit {NutzlastT} t Nutzlast"; }
}
""", r"""
public class Fahrzeug
{
    public string Kennzeichen { get; set; }
    public virtual string Beschreibung() { return $"Fahrzeug {Kennzeichen}"; }
}

public class Lkw : Fahrzeug
{
    public double NutzlastT { get; set; }
    public new string Beschreibung() { return $"Lkw {Kennzeichen} mit {NutzlastT} t Nutzlast"; }
}
"""],
"Die Basisklasse muss erlauben, dass ihre Methode ersetzt wird, und die abgeleitete Klasse muss ausdrücklich sagen, dass sie ersetzt.")

aufgabe("pe04", "Abstrakte Form", "Abstrakte Klasse",
r"""
**Situation:** Für die Raumplanung werden Flächen von Kreisen und Quadraten verglichen. Eine Form an sich gibt es nicht, nur konkrete Formen.

**Auftrag:** Setze die Diagramme um. `Form` ist abstrakt, `Kreis` und `Quadrat` erben von `Form`.

""" + uml("Form", [], ["+ Flaeche(): double «abstrakt»", "+ IstGroesserAls(andere: Form): bool"], stereotyp="abstrakt", legende=False) + r"""

""" + uml("Kreis", ["+ Radius: double «Eigenschaft, von außen nur lesen»"], ["+ Kreis(radius: double)", "+ Flaeche(): double"], legende=False) + r"""

""" + uml("Quadrat", ["+ Seite: double «Eigenschaft, von außen nur lesen»"], ["+ Quadrat(seite: double)", "+ Flaeche(): double"]) + r"""

- Kreisfläche: π · r². Quadratfläche: Seite · Seite.
- `IstGroesserAls` steht nur in `Form` und vergleicht die eigene Fläche mit der Fläche der anderen Form.
""",
r"""
Form a = new Kreis(1);
Form b = new Quadrat(2);
Console.WriteLine(a.IstGroesserAls(b));

public abstract class Form
{
    public abstract double Flaeche();

    public bool IstGroesserAls(Form andere)
    {
        return Flaeche() > andere.Flaeche();
    }
}

public class Kreis : Form
{
    public double Radius { get; private set; }

    public Kreis(double radius)
    {
        Radius = radius;
    }

    public override double Flaeche()
    {
        return Math.PI * Radius * Radius;
    }
}

public class Quadrat : Form
{
    public double Seite { get; private set; }

    public Quadrat(double seite)
    {
        Seite = seite;
    }

    public override double Flaeche()
    {
        return Seite * Seite;
    }
}
""",
r"""
var tf = K("Form");
Abstrakt(tf);
AbstraktM(M(tf, "Flaeche", typeof(double)));
M(tf, "IstGroesserAls", typeof(bool), tf);
var tk = K("Kreis");
var tq = K("Quadrat");
Erbt(tk, tf);
Erbt(tq, tf);
Eig(tk, "Radius", typeof(double), false);
Eig(tq, "Seite", typeof(double), false);
Ktor(tk, typeof(double));
Ktor(tq, typeof(double));
var k = Neu(tk, 1.0);
var q = Neu(tq, 2.0);
Gleich(System.Math.PI, Ruf(k, "Flaeche"), "Fläche eines Kreises mit Radius 1");
Gleich(4.0, Ruf(q, "Flaeche"), "Fläche eines Quadrats mit Seite 2");
Gleich(false, RufAls(tf, k, "IstGroesserAls", q), "Kreis(1).IstGroesserAls(Quadrat(2))");
Gleich(true, RufAls(tf, q, "IstGroesserAls", k), "Quadrat(2).IstGroesserAls(Kreis(1))");
Gleich(true, RufAls(tf, Neu(tk, 2.0), "IstGroesserAls", q), "Kreis(2).IstGroesserAls(Quadrat(2))");
""",
[r"""
public class Form
{
    public virtual double Flaeche() { return 0; }
    public bool IstGroesserAls(Form andere) { return Flaeche() > andere.Flaeche(); }
}

public class Kreis : Form
{
    public double Radius { get; private set; }
    public Kreis(double radius) { Radius = radius; }
    public override double Flaeche() { return Math.PI * Radius * Radius; }
}

public class Quadrat : Form
{
    public double Seite { get; private set; }
    public Quadrat(double seite) { Seite = seite; }
    public override double Flaeche() { return Seite * Seite; }
}
"""],
"Eine abstrakte Methode hat nur einen Kopf und keinen Rumpf. Jede abgeleitete Klasse muss sie dann selbst umsetzen.")

aufgabe("pe05", "Alles, was druckbar ist", "Interface",
r"""
**Situation:** Rechnungen und Lieferscheine haben nichts gemeinsam außer einer Sache: Man kann sie drucken. Eine Warteschlange soll beides annehmen.

**Auftrag:** Setze die Diagramme um. `Rechnung` und `Lieferschein` setzen das Interface `IDruckbar` um.

""" + uml("IDruckbar", [], ["+ Drucktext(): string"], stereotyp="interface", legende=False) + r"""

""" + uml("Rechnung", ["+ Nummer: int", "+ Betrag: decimal"], ["+ Drucktext(): string"], legende=False) + r"""

""" + uml("Lieferschein", ["+ Nummer: int", "+ Pakete: int"], ["+ Drucktext(): string"], legende=False) + r"""

""" + uml("Druckwarteschlange", ["- auftraege: List<IDruckbar>"], ["+ Einreihen(d: IDruckbar): void", "+ AlleDrucken(): List<string>"]) + r"""

| Objekt | `Drucktext()` |
|---|---|
| Rechnung 17 über 99,5 € | Rechnung 17: 99,50 € |
| Lieferschein 17 mit 3 Paketen | Lieferschein 17: 3 Pakete |

`AlleDrucken` liefert die Drucktexte in der Reihenfolge, in der sie eingereiht wurden.
""",
r"""
var schlange = new Druckwarteschlange();
schlange.Einreihen(new Rechnung { Nummer = 17, Betrag = 99.5m });
schlange.Einreihen(new Lieferschein { Nummer = 17, Pakete = 3 });
foreach (var text in schlange.AlleDrucken())
    Console.WriteLine(text);

public interface IDruckbar
{
    string Drucktext();
}

public class Rechnung : IDruckbar
{
    public int Nummer { get; set; }
    public decimal Betrag { get; set; }

    public string Drucktext()
    {
        return $"Rechnung {Nummer}: {Betrag:0.00} €";
    }
}

public class Lieferschein : IDruckbar
{
    public int Nummer { get; set; }
    public int Pakete { get; set; }

    public string Drucktext()
    {
        return $"Lieferschein {Nummer}: {Pakete} Pakete";
    }
}

public class Druckwarteschlange
{
    private List<IDruckbar> auftraege = new List<IDruckbar>();

    public void Einreihen(IDruckbar d)
    {
        auftraege.Add(d);
    }

    public List<string> AlleDrucken()
    {
        var texte = new List<string>();
        foreach (var d in auftraege)
            texte.Add(d.Drucktext());
        return texte;
    }
}
""",
r"""
var ti = I("IDruckbar");
M(ti, "Drucktext", typeof(string));
var tr = K("Rechnung");
var tl = K("Lieferschein");
Impl(tr, ti);
Impl(tl, ti);
Eig(tr, "Nummer", typeof(int)); Eig(tr, "Betrag", typeof(decimal));
Eig(tl, "Nummer", typeof(int)); Eig(tl, "Pakete", typeof(int));
var tw = K("Druckwarteschlange");
Feld(tw, "auftraege", ListeVon(ti));
M(tw, "Einreihen", null, ti);
M(tw, "AlleDrucken", typeof(System.Collections.Generic.List<string>));
var r = Neu(tr); Setz(r, "Nummer", 17); Setz(r, "Betrag", 99.5m);
var l = Neu(tl); Setz(l, "Nummer", 17); Setz(l, "Pakete", 3);
Gleich("Rechnung 17: 99,50 €", RufAls(ti, r, "Drucktext"), "Drucktext der Rechnung");
Gleich("Lieferschein 17: 3 Pakete", RufAls(ti, l, "Drucktext"), "Drucktext des Lieferscheins");
var w = Neu(tw);
Ruf(w, "Einreihen", l);
Ruf(w, "Einreihen", r);
var texte = Ruf(w, "AlleDrucken");
Gleich(2, Anzahl(texte), "Zahl der Drucktexte");
Gleich("Lieferschein 17: 3 Pakete", Element(texte, 0), "erster Drucktext");
Gleich("Rechnung 17: 99,50 €", Element(texte, 1), "zweiter Drucktext");
""",
[r"""
public interface IDruckbar
{
    string Drucktext();
}

public class Rechnung
{
    public int Nummer { get; set; }
    public decimal Betrag { get; set; }
    public string Drucktext() { return $"Rechnung {Nummer}: {Betrag:0.00} €"; }
}

public class Lieferschein : IDruckbar
{
    public int Nummer { get; set; }
    public int Pakete { get; set; }
    public string Drucktext() { return $"Lieferschein {Nummer}: {Pakete} Pakete"; }
}

public class Druckwarteschlange
{
    private List<IDruckbar> auftraege = new List<IDruckbar>();
    public void Einreihen(IDruckbar d) { auftraege.Add(d); }
    public List<string> AlleDrucken()
    {
        var texte = new List<string>();
        foreach (var d in auftraege) texte.Add(d.Drucktext());
        return texte;
    }
}
"""],
"Ein Interface legt nur fest, welche Methoden es geben muss. Die Klassen schreiben hinter ihren Namen, welches Interface sie erfüllen.")

aufgabe("pe06", "Lohnabrechnung", "Polymorphie",
r"""
**Situation:** Im Lohnbüro gibt es Festangestellte mit Monatsgehalt und Aushilfen, die nach Stunden bezahlt werden. Das Lohnbüro will einfach alle in einer Liste zusammenrechnen.

**Auftrag:** Setze die Diagramme um. `Mitarbeiter` ist abstrakt, `Festangestellter` und `Aushilfe` erben davon.

""" + uml("Mitarbeiter", ["+ Name: string «Eigenschaft, von außen nur lesen»"], ["# Mitarbeiter(name: string)", "+ Monatslohn(): decimal «abstrakt»"], stereotyp="abstrakt", legende=False) + r"""

""" + uml("Festangestellter", ["+ Gehalt: decimal «Eigenschaft, von außen nur lesen»"], ["+ Festangestellter(name: string, gehalt: decimal)", "+ Monatslohn(): decimal"], legende=False) + r"""

""" + uml("Aushilfe", ["+ Stunden: int «Eigenschaft, von außen nur lesen»", "+ Stundenlohn: decimal «Eigenschaft, von außen nur lesen»"], ["+ Aushilfe(name: string, stunden: int, stundenlohn: decimal)", "+ Monatslohn(): decimal"], legende=False) + r"""

""" + uml("Lohnbuero", [], ["+ Summe(liste: List<Mitarbeiter>): decimal"]) + r"""

- Bei Festangestellten ist der Monatslohn das Gehalt, bei Aushilfen Stunden mal Stundenlohn.
- `Summe` addiert die Monatslöhne aller Mitarbeiter in der Liste.
""",
r"""
var liste = new List<Mitarbeiter>
{
    new Festangestellter("Kaya", 3500m),
    new Aushilfe("Ott", 40, 13.5m),
};
Console.WriteLine(new Lohnbuero().Summe(liste));

public abstract class Mitarbeiter
{
    public string Name { get; private set; }

    protected Mitarbeiter(string name)
    {
        Name = name;
    }

    public abstract decimal Monatslohn();
}

public class Festangestellter : Mitarbeiter
{
    public decimal Gehalt { get; private set; }

    public Festangestellter(string name, decimal gehalt) : base(name)
    {
        Gehalt = gehalt;
    }

    public override decimal Monatslohn()
    {
        return Gehalt;
    }
}

public class Aushilfe : Mitarbeiter
{
    public int Stunden { get; private set; }
    public decimal Stundenlohn { get; private set; }

    public Aushilfe(string name, int stunden, decimal stundenlohn) : base(name)
    {
        Stunden = stunden;
        Stundenlohn = stundenlohn;
    }

    public override decimal Monatslohn()
    {
        return Stunden * Stundenlohn;
    }
}

public class Lohnbuero
{
    public decimal Summe(List<Mitarbeiter> liste)
    {
        decimal summe = 0;
        foreach (var m in liste)
            summe += m.Monatslohn();
        return summe;
    }
}
""",
r"""
var tm = K("Mitarbeiter");
Abstrakt(tm);
Eig(tm, "Name", typeof(string), false);
Ktor(tm, typeof(string));
AbstraktM(M(tm, "Monatslohn", typeof(decimal)));
var tf = K("Festangestellter");
var ta = K("Aushilfe");
Erbt(tf, tm);
Erbt(ta, tm);
Eig(tf, "Gehalt", typeof(decimal), false);
Eig(ta, "Stunden", typeof(int), false);
Eig(ta, "Stundenlohn", typeof(decimal), false);
Ktor(tf, typeof(string), typeof(decimal));
Ktor(ta, typeof(string), typeof(int), typeof(decimal));
var tb = K("Lohnbuero");
M(tb, "Summe", typeof(decimal), ListeVon(tm));
var f = Neu(tf, "Kaya", 3500m);
var a = Neu(ta, "Ott", 40, 13.5m);
Gleich("Kaya", Lies(f, "Name"), "Name der Festangestellten");
Gleich(3500m, RufAls(tm, f, "Monatslohn"), "Monatslohn von Kaya");
Gleich(540m, RufAls(tm, a, "Monatslohn"), "Monatslohn der Aushilfe Ott (40 Stunden zu 13,50 €)");
var liste = (System.Collections.IList)System.Activator.CreateInstance(ListeVon(tm));
liste.Add(f); liste.Add(a); liste.Add(Neu(ta, "Berg", 10, 15m));
Gleich(4190m, Ruf(Neu(tb), "Summe", liste), "Summe für Kaya, Ott und Berg");
Gleich(0m, Ruf(Neu(tb), "Summe", System.Activator.CreateInstance(ListeVon(tm))), "Summe einer leeren Liste");
""",
[r"""
public abstract class Mitarbeiter
{
    public string Name { get; private set; }
    protected Mitarbeiter(string name) { Name = name; }
    public abstract decimal Monatslohn();
}

public class Festangestellter : Mitarbeiter
{
    public decimal Gehalt { get; private set; }
    public Festangestellter(string name, decimal gehalt) : base(name) { Gehalt = gehalt; }
    public override decimal Monatslohn() { return Gehalt; }
}

public class Aushilfe : Mitarbeiter
{
    public int Stunden { get; private set; }
    public decimal Stundenlohn { get; private set; }
    public Aushilfe(string name, int stunden, decimal stundenlohn) : base(name) { Stunden = stunden; Stundenlohn = stundenlohn; }
    public override decimal Monatslohn() { return Stundenlohn; }
}

public class Lohnbuero
{
    public decimal Summe(List<Mitarbeiter> liste)
    {
        decimal summe = 0;
        foreach (var m in liste) summe += m.Monatslohn();
        return summe;
    }
}
"""],
"Das Lohnbüro muss nicht wissen, welche Art Mitarbeiter es vor sich hat. Es fragt jeden nach seinem Monatslohn.")

aufgabe("pe07", "Sparkonto mit Zinsen", "protected",
r"""
**Situation:** Ein Sparkonto ist ein Konto mit Zinsen. Der Kontostand liegt in einem Feld, das von außen unsichtbar ist, das die abgeleitete Klasse aber benutzen darf.

**Auftrag:** Setze beide Diagramme um. `Sparkonto` erbt von `Konto`.

""" + uml("Konto", ["# saldo: decimal", "+ Saldo: decimal «Eigenschaft, nur lesen, liefert saldo»"], ["+ Einzahlen(betrag: decimal): void"], legende=False) + r"""

""" + uml("Sparkonto", ["+ Zinssatz: decimal «Eigenschaft, von außen nur lesen»"], ["+ Sparkonto(zinssatz: decimal)", "+ ZinsenGutschreiben(): decimal"]) + r"""

- `Einzahlen` erhöht den Saldo um den Betrag. Beträge von 0 oder kleiner werden nicht beachtet.
- `ZinsenGutschreiben` berechnet Saldo mal Zinssatz, rundet kaufmännisch auf zwei Nachkommastellen, schreibt den Betrag dem Saldo gut und liefert ihn.
- Ein Zinssatz von 0,02 bedeutet 2 Prozent.
""",
r"""
var konto = new Sparkonto(0.02m);
konto.Einzahlen(1000m);
Console.WriteLine($"Zinsen: {konto.ZinsenGutschreiben()} €, neuer Saldo: {konto.Saldo} €");

public class Konto
{
    protected decimal saldo;

    public decimal Saldo
    {
        get { return saldo; }
    }

    public void Einzahlen(decimal betrag)
    {
        if (betrag > 0)
            saldo += betrag;
    }
}

public class Sparkonto : Konto
{
    public decimal Zinssatz { get; private set; }

    public Sparkonto(decimal zinssatz)
    {
        Zinssatz = zinssatz;
    }

    public decimal ZinsenGutschreiben()
    {
        decimal zinsen = Math.Round(saldo * Zinssatz, 2, MidpointRounding.AwayFromZero);
        saldo += zinsen;
        return zinsen;
    }
}
""",
r"""
var tk = K("Konto");
var f = Feld(tk, "saldo", typeof(decimal), null);
Wahr(f.IsFamily, "Das Feld „Konto.saldo“ soll von außen unsichtbar sein, in abgeleiteten Klassen aber benutzt werden können.");
Eig(tk, "Saldo", typeof(decimal), false);
M(tk, "Einzahlen", null, typeof(decimal));
var ts = K("Sparkonto");
Erbt(ts, tk);
Eig(ts, "Zinssatz", typeof(decimal), false);
Ktor(ts, typeof(decimal));
M(ts, "ZinsenGutschreiben", typeof(decimal));
var s = Neu(ts, 0.02m);
Ruf(s, "Einzahlen", 1000m);
Ruf(s, "Einzahlen", -50m);
Gleich(1000m, Lies(s, "Saldo"), "Saldo nach Einzahlen(1000) und Einzahlen(-50)");
Gleich(20m, Ruf(s, "ZinsenGutschreiben"), "Zinsen bei 1000 € und 2 %");
Gleich(1020m, Lies(s, "Saldo"), "Saldo nach der Zinsgutschrift");
Gleich(20.4m, Ruf(s, "ZinsenGutschreiben"), "Zinsen bei 1020 € und 2 %");
var s2 = Neu(ts, 0.015m);
Ruf(s2, "Einzahlen", 333.33m);
Gleich(5m, Ruf(s2, "ZinsenGutschreiben"), "Zinsen bei 333,33 € und 1,5 %");
Gleich(338.33m, LiesFeld(s2, "saldo"), "Feld saldo nach der Zinsgutschrift");
""",
[r"""
public class Konto
{
    private decimal saldo;
    public decimal Saldo { get { return saldo; } protected set { saldo = value; } }
    public void Einzahlen(decimal betrag) { if (betrag > 0) saldo += betrag; }
}

public class Sparkonto : Konto
{
    public decimal Zinssatz { get; private set; }
    public Sparkonto(decimal zinssatz) { Zinssatz = zinssatz; }
    public decimal ZinsenGutschreiben()
    {
        decimal zinsen = Math.Round(Saldo * Zinssatz, 2, MidpointRounding.AwayFromZero);
        Saldo += zinsen;
        return zinsen;
    }
}
""", r"""
public class Konto
{
    protected decimal saldo;
    public decimal Saldo { get { return saldo; } }
    public void Einzahlen(decimal betrag) { if (betrag > 0) saldo += betrag; }
}

public class Sparkonto : Konto
{
    public decimal Zinssatz { get; private set; }
    public Sparkonto(decimal zinssatz) { Zinssatz = zinssatz; }
    public decimal ZinsenGutschreiben()
    {
        decimal zinsen = saldo * Zinssatz;
        saldo += zinsen;
        return zinsen;
    }
}
"""],
"Das Rautezeichen im Diagramm steht für eine Sichtbarkeit zwischen öffentlich und privat.")

aufgabe("pe08", "Artikel als Text", "ToString überschreiben",
r"""
**Situation:** Im Lagerprogramm sollen Artikel überall, wo sie als Text gebraucht werden, gleich aussehen, etwa in Ausgaben und Listen.

**Auftrag:** Setze das Diagramm um. `ToString` ist die Methode, die jede Klasse von `object` erbt. `Artikel` ersetzt sie durch eine eigene Fassung.

""" + uml("Artikel", ["+ Nummer: int «Eigenschaft, von außen nur lesen»", "+ Name: string «Eigenschaft, von außen nur lesen»", "+ Preis: decimal «Eigenschaft, von außen nur lesen»"], ["+ Artikel(nummer: int, name: string, preis: decimal)", "+ ToString(): string «überschreibt»"]) + r"""

`ToString` liefert zum Beispiel `4711 Kabel (2,50 €)` für Artikel 4711 namens Kabel zu 2,50 €.
""",
r"""
var a = new Artikel(4711, "Kabel", 2.5m);
Console.WriteLine(a);

public class Artikel
{
    public int Nummer { get; private set; }
    public string Name { get; private set; }
    public decimal Preis { get; private set; }

    public Artikel(int nummer, string name, decimal preis)
    {
        Nummer = nummer;
        Name = name;
        Preis = preis;
    }

    public override string ToString()
    {
        return $"{Nummer} {Name} ({Preis:0.00} €)";
    }
}
""",
r"""
var t = K("Artikel");
Eig(t, "Nummer", typeof(int), false);
Eig(t, "Name", typeof(string), false);
Eig(t, "Preis", typeof(decimal), false);
Ktor(t, typeof(int), typeof(string), typeof(decimal));
Ueberschreibt(t, "ToString");
var a = Neu(t, 4711, "Kabel", 2.5m);
Gleich("4711 Kabel (2,50 €)", RufAls(typeof(object), a, "ToString"), "ToString() von Artikel 4711");
Gleich("Artikel: 815 Maus (19,99 €)", "Artikel: " + Neu(t, 815, "Maus", 19.99m), "Artikel in einem zusammengesetzten Text");
""",
[r"""
public class Artikel
{
    public int Nummer { get; private set; }
    public string Name { get; private set; }
    public decimal Preis { get; private set; }
    public Artikel(int nummer, string name, decimal preis) { Nummer = nummer; Name = name; Preis = preis; }
    public new string ToString() { return $"{Nummer} {Name} ({Preis:0.00} €)"; }
}
""", r"""
public class Artikel
{
    public int Nummer { get; private set; }
    public string Name { get; private set; }
    public decimal Preis { get; private set; }
    public Artikel(int nummer, string name, decimal preis) { Nummer = nummer; Name = name; Preis = preis; }
    public override string ToString() { return $"{Nummer} {Name} ({Preis} €)"; }
}
"""],
"Jede Klasse erbt von object. Die geerbte Methode ist überschreibbar, du musst nur ausdrücklich sagen, dass du sie überschreibst.")

aufgabe("pe09", "Switch mit zwei Schnittstellen", "Mehrere Interfaces",
r"""
**Situation:** Das Energiemonitoring kennt Geräte, die man schalten kann, und Geräte, deren Verbrauch man messen kann. Ein Switch im Netzwerkschrank ist beides.

**Auftrag:** Setze die Diagramme um. `Switch` setzt beide Interfaces um.

""" + uml("ISchaltbar", ["+ An: bool «Eigenschaft, nur lesen»"], ["+ Einschalten(): void", "+ Ausschalten(): void"], stereotyp="interface", legende=False) + r"""

""" + uml("IMessbar", [], ["+ VerbrauchWatt(): double"], stereotyp="interface", legende=False) + r"""

""" + uml("Switch", ["+ An: bool «Eigenschaft, von außen nur lesen»", "+ Ports: int «Eigenschaft, von außen nur lesen»"], ["+ Switch(ports: int)", "+ Einschalten(): void", "+ Ausschalten(): void", "+ VerbrauchWatt(): double"]) + r"""

- Ein neuer Switch ist aus.
- Eingeschaltet verbraucht er 2 Watt plus 0,5 Watt je Port, ausgeschaltet 0,8 Watt im Standby.
""",
r"""
var sw = new Switch(24);
sw.Einschalten();
Console.WriteLine($"{sw.VerbrauchWatt()} W");

public interface ISchaltbar
{
    bool An { get; }
    void Einschalten();
    void Ausschalten();
}

public interface IMessbar
{
    double VerbrauchWatt();
}

public class Switch : ISchaltbar, IMessbar
{
    public bool An { get; private set; }
    public int Ports { get; private set; }

    public Switch(int ports)
    {
        Ports = ports;
    }

    public void Einschalten() { An = true; }
    public void Ausschalten() { An = false; }

    public double VerbrauchWatt()
    {
        return An ? 2 + 0.5 * Ports : 0.8;
    }
}
""",
r"""
var ts = I("ISchaltbar");
Eig(ts, "An", typeof(bool), false);
M(ts, "Einschalten", null);
M(ts, "Ausschalten", null);
var tm = I("IMessbar");
M(tm, "VerbrauchWatt", typeof(double));
var t = K("Switch");
Impl(t, ts);
Impl(t, tm);
Eig(t, "An", typeof(bool), false);
Eig(t, "Ports", typeof(int), false);
Ktor(t, typeof(int));
var sw = Neu(t, 24);
Gleich(false, Lies(sw, "An"), "An bei einem neuen Switch");
Gleich(0.8, RufAls(tm, sw, "VerbrauchWatt"), "VerbrauchWatt eines ausgeschalteten Switch");
RufAls(ts, sw, "Einschalten");
Gleich(true, Lies(sw, "An"), "An nach Einschalten");
Gleich(14.0, RufAls(tm, sw, "VerbrauchWatt"), "VerbrauchWatt eines eingeschalteten Switch mit 24 Ports");
RufAls(ts, sw, "Ausschalten");
Gleich(0.8, RufAls(tm, sw, "VerbrauchWatt"), "VerbrauchWatt nach Ausschalten");
""",
[r"""
public interface ISchaltbar
{
    bool An { get; }
    void Einschalten();
    void Ausschalten();
}

public interface IMessbar
{
    double VerbrauchWatt();
}

public class Switch : ISchaltbar
{
    public bool An { get; private set; }
    public int Ports { get; private set; }
    public Switch(int ports) { Ports = ports; }
    public void Einschalten() { An = true; }
    public void Ausschalten() { An = false; }
    public double VerbrauchWatt() { return An ? 2 + 0.5 * Ports : 0.8; }
}
""", r"""
public interface ISchaltbar
{
    bool An { get; set; }
    void Einschalten();
    void Ausschalten();
}

public interface IMessbar
{
    double VerbrauchWatt();
}

public class Switch : ISchaltbar, IMessbar
{
    public bool An { get; set; }
    public int Ports { get; private set; }
    public Switch(int ports) { Ports = ports; }
    public void Einschalten() { An = true; }
    public void Ausschalten() { An = false; }
    public double VerbrauchWatt() { return An ? 2 + 0.5 * Ports : 0.8; }
}
"""],
"Eine Klasse darf mehrere Interfaces umsetzen. Du trennst sie hinter dem Klassennamen mit Kommas.")

aufgabe("pe10", "Fehler beim Bus", "Fehler finden",
r"""
**Situation:** Im Fuhrpark ist ein Bus ein Fahrzeug. Der Code im Editor lässt sich übersetzen, aber der Bus kennt sein Kennzeichen nicht, und in einer Variablen vom Typ `Fahrzeug` beschreibt er sich falsch.

**Auftrag:** Finde und korrigiere die drei Fehler, sodass der Code zur Vorgabe passt.

""" + uml("Fahrzeug", ["+ Kennzeichen: string «Eigenschaft, von außen nur lesen»"], ["+ Fahrzeug(kennzeichen: string)", "+ Beschreibung(): string «überschreibbar»"], legende=False) + r"""

""" + uml("Bus", ["+ Sitze: int «Eigenschaft, von außen nur lesen»"], ["+ Bus(kennzeichen: string, sitze: int)", "+ Beschreibung(): string «überschreibt»"]) + r"""

| Objekt | Rückgabe von `Beschreibung()` |
|---|---|
| Fahrzeug DT-F 1 | Fahrzeug DT-F 1 |
| Bus DT-B 9 mit 50 Sitzen | Bus DT-B 9 mit 50 Sitzen |
""",
r"""
Fahrzeug f = new Bus("DT-B 9", 50);
Console.WriteLine(f.Beschreibung());

public class Fahrzeug
{
    public string Kennzeichen { get; private set; }

    public Fahrzeug(string kennzeichen)
    {
        Kennzeichen = kennzeichen;
    }

    public virtual string Beschreibung()
    {
        return "Fahrzeug " + Kennzeichen;
    }
}

public class Bus : Fahrzeug
{
    public int Sitze { get; private set; }

    public Bus(string kennzeichen, int sitze) : base(kennzeichen)
    {
        Sitze = sitze;
    }

    public override string Beschreibung()
    {
        return $"Bus {Kennzeichen} mit {Sitze} Sitzen";
    }
}
""",
r"""
var tf = K("Fahrzeug");
Eig(tf, "Kennzeichen", typeof(string), false);
Ktor(tf, typeof(string));
Virtuell(M(tf, "Beschreibung", typeof(string)));
var tb = K("Bus");
Erbt(tb, tf);
Eig(tb, "Sitze", typeof(int), false);
Ktor(tb, typeof(string), typeof(int));
var b = Neu(tb, "DT-B 9", 50);
Gleich("DT-B 9", Lies(b, "Kennzeichen"), "Kennzeichen von new Bus(„DT-B 9“, 50)");
Ueberschreibt(tb, "Beschreibung");
Gleich("Bus DT-B 9 mit 50 Sitzen", RufAls(tf, b, "Beschreibung"), "Beschreibung des Busses in einer Variablen vom Typ Fahrzeug");
Gleich("Fahrzeug DT-F 1", Ruf(Neu(tf, "DT-F 1"), "Beschreibung"), "Beschreibung eines Fahrzeugs");
""",
[r"""
public class Fahrzeug
{
    public string Kennzeichen { get; private set; }
    public Fahrzeug(string kennzeichen) { Kennzeichen = kennzeichen; }
    public virtual string Beschreibung() { return "Fahrzeug " + Kennzeichen; }
}

public class Bus : Fahrzeug
{
    public int Sitze { get; private set; }
    public Bus(string kennzeichen, int sitze) : base("unbekannt") { Sitze = sitze; }
    public override string Beschreibung() { return $"Bus {Kennzeichen} mit {Sitze} Sitzen"; }
}
"""],
"Schau dir an, was an den Konstruktor der Basisklasse weitergereicht wird, und wie die beiden Beschreibung-Methoden zusammenspielen.",
start=r"""
// Hier oben kannst du die Klassen ausprobieren.
// Die Prüfung beachtet diesen Teil nicht.
Fahrzeug f = new Bus("DT-B 9", 50);
Console.WriteLine(f.Beschreibung());

public class Fahrzeug
{
    public string Kennzeichen { get; private set; }

    public Fahrzeug(string kennzeichen)
    {
        Kennzeichen = kennzeichen;
    }

    public string Beschreibung()
    {
        return "Fahrzeug " + Kennzeichen;
    }
}

public class Bus : Fahrzeug
{
    public int Sitze { get; private set; }

    public Bus(string kennzeichen, int sitze) : base("unbekannt")
    {
        Sitze = sitze;
    }

    public new string Beschreibung()
    {
        return $"Bus {Kennzeichen} mit {Sitze} Sitzen";
    }
}
""")

BENACHRICHTIGUNG = r"""
public abstract class Benachrichtigung
{
    public string Empfaenger { get; private set; }

    protected Benachrichtigung(string empfaenger)
    {
        Empfaenger = empfaenger;
    }

    public abstract string Senden(string text);
}

public class Email : Benachrichtigung
{
    public Email(string adresse) : base(adresse)
    {
    }

    public override string Senden(string text)
    {
        return $"E-Mail an {Empfaenger}: {text}";
    }
}
"""

aufgabe("pe11", "SMS ergänzen", "Code ergänzen",
r"""
**Situation:** Das Monitoring verschickt Warnungen. Die abstrakte Klasse `Benachrichtigung` und die Klasse `Email` stehen schon im Editor. Es fehlen die SMS und ein Verteiler, der eine Warnung an alle schickt.

**Auftrag:** Ergänze die Klassen `Sms` und `Verteiler`.

""" + uml("Sms", [], ["+ Sms(nummer: string)", "+ Senden(text: string): string «überschreibt»"], legende=False) + r"""

""" + uml("Verteiler", ["- empfaenger: List<Benachrichtigung>"], ["+ Hinzufuegen(b: Benachrichtigung): void", "+ Warnen(text: string): List<string>"]) + r"""

- `Sms` erbt von `Benachrichtigung`. `Senden` liefert zum Beispiel `SMS an 0170 1234567: Server down`.
- Ist der Text einer SMS länger als 160 Zeichen, löst `Senden` eine `ArgumentException` aus.
- `Warnen` schickt den Text an alle Empfänger und liefert die Rückgaben von `Senden` in der Reihenfolge, in der sie hinzugefügt wurden.
""",
r"""
var v = new Verteiler();
v.Hinzufuegen(new Email("admin@netzwerk-detmold.de"));
v.Hinzufuegen(new Sms("0170 1234567"));
foreach (var zeile in v.Warnen("Server down"))
    Console.WriteLine(zeile);
""" + BENACHRICHTIGUNG + r"""
public class Sms : Benachrichtigung
{
    public Sms(string nummer) : base(nummer)
    {
    }

    public override string Senden(string text)
    {
        if (text.Length > 160)
            throw new ArgumentException("Eine SMS darf höchstens 160 Zeichen haben.");
        return $"SMS an {Empfaenger}: {text}";
    }
}

public class Verteiler
{
    private List<Benachrichtigung> empfaenger = new List<Benachrichtigung>();

    public void Hinzufuegen(Benachrichtigung b)
    {
        empfaenger.Add(b);
    }

    public List<string> Warnen(string text)
    {
        var ergebnisse = new List<string>();
        foreach (var b in empfaenger)
            ergebnisse.Add(b.Senden(text));
        return ergebnisse;
    }
}
""",
r"""
var tb = K("Benachrichtigung");
Abstrakt(tb);
var te = K("Email");
var ts = K("Sms");
Erbt(ts, tb);
Ktor(ts, typeof(string));
Ueberschreibt(ts, "Senden", typeof(string));
var tv = K("Verteiler");
Feld(tv, "empfaenger", ListeVon(tb));
M(tv, "Hinzufuegen", null, tb);
M(tv, "Warnen", typeof(System.Collections.Generic.List<string>), typeof(string));
var sms = Neu(ts, "0170 1234567");
Gleich("0170 1234567", Lies(sms, "Empfaenger"), "Empfaenger einer neuen SMS");
Gleich("SMS an 0170 1234567: Server down", RufAls(tb, sms, "Senden", "Server down"), "Senden(„Server down“) per SMS");
Gleich("SMS an 0170 1234567: " + new string('x', 160), Ruf(sms, "Senden", new string('x', 160)), "Senden mit genau 160 Zeichen");
Wirft(() => Ruf(sms, "Senden", new string('x', 161)), "Eine SMS mit 161 Zeichen soll einen Fehler auslösen.");
var v = Neu(tv);
Ruf(v, "Hinzufuegen", Neu(te, "admin@netzwerk-detmold.de"));
Ruf(v, "Hinzufuegen", sms);
var zeilen = Ruf(v, "Warnen", "USV meldet Stromausfall");
Gleich(2, Anzahl(zeilen), "Zahl der versendeten Warnungen");
Gleich("E-Mail an admin@netzwerk-detmold.de: USV meldet Stromausfall", Element(zeilen, 0), "erste Warnung");
Gleich("SMS an 0170 1234567: USV meldet Stromausfall", Element(zeilen, 1), "zweite Warnung");
""",
[r"""
public abstract class Benachrichtigung
{
    public string Empfaenger { get; private set; }
    protected Benachrichtigung(string empfaenger) { Empfaenger = empfaenger; }
    public abstract string Senden(string text);
}

public class Email : Benachrichtigung
{
    public Email(string adresse) : base(adresse) { }
    public override string Senden(string text) { return $"E-Mail an {Empfaenger}: {text}"; }
}

public class Sms : Benachrichtigung
{
    public Sms(string nummer) : base(nummer) { }
    public override string Senden(string text) { return $"SMS an {Empfaenger}: {text}"; }
}

public class Verteiler
{
    private List<Benachrichtigung> empfaenger = new List<Benachrichtigung>();
    public void Hinzufuegen(Benachrichtigung b) { empfaenger.Add(b); }
    public List<string> Warnen(string text)
    {
        var e = new List<string>();
        foreach (var b in empfaenger) e.Add(b.Senden(text));
        return e;
    }
}
"""],
"Orientiere dich an der Klasse Email. Der Verteiler muss nicht wissen, ob er eine E-Mail oder eine SMS vor sich hat.",
start=r"""
// Hier oben kannst du die Klassen ausprobieren.
// Die Prüfung beachtet diesen Teil nicht.
var mail = new Email("admin@netzwerk-detmold.de");
Console.WriteLine(mail.Senden("Test"));
""" + BENACHRICHTIGUNG + r"""
// Hier fehlen die Klassen Sms und Verteiler.
""")
