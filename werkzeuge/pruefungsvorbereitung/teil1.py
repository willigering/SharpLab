from basis import block, aufgabe, uml, START

block("objekte", "Klassen und Objekte",
      "Bauplan und Objekt: Eigenschaften, private Felder und erste Methoden nach Vorgabe bauen.")

aufgabe("pa01", "Der erste Bauplan", "Eigenschaften",
r"""
**Situation:** Die NetzWerk Detmold GmbH betreut die Drucker einer Arztpraxis. Für die Inventarliste brauchst du einen Bauplan für Drucker.

**Auftrag:** Setze das UML-Klassendiagramm in C# um.

""" + uml("Drucker", ["+ Name: string", "+ Standort: string", "+ SeitenGesamt: int"]) + r"""

Alle drei Attribute sind öffentliche Eigenschaften, die man von außen lesen und ändern kann.
""",
r"""
var d = new Drucker();
d.Name = "Empfang-Laser";
d.Standort = "Raum 0.12";
d.SeitenGesamt = 15230;
Console.WriteLine($"{d.Name} steht in {d.Standort} und hat {d.SeitenGesamt} Seiten gedruckt.");

public class Drucker
{
    public string Name { get; set; }
    public string Standort { get; set; }
    public int SeitenGesamt { get; set; }
}
""",
r"""
var t = K("Drucker");
NichtAbstrakt(t);
Eig(t, "Name", typeof(string));
Eig(t, "Standort", typeof(string));
Eig(t, "SeitenGesamt", typeof(int));
var d = Neu(t);
Setz(d, "Name", "Empfang-Laser");
Setz(d, "Standort", "Raum 0.12");
Setz(d, "SeitenGesamt", 15230);
Gleich("Empfang-Laser", Lies(d, "Name"), "Name nach dem Setzen");
Gleich("Raum 0.12", Lies(d, "Standort"), "Standort nach dem Setzen");
Gleich(15230, Lies(d, "SeitenGesamt"), "SeitenGesamt nach dem Setzen");
""",
[r"""
public class Drucker
{
    public string Name;
    public string Standort;
    public int SeitenGesamt;
}
"""],
"Eine Eigenschaft besteht aus Sichtbarkeit, Datentyp, Name und den Zugriffen zum Lesen und Schreiben. Übernimm die Namen genau aus dem Diagramm.")

aufgabe("pa02", "Feld hinter der Eigenschaft", "Felder und Eigenschaften",
r"""
**Situation:** Für die Benutzerverwaltung eines Kunden speicherst du Anmeldenamen. Der Wert liegt geschützt in einem privaten Feld, von außen kommt man nur über die Eigenschaft heran.

**Auftrag:** Setze das Diagramm um. Die Eigenschaft `Anmeldename` liest und schreibt das private Feld `anmeldename`. `Gesperrt` ist eine gewöhnliche Eigenschaft.

""" + uml("Benutzerkonto", ["- anmeldename: string", "+ Anmeldename: string «Eigenschaft»", "+ Gesperrt: bool «Eigenschaft»"]) + r"""
""",
r"""
var konto = new Benutzerkonto();
konto.Anmeldename = "s.becker";
Console.WriteLine(konto.Anmeldename);

public class Benutzerkonto
{
    private string anmeldename;

    public string Anmeldename
    {
        get { return anmeldename; }
        set { anmeldename = value; }
    }

    public bool Gesperrt { get; set; }
}
""",
r"""
var t = K("Benutzerkonto");
Feld(t, "anmeldename", typeof(string));
Eig(t, "Anmeldename", typeof(string));
Eig(t, "Gesperrt", typeof(bool));
var o = Neu(t);
Setz(o, "Anmeldename", "s.becker");
Gleich("s.becker", LiesFeld(o, "anmeldename"), "Inhalt des Feldes anmeldename nach dem Setzen der Eigenschaft");
Gleich("s.becker", Lies(o, "Anmeldename"), "Anmeldename nach dem Setzen");
Gleich(false, Lies(o, "Gesperrt"), "Gesperrt bei einem neuen Konto");
Setz(o, "Gesperrt", true);
Gleich(true, Lies(o, "Gesperrt"), "Gesperrt nach dem Setzen");
""",
[r"""
public class Benutzerkonto
{
    public string anmeldename;
    public string Anmeldename { get; set; }
    public bool Gesperrt { get; set; }
}
"""],
"Das Minus im Diagramm steht für privat. Die Eigenschaft reicht den Wert beim Lesen aus dem Feld heraus und legt ihn beim Schreiben dort ab.")

aufgabe("pa03", "Raum mit Beschreibung", "Erste Methode",
r"""
**Situation:** Für die Raumplanung des Schulungszentrums in Detmold soll jeder Raum eine kurze Beschreibung liefern.

**Auftrag:** Setze das Diagramm um. Die Methode `Beschreibung` liefert den Text so wie in der Tabelle.

""" + uml("Raum", ["+ Nummer: string", "+ Plaetze: int", "+ Beamer: bool"], ["+ Beschreibung(): string"]) + r"""

| Nummer | Plätze | Beamer | Rückgabe von `Beschreibung()` |
|---|---|---|---|
| B12 | 24 | ja | Raum B12: 24 Plätze, mit Beamer |
| A3 | 8 | nein | Raum A3: 8 Plätze, ohne Beamer |
""",
r"""
var r = new Raum();
r.Nummer = "B12";
r.Plaetze = 24;
r.Beamer = true;
Console.WriteLine(r.Beschreibung());

public class Raum
{
    public string Nummer { get; set; }
    public int Plaetze { get; set; }
    public bool Beamer { get; set; }

    public string Beschreibung()
    {
        string technik = Beamer ? "mit Beamer" : "ohne Beamer";
        return $"Raum {Nummer}: {Plaetze} Plätze, {technik}";
    }
}
""",
r"""
var t = K("Raum");
Eig(t, "Nummer", typeof(string));
Eig(t, "Plaetze", typeof(int));
Eig(t, "Beamer", typeof(bool));
M(t, "Beschreibung", typeof(string));
var a = Neu(t);
Setz(a, "Nummer", "B12"); Setz(a, "Plaetze", 24); Setz(a, "Beamer", true);
Gleich("Raum B12: 24 Plätze, mit Beamer", Ruf(a, "Beschreibung"), "Beschreibung von Raum B12");
var b = Neu(t);
Setz(b, "Nummer", "A3"); Setz(b, "Plaetze", 8); Setz(b, "Beamer", false);
Gleich("Raum A3: 8 Plätze, ohne Beamer", Ruf(b, "Beschreibung"), "Beschreibung von Raum A3");
""",
[r"""
public class Raum
{
    public string Nummer { get; set; }
    public int Plaetze { get; set; }
    public bool Beamer { get; set; }

    public void Beschreibung()
    {
        Console.WriteLine($"Raum {Nummer}: {Plaetze} Plätze, mit Beamer");
    }
}
"""],
"Schau dir im Diagramm an, was hinter dem Doppelpunkt der Methode steht: Die Methode soll den Text liefern, nicht selbst ausgeben.")

aufgabe("pa04", "Schaltbare Steckdosenleiste", "Methoden ändern den Zustand",
r"""
**Situation:** Im Serverraum hängen fernschaltbare Steckdosenleisten. Ihr Zustand soll sich nur über Methoden ändern lassen.

**Auftrag:** Setze das Diagramm um.

""" + uml("Steckdosenleiste", ["+ An: bool «Eigenschaft, von außen nur lesen»"], ["+ Einschalten(): void", "+ Ausschalten(): void", "+ Umschalten(): void"]) + r"""

- Eine neue Leiste ist aus.
- `Umschalten` schaltet eine ausgeschaltete Leiste ein und eine eingeschaltete aus.
""",
r"""
var leiste = new Steckdosenleiste();
leiste.Umschalten();
Console.WriteLine(leiste.An);

public class Steckdosenleiste
{
    public bool An { get; private set; }

    public void Einschalten() { An = true; }
    public void Ausschalten() { An = false; }
    public void Umschalten() { An = !An; }
}
""",
r"""
var t = K("Steckdosenleiste");
Eig(t, "An", typeof(bool), false);
M(t, "Einschalten", null);
M(t, "Ausschalten", null);
M(t, "Umschalten", null);
var o = Neu(t);
Gleich(false, Lies(o, "An"), "Zustand einer neuen Leiste");
Ruf(o, "Einschalten");
Gleich(true, Lies(o, "An"), "Zustand nach Einschalten");
Ruf(o, "Umschalten");
Gleich(false, Lies(o, "An"), "Zustand nach Umschalten einer eingeschalteten Leiste");
Ruf(o, "Umschalten");
Gleich(true, Lies(o, "An"), "Zustand nach Umschalten einer ausgeschalteten Leiste");
Ruf(o, "Ausschalten");
Ruf(o, "Ausschalten");
Gleich(false, Lies(o, "An"), "Zustand nach zweimal Ausschalten");
""",
[r"""
public class Steckdosenleiste
{
    public bool An { get; set; }

    public void Einschalten() { An = true; }
    public void Ausschalten() { An = false; }
    public void Umschalten() { An = !An; }
}
""", r"""
public class Steckdosenleiste
{
    public bool An { get; private set; }

    public void Einschalten() { An = true; }
    public void Ausschalten() { An = false; }
    public void Umschalten() { An = true; }
}
"""],
"Eine Eigenschaft kann zum Lesen öffentlich sein und zum Schreiben trotzdem nur innerhalb der Klasse erreichbar.")

aufgabe("pa05", "Besucherzähler", "Kapselung",
r"""
**Situation:** Am Eingang der Hausmesse zählt ein kleines Programm die Besucher. Der Stand darf nie unter null fallen.

**Auftrag:** Setze das Diagramm um.

""" + uml("Besucherzaehler", ["- stand: int", "+ Stand: int «Eigenschaft, von außen nur lesen»"], ["+ Erhoehen(): void", "+ Verringern(): void", "+ Zuruecksetzen(): void"]) + r"""

- `Stand` liefert den Wert des Feldes `stand`.
- `Erhoehen` zählt einen Besucher dazu, `Verringern` einen ab.
- Steht der Zähler auf 0, bleibt er beim Verringern auf 0.
- `Zuruecksetzen` setzt den Zähler auf 0.
""",
r"""
var z = new Besucherzaehler();
z.Erhoehen();
z.Erhoehen();
Console.WriteLine(z.Stand);

public class Besucherzaehler
{
    private int stand;

    public int Stand
    {
        get { return stand; }
    }

    public void Erhoehen()
    {
        stand++;
    }

    public void Verringern()
    {
        if (stand > 0)
            stand--;
    }

    public void Zuruecksetzen()
    {
        stand = 0;
    }
}
""",
r"""
var t = K("Besucherzaehler");
Feld(t, "stand", typeof(int));
Eig(t, "Stand", typeof(int), false);
M(t, "Erhoehen", null);
M(t, "Verringern", null);
M(t, "Zuruecksetzen", null);
var z = Neu(t);
Gleich(0, Lies(z, "Stand"), "Stand eines neuen Zählers");
Ruf(z, "Erhoehen"); Ruf(z, "Erhoehen"); Ruf(z, "Erhoehen");
Gleich(3, Lies(z, "Stand"), "Stand nach dreimal Erhoehen");
Gleich(3, LiesFeld(z, "stand"), "Feld stand nach dreimal Erhoehen");
Ruf(z, "Verringern");
Gleich(2, Lies(z, "Stand"), "Stand nach Verringern");
Ruf(z, "Zuruecksetzen");
Gleich(0, Lies(z, "Stand"), "Stand nach Zuruecksetzen");
Ruf(z, "Verringern");
Gleich(0, Lies(z, "Stand"), "Stand nach Verringern bei 0");
""",
[r"""
public class Besucherzaehler
{
    private int stand;
    public int Stand { get { return stand; } }
    public void Erhoehen() { stand++; }
    public void Verringern() { stand--; }
    public void Zuruecksetzen() { stand = 0; }
}
"""],
"Bevor du abziehst, frag nach, ob überhaupt noch jemand gezählt ist.")

aufgabe("pa06", "Monitor ergänzen", "Code ergänzen",
r"""
**Situation:** Für den Webshop eines Kunden gibt es schon den Anfang einer Klasse `Monitor`. Es fehlen noch zwei Eigenschaften und der Rückgabewert von `Info`.

**Auftrag:** Ergänze die Klasse im Editor nach dem Diagramm.

""" + uml("Monitor", ["+ Hersteller: string", "+ Zoll: double", "+ Preis: decimal"], ["+ Info(): string"]) + r"""

`Info` liefert Hersteller, Bildschirmdiagonale und Preis. Der Preis steht immer mit zwei Nachkommastellen da.

| Hersteller | Zoll | Preis | Rückgabe von `Info()` |
|---|---|---|---|
| Lumio | 27 | 199,9 | Lumio, 27 Zoll, 199,90 € |
| Vistar | 23,8 | 89 | Vistar, 23,8 Zoll, 89,00 € |
""",
r"""
var m = new Monitor();
m.Hersteller = "Lumio";
m.Zoll = 27;
m.Preis = 199.9m;
Console.WriteLine(m.Info());

public class Monitor
{
    public string Hersteller { get; set; }
    public double Zoll { get; set; }
    public decimal Preis { get; set; }

    public string Info()
    {
        return $"{Hersteller}, {Zoll} Zoll, {Preis:0.00} €";
    }
}
""",
r"""
var t = K("Monitor");
Eig(t, "Hersteller", typeof(string));
Eig(t, "Zoll", typeof(double));
Eig(t, "Preis", typeof(decimal));
M(t, "Info", typeof(string));
var a = Neu(t);
Setz(a, "Hersteller", "Lumio"); Setz(a, "Zoll", 27.0); Setz(a, "Preis", 199.9m);
Gleich("Lumio, 27 Zoll, 199,90 €", Ruf(a, "Info"), "Info für den Lumio-Monitor");
var b = Neu(t);
Setz(b, "Hersteller", "Vistar"); Setz(b, "Zoll", 23.8); Setz(b, "Preis", 89m);
Gleich("Vistar, 23,8 Zoll, 89,00 €", Ruf(b, "Info"), "Info für den Vistar-Monitor");
""",
[r"""
public class Monitor
{
    public string Hersteller { get; set; }
    public double Zoll { get; set; }
    public decimal Preis { get; set; }

    public string Info()
    {
        return $"{Hersteller}, {Zoll} Zoll, {Preis} €";
    }
}
""", r"""
public class Monitor
{
    public string Hersteller { get; set; }
    public double Zoll { get; set; }
    public double Preis { get; set; }

    public string Info()
    {
        return $"{Hersteller}, {Zoll} Zoll, {Preis:0.00} €";
    }
}
"""],
"Für Geldbeträge gibt es in C# einen eigenen Datentyp. Wie viele Nachkommastellen erscheinen, kannst du beim Einsetzen in den Text festlegen.",
start=r"""
// Hier oben kannst du deine Klasse ausprobieren.
// Die Prüfung beachtet diesen Teil nicht.
Console.WriteLine("Bereit zum Testen.");

public class Monitor
{
    public string Hersteller { get; set; }

    // Hier fehlen noch zwei Eigenschaften.

    public string Info()
    {
        // Hier fehlt noch der richtige Rückgabewert.
        return "";
    }
}
""")

aufgabe("pa07", "Fehler im Ticket", "Fehler finden",
r"""
**Situation:** Ein Kollege hat für das Ticketsystem die Klasse `Ticket` nach diesem Diagramm geschrieben. Sein Code lässt sich übersetzen, weicht aber an vier Stellen vom Diagramm ab.

**Auftrag:** Finde und korrigiere die vier Abweichungen im Editor.

""" + uml("Ticket", ["- titel: string", "+ Titel: string «Eigenschaft, liest und schreibt titel»", "+ Prioritaet: int «Eigenschaft»", "+ Offen: bool «Eigenschaft, von außen nur lesen»"], ["+ Schliessen(): void"]) + r"""

- Ein neues Ticket ist offen.
- `Schliessen` sorgt dafür, dass das Ticket nicht mehr offen ist.
""",
r"""
var t = new Ticket();
t.Titel = "Drucker im Empfang offline";
t.Schliessen();
Console.WriteLine(t.Offen);

public class Ticket
{
    private string titel;
    public string Titel { get { return titel; } set { titel = value; } }
    public int Prioritaet { get; set; }
    public bool Offen { get; private set; } = true;
    public void Schliessen() { Offen = false; }
}
""",
r"""
var t = K("Ticket");
Feld(t, "titel", typeof(string));
Eig(t, "Titel", typeof(string));
Eig(t, "Prioritaet", typeof(int));
Eig(t, "Offen", typeof(bool), false);
M(t, "Schliessen", null);
var o = Neu(t);
Gleich(true, Lies(o, "Offen"), "Offen bei einem neuen Ticket");
Setz(o, "Titel", "VPN fällt aus");
Gleich("VPN fällt aus", LiesFeld(o, "titel"), "Feld titel nach dem Setzen der Eigenschaft");
Ruf(o, "Schliessen");
Gleich(false, Lies(o, "Offen"), "Offen nach Schliessen");
""",
[r"""
public class Ticket
{
    private string titel;
    public string Titel { get { return titel; } set { titel = value; } }
    public int Prioritaet { get; set; }
    public bool Offen { get; private set; } = true;
    public void Schliessen() { Offen = true; }
}
"""],
"Vergleiche Zeile für Zeile: Sichtbarkeit (+ oder -), Datentyp, wer schreiben darf und was die Methode tatsächlich tut.",
start=r"""
// Hier oben kannst du die Klasse ausprobieren.
// Die Prüfung beachtet diesen Teil nicht.
Console.WriteLine("Bereit zum Testen.");

public class Ticket
{
    public string titel;
    public string Titel { get { return titel; } set { titel = value; } }
    public string Prioritaet { get; set; }
    public bool Offen { get; set; } = true;
    public void Schliessen() { Offen = true; }
}
""")

aufgabe("pa08", "Fahrradverleih", "UML in Code",
r"""
**Situation:** Ein Fahrradverleih in Detmold möchte seine Räder verwalten. Ein Rad kann nur verliehen werden, wenn es gerade frei ist.

**Auftrag:** Setze das Diagramm um.

""" + uml("Fahrrad", ["+ Rahmennummer: string", "+ Gaenge: int", "+ Verliehen: bool «Eigenschaft, von außen nur lesen»"], ["+ Verleihen(): bool", "+ Zurueckgeben(): void"]) + r"""

- Ein neues Rad ist frei.
- `Verleihen`: Ist das Rad frei, wird es verliehen und die Methode liefert `true`. Ist es schon verliehen, ändert sich nichts und die Methode liefert `false`.
- `Zurueckgeben` macht das Rad wieder frei.
""",
r"""
var rad = new Fahrrad();
rad.Rahmennummer = "DT-0815";
Console.WriteLine(rad.Verleihen());
Console.WriteLine(rad.Verleihen());

public class Fahrrad
{
    public string Rahmennummer { get; set; }
    public int Gaenge { get; set; }
    public bool Verliehen { get; private set; }

    public bool Verleihen()
    {
        if (Verliehen)
            return false;
        Verliehen = true;
        return true;
    }

    public void Zurueckgeben()
    {
        Verliehen = false;
    }
}
""",
r"""
var t = K("Fahrrad");
Eig(t, "Rahmennummer", typeof(string));
Eig(t, "Gaenge", typeof(int));
Eig(t, "Verliehen", typeof(bool), false);
M(t, "Verleihen", typeof(bool));
M(t, "Zurueckgeben", null);
var r = Neu(t);
Gleich(false, Lies(r, "Verliehen"), "Verliehen bei einem neuen Rad");
Gleich(true, Ruf(r, "Verleihen"), "Rückgabe beim Verleihen eines freien Rads");
Gleich(true, Lies(r, "Verliehen"), "Verliehen nach dem Verleihen");
Gleich(false, Ruf(r, "Verleihen"), "Rückgabe beim Verleihen eines schon verliehenen Rads");
Gleich(true, Lies(r, "Verliehen"), "Verliehen nach dem zweiten Versuch");
Ruf(r, "Zurueckgeben");
Gleich(false, Lies(r, "Verliehen"), "Verliehen nach der Rückgabe");
Gleich(true, Ruf(r, "Verleihen"), "Rückgabe beim erneuten Verleihen");
""",
[r"""
public class Fahrrad
{
    public string Rahmennummer { get; set; }
    public int Gaenge { get; set; }
    public bool Verliehen { get; private set; }

    public bool Verleihen()
    {
        Verliehen = true;
        return true;
    }

    public void Zurueckgeben()
    {
        Verliehen = false;
    }
}
"""],
"Die Methode muss zuerst nachsehen, in welchem Zustand das Rad gerade ist, und erst dann entscheiden.")

aufgabe("pa09", "Tank des Notstromaggregats", "Methode mit Parameter",
r"""
**Situation:** Das Notstromaggregat im Serverraum hat einen Tank mit 50 Litern. Beim Tanken passt nie mehr hinein, als frei ist.

**Auftrag:** Setze das Diagramm um.

""" + uml("Tank", ["+ Fuellstand: double «Eigenschaft, von außen nur lesen»"], ["+ Tanken(liter: double): double", "+ Verbrauchen(liter: double): void"]) + r"""

- Ein neuer Tank ist leer, er fasst höchstens 50 Liter.
- `Tanken` füllt höchstens bis 50 Liter auf und liefert, wie viele Liter tatsächlich hineingeflossen sind. Bei einer negativen Literzahl passiert nichts und die Methode liefert 0.
- `Verbrauchen` senkt den Füllstand, aber nie unter 0.

| Aufruf | Rückgabe | Füllstand danach |
|---|---|---|
| `Tanken(30)` | 30 | 30 |
| `Tanken(30)` | 20 | 50 |
| `Verbrauchen(12,5)` | – | 37,5 |
""",
r"""
var tank = new Tank();
Console.WriteLine(tank.Tanken(30));
Console.WriteLine(tank.Tanken(30));
Console.WriteLine(tank.Fuellstand);

public class Tank
{
    private const double Maximum = 50;

    public double Fuellstand { get; private set; }

    public double Tanken(double liter)
    {
        if (liter <= 0)
            return 0;
        double frei = Maximum - Fuellstand;
        double menge = liter < frei ? liter : frei;
        Fuellstand += menge;
        return menge;
    }

    public void Verbrauchen(double liter)
    {
        Fuellstand -= liter;
        if (Fuellstand < 0)
            Fuellstand = 0;
    }
}
""",
r"""
var t = K("Tank");
Eig(t, "Fuellstand", typeof(double), false);
M(t, "Tanken", typeof(double), typeof(double));
M(t, "Verbrauchen", null, typeof(double));
var o = Neu(t);
Gleich(0.0, Lies(o, "Fuellstand"), "Füllstand eines neuen Tanks");
Gleich(30.0, Ruf(o, "Tanken", 30.0), "Rückgabe von Tanken(30) bei leerem Tank");
Gleich(20.0, Ruf(o, "Tanken", 30.0), "Rückgabe von Tanken(30) bei 30 Litern im Tank");
Gleich(50.0, Lies(o, "Fuellstand"), "Füllstand nach zweimal Tanken(30)");
Ruf(o, "Verbrauchen", 12.5);
Gleich(37.5, Lies(o, "Fuellstand"), "Füllstand nach Verbrauchen(12,5)");
Gleich(0.0, Ruf(o, "Tanken", -5.0), "Rückgabe von Tanken(-5)");
Gleich(37.5, Lies(o, "Fuellstand"), "Füllstand nach Tanken(-5)");
Ruf(o, "Verbrauchen", 100.0);
Gleich(0.0, Lies(o, "Fuellstand"), "Füllstand nach Verbrauchen(100)");
""",
[r"""
public class Tank
{
    public double Fuellstand { get; private set; }

    public double Tanken(double liter)
    {
        Fuellstand += liter;
        return liter;
    }

    public void Verbrauchen(double liter)
    {
        Fuellstand -= liter;
    }
}
"""],
"Rechne zuerst aus, wie viel Platz im Tank noch frei ist. Der kleinere der beiden Werte fließt hinein.")

aufgabe("pa10", "Auftrag mit Kunde", "Objekt als Eigenschaft",
r"""
**Situation:** Im Auftragssystem gehört zu jedem Auftrag ein Kunde. Der Auftrag speichert dafür nicht nur den Namen, sondern das ganze Kundenobjekt.

**Auftrag:** Setze beide Diagramme um.

""" + uml("Kunde", ["+ Name: string", "+ Ort: string"], legende=False) + r"""

""" + uml("Auftrag", ["+ Nummer: int", "+ Kunde: Kunde"], ["+ Kopfzeile(): string"]) + r"""

`Kopfzeile` liefert zum Beispiel `Auftrag 17 für Berg aus Detmold`, wenn der Auftrag die Nummer 17 hat und der Kunde Berg aus Detmold ist.
""",
r"""
var k = new Kunde();
k.Name = "Berg";
k.Ort = "Detmold";
var a = new Auftrag();
a.Nummer = 17;
a.Kunde = k;
Console.WriteLine(a.Kopfzeile());

public class Kunde
{
    public string Name { get; set; }
    public string Ort { get; set; }
}

public class Auftrag
{
    public int Nummer { get; set; }
    public Kunde Kunde { get; set; }

    public string Kopfzeile()
    {
        return $"Auftrag {Nummer} für {Kunde.Name} aus {Kunde.Ort}";
    }
}
""",
r"""
var tk = K("Kunde");
Eig(tk, "Name", typeof(string));
Eig(tk, "Ort", typeof(string));
var ta = K("Auftrag");
Eig(ta, "Nummer", typeof(int));
Eig(ta, "Kunde", tk);
M(ta, "Kopfzeile", typeof(string));
var k = Neu(tk);
Setz(k, "Name", "Berg"); Setz(k, "Ort", "Detmold");
var a = Neu(ta);
Setz(a, "Nummer", 17); Setz(a, "Kunde", k);
Gleich("Auftrag 17 für Berg aus Detmold", Ruf(a, "Kopfzeile"), "Kopfzeile von Auftrag 17");
Setz(k, "Ort", "Lemgo");
Gleich("Auftrag 17 für Berg aus Lemgo", Ruf(a, "Kopfzeile"), "Kopfzeile, nachdem der Kunde umgezogen ist");
""",
[r"""
public class Kunde
{
    public string Name { get; set; }
    public string Ort { get; set; }
}

public class Auftrag
{
    public int Nummer { get; set; }
    public string Kunde { get; set; }

    public string Kopfzeile()
    {
        return $"Auftrag {Nummer} für {Kunde}";
    }
}
"""],
"Eine eigene Klasse ist auch ein Datentyp. Über das gespeicherte Objekt kommst du an dessen Eigenschaften.")

aufgabe("pa11", "Uhrzeit anzeigen", "Methoden mit Rückgabe",
r"""
**Situation:** Die Zeiterfassung zeigt Uhrzeiten immer zweistellig an und rechnet intern in Minuten.

**Auftrag:** Setze das Diagramm um.

""" + uml("Uhrzeit", ["+ Stunde: int", "+ Minute: int"], ["+ Anzeigen(): string", "+ MinutenSeitMitternacht(): int"]) + r"""

| Stunde | Minute | `Anzeigen()` | `MinutenSeitMitternacht()` |
|---|---|---|---|
| 8 | 5 | 08:05 | 485 |
| 23 | 59 | 23:59 | 1439 |
| 0 | 0 | 00:00 | 0 |
""",
r"""
var u = new Uhrzeit();
u.Stunde = 8;
u.Minute = 5;
Console.WriteLine(u.Anzeigen());

public class Uhrzeit
{
    public int Stunde { get; set; }
    public int Minute { get; set; }

    public string Anzeigen()
    {
        return $"{Stunde:00}:{Minute:00}";
    }

    public int MinutenSeitMitternacht()
    {
        return Stunde * 60 + Minute;
    }
}
""",
r"""
var t = K("Uhrzeit");
Eig(t, "Stunde", typeof(int));
Eig(t, "Minute", typeof(int));
M(t, "Anzeigen", typeof(string));
M(t, "MinutenSeitMitternacht", typeof(int));
int[,] faelle = { { 8, 5, 485 }, { 23, 59, 1439 }, { 0, 0, 0 } };
string[] texte = { "08:05", "23:59", "00:00" };
for (int i = 0; i < 3; i++)
{
    var u = Neu(t);
    Setz(u, "Stunde", faelle[i, 0]); Setz(u, "Minute", faelle[i, 1]);
    Gleich(texte[i], Ruf(u, "Anzeigen"), "Anzeigen() für " + faelle[i, 0] + " Uhr " + faelle[i, 1]);
    Gleich(faelle[i, 2], Ruf(u, "MinutenSeitMitternacht"), "MinutenSeitMitternacht() für " + faelle[i, 0] + " Uhr " + faelle[i, 1]);
}
""",
[r"""
public class Uhrzeit
{
    public int Stunde { get; set; }
    public int Minute { get; set; }

    public string Anzeigen()
    {
        return $"{Stunde}:{Minute}";
    }

    public int MinutenSeitMitternacht()
    {
        return Stunde * 60 + Minute;
    }
}
"""],
"Zahlen lassen sich beim Einsetzen in einen Text mit einem Format auf eine feste Stellenzahl bringen.")
