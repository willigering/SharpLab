from basis import block, aufgabe, uml, START

block("konstruktoren", "Konstruktoren und Kapselung",
      "Objekte mit Startwerten anlegen, Konstruktoren überladen, Werte prüfen und Daten vor falschem Zugriff schützen.")

aufgabe("pc01", "Server mit Startwerten", "Konstruktor",
r"""
**Situation:** In der Serverliste soll es keinen Server ohne Namen und IP-Adresse geben. Beide Angaben stehen beim Anlegen fest und ändern sich danach nicht mehr.

**Auftrag:** Setze das Diagramm um.

""" + uml("Server", ["+ Name: string «Eigenschaft, von außen nur lesen»", "+ Ip: string «Eigenschaft, von außen nur lesen»", "+ Online: bool"], ["+ Server(name: string, ip: string)"]) + r"""

- Einen Server ohne Angaben soll man nicht anlegen können.
- Ein neuer Server ist nicht online.
""",
r"""
var s = new Server("DC01", "10.0.0.10");
s.Online = true;
Console.WriteLine($"{s.Name} ({s.Ip}) online: {s.Online}");

public class Server
{
    public string Name { get; private set; }
    public string Ip { get; private set; }
    public bool Online { get; set; }

    public Server(string name, string ip)
    {
        Name = name;
        Ip = ip;
    }
}
""",
r"""
var t = K("Server");
Eig(t, "Name", typeof(string), false);
Eig(t, "Ip", typeof(string), false);
Eig(t, "Online", typeof(bool));
Ktor(t, typeof(string), typeof(string));
OhneLeerKtor(t);
var s = Neu(t, "DC01", "10.0.0.10");
Gleich("DC01", Lies(s, "Name"), "Name nach dem Anlegen");
Gleich("10.0.0.10", Lies(s, "Ip"), "Ip nach dem Anlegen");
Gleich(false, Lies(s, "Online"), "Online bei einem neuen Server");
var s2 = Neu(t, "Mail", "10.0.0.25");
Gleich("Mail", Lies(s2, "Name"), "Name des zweiten Servers");
Gleich("DC01", Lies(s, "Name"), "Name des ersten Servers, nachdem ein zweiter angelegt wurde");
""",
[r"""
public class Server
{
    public string Name { get; set; }
    public string Ip { get; set; }
    public bool Online { get; set; }
    public Server(string name, string ip) { Name = name; Ip = ip; }
}
""", r"""
public class Server
{
    public string Name { get; private set; }
    public string Ip { get; private set; }
    public bool Online { get; set; }
    public Server() { }
    public Server(string name, string ip) { Name = name; Ip = ip; }
}
"""],
"Ein Konstruktor heißt wie die Klasse und hat keinen Rückgabetyp. Gibt es einen Konstruktor mit Parametern, entfällt der leere automatisch.")

aufgabe("pc02", "Bestellung mit zwei Konstruktoren", "Konstruktoren überladen",
r"""
**Situation:** Im Bestellsystem wird meist genau ein Stück bestellt. Dann soll man die Menge weglassen können.

**Auftrag:** Setze das Diagramm um.

""" + uml("Bestellung", ["+ Artikel: string «Eigenschaft, von außen nur lesen»", "+ Menge: int «Eigenschaft, von außen nur lesen»"], ["+ Bestellung(artikel: string)", "+ Bestellung(artikel: string, menge: int)", "+ Text(): string"]) + r"""

- Ohne Mengenangabe ist die Menge 1.
- `Text` liefert zum Beispiel `3 x Toner`.
""",
r"""
var a = new Bestellung("Toner", 3);
var b = new Bestellung("Maus");
Console.WriteLine(a.Text());
Console.WriteLine(b.Text());

public class Bestellung
{
    public string Artikel { get; private set; }
    public int Menge { get; private set; }

    public Bestellung(string artikel) : this(artikel, 1)
    {
    }

    public Bestellung(string artikel, int menge)
    {
        Artikel = artikel;
        Menge = menge;
    }

    public string Text()
    {
        return $"{Menge} x {Artikel}";
    }
}
""",
r"""
var t = K("Bestellung");
Eig(t, "Artikel", typeof(string), false);
Eig(t, "Menge", typeof(int), false);
Ktor(t, typeof(string));
Ktor(t, typeof(string), typeof(int));
M(t, "Text", typeof(string));
var a = Neu(t, "Toner", 3);
Gleich("Toner", Lies(a, "Artikel"), "Artikel bei new Bestellung(„Toner“, 3)");
Gleich(3, Lies(a, "Menge"), "Menge bei new Bestellung(„Toner“, 3)");
Gleich("3 x Toner", Ruf(a, "Text"), "Text bei new Bestellung(„Toner“, 3)");
var b = Neu(t, "Maus");
Gleich("Maus", Lies(b, "Artikel"), "Artikel bei new Bestellung(„Maus“)");
Gleich(1, Lies(b, "Menge"), "Menge bei new Bestellung(„Maus“)");
Gleich("1 x Maus", Ruf(b, "Text"), "Text bei new Bestellung(„Maus“)");
""",
[r"""
public class Bestellung
{
    public string Artikel { get; private set; }
    public int Menge { get; private set; }
    public Bestellung(string artikel) { Artikel = artikel; }
    public Bestellung(string artikel, int menge) { Artikel = artikel; Menge = menge; }
    public string Text() { return $"{Menge} x {Artikel}"; }
}
"""],
"Ein Konstruktor darf einen anderen Konstruktor derselben Klasse aufrufen und ihm einen festen Wert mitgeben.")

aufgabe("pc03", "Wochenstunden mit Grenzen", "Prüfung im Setter",
r"""
**Situation:** In der Personalplanung dürfen nur sinnvolle Wochenstunden gespeichert werden.

**Auftrag:** Setze das Diagramm um.

""" + uml("Mitarbeiter", ["- wochenstunden: int", "+ Name: string «Eigenschaft, von außen nur lesen»", "+ Wochenstunden: int «Eigenschaft, liest und schreibt wochenstunden»"], ["+ Mitarbeiter(name: string, wochenstunden: int)"]) + r"""

- Gültig sind Wochenstunden von 0 bis 40.
- Ein ungültiger Wert wird nicht übernommen, der bisherige Wert bleibt.
- Ist schon der Startwert ungültig, beginnt der Mitarbeiter mit 0 Stunden.
""",
r"""
var m = new Mitarbeiter("Kaya", 38);
m.Wochenstunden = 45;
Console.WriteLine(m.Wochenstunden);

public class Mitarbeiter
{
    private int wochenstunden;

    public string Name { get; private set; }

    public int Wochenstunden
    {
        get { return wochenstunden; }
        set
        {
            if (value >= 0 && value <= 40)
                wochenstunden = value;
        }
    }

    public Mitarbeiter(string name, int wochenstunden)
    {
        Name = name;
        Wochenstunden = wochenstunden;
    }
}
""",
r"""
var t = K("Mitarbeiter");
Feld(t, "wochenstunden", typeof(int));
Eig(t, "Name", typeof(string), false);
Eig(t, "Wochenstunden", typeof(int));
Ktor(t, typeof(string), typeof(int));
var m = Neu(t, "Kaya", 38);
Gleich("Kaya", Lies(m, "Name"), "Name nach dem Anlegen");
Gleich(38, Lies(m, "Wochenstunden"), "Wochenstunden nach new Mitarbeiter(„Kaya“, 38)");
Setz(m, "Wochenstunden", 45);
Gleich(38, Lies(m, "Wochenstunden"), "Wochenstunden nach dem Setzen von 45");
Setz(m, "Wochenstunden", -1);
Gleich(38, Lies(m, "Wochenstunden"), "Wochenstunden nach dem Setzen von -1");
Setz(m, "Wochenstunden", 40);
Gleich(40, Lies(m, "Wochenstunden"), "Wochenstunden nach dem Setzen von 40");
Setz(m, "Wochenstunden", 0);
Gleich(0, LiesFeld(m, "wochenstunden"), "Feld wochenstunden nach dem Setzen von 0");
var o = Neu(t, "Ott", 50);
Gleich(0, Lies(o, "Wochenstunden"), "Wochenstunden nach new Mitarbeiter(„Ott“, 50)");
""",
[r"""
public class Mitarbeiter
{
    private int wochenstunden;
    public string Name { get; private set; }
    public int Wochenstunden { get { return wochenstunden; } set { wochenstunden = value; } }
    public Mitarbeiter(string name, int wochenstunden) { Name = name; Wochenstunden = wochenstunden; }
}
""", r"""
public class Mitarbeiter
{
    private int wochenstunden;
    public string Name { get; private set; }
    public int Wochenstunden
    {
        get { return wochenstunden; }
        set { if (value >= 0 && value <= 40) wochenstunden = value; }
    }
    public Mitarbeiter(string name, int wochenstunden) { Name = name; this.wochenstunden = wochenstunden; }
}
"""],
"Im Setter steht der neue Wert unter einem festen Namen bereit. Speichere ihn nur, wenn er im erlaubten Bereich liegt. Auch der Konstruktor sollte diese Prüfung nutzen.")

aufgabe("pc04", "Geschütztes Konto", "Ausnahmen bei falschen Werten",
r"""
**Situation:** Ein Kassenmodul verwaltet das Guthaben von Mitarbeiterkarten in der Kantine. Unsinnige Beträge sollen sofort als Fehler auffallen.

**Auftrag:** Setze das Diagramm um.

""" + uml("Konto", ["+ Inhaber: string «Eigenschaft, von außen nur lesen»", "+ Kontostand: decimal «Eigenschaft, von außen nur lesen»"], ["+ Konto(inhaber: string)", "+ Einzahlen(betrag: decimal): void", "+ Abheben(betrag: decimal): bool"]) + r"""

- Ein neues Konto hat den Kontostand 0.
- Ist der Betrag bei `Einzahlen` oder `Abheben` 0 oder kleiner, löst die Methode eine `ArgumentException` aus.
- `Abheben` liefert `false` und ändert nichts, wenn der Kontostand nicht reicht. Sonst wird abgebucht und die Methode liefert `true`.
""",
r"""
var k = new Konto("Kaya");
k.Einzahlen(20m);
Console.WriteLine(k.Abheben(4.5m));
Console.WriteLine(k.Kontostand);

public class Konto
{
    public string Inhaber { get; private set; }
    public decimal Kontostand { get; private set; }

    public Konto(string inhaber)
    {
        Inhaber = inhaber;
    }

    public void Einzahlen(decimal betrag)
    {
        if (betrag <= 0)
            throw new ArgumentException("Der Betrag muss größer als 0 sein.");
        Kontostand += betrag;
    }

    public bool Abheben(decimal betrag)
    {
        if (betrag <= 0)
            throw new ArgumentException("Der Betrag muss größer als 0 sein.");
        if (betrag > Kontostand)
            return false;
        Kontostand -= betrag;
        return true;
    }
}
""",
r"""
var t = K("Konto");
Eig(t, "Inhaber", typeof(string), false);
Eig(t, "Kontostand", typeof(decimal), false);
Ktor(t, typeof(string));
M(t, "Einzahlen", null, typeof(decimal));
M(t, "Abheben", typeof(bool), typeof(decimal));
var k = Neu(t, "Kaya");
Gleich("Kaya", Lies(k, "Inhaber"), "Inhaber nach dem Anlegen");
Gleich(0m, Lies(k, "Kontostand"), "Kontostand eines neuen Kontos");
Ruf(k, "Einzahlen", 20m);
Gleich(20m, Lies(k, "Kontostand"), "Kontostand nach Einzahlen(20)");
Gleich(true, Ruf(k, "Abheben", 4.5m), "Abheben(4,50) bei 20 € Guthaben");
Gleich(15.5m, Lies(k, "Kontostand"), "Kontostand nach Abheben(4,50)");
Gleich(false, Ruf(k, "Abheben", 100m), "Abheben(100) bei 15,50 € Guthaben");
Gleich(15.5m, Lies(k, "Kontostand"), "Kontostand nach dem abgelehnten Abheben(100)");
Wirft(() => Ruf(k, "Einzahlen", -5m), "Einzahlen(-5) soll einen Fehler auslösen.");
Wirft(() => Ruf(k, "Einzahlen", 0m), "Einzahlen(0) soll einen Fehler auslösen.");
Wirft(() => Ruf(k, "Abheben", -1m), "Abheben(-1) soll einen Fehler auslösen.");
Gleich(15.5m, Lies(k, "Kontostand"), "Kontostand nach den ungültigen Aufrufen");
""",
[r"""
public class Konto
{
    public string Inhaber { get; private set; }
    public decimal Kontostand { get; private set; }
    public Konto(string inhaber) { Inhaber = inhaber; }
    public void Einzahlen(decimal betrag) { if (betrag > 0) Kontostand += betrag; }
    public bool Abheben(decimal betrag)
    {
        if (betrag <= 0 || betrag > Kontostand) return false;
        Kontostand -= betrag;
        return true;
    }
}
"""],
"Mit throw und einem neuen Ausnahmeobjekt meldet eine Methode, dass etwas Ungültiges übergeben wurde. Danach läuft sie nicht weiter.")

aufgabe("pc05", "Softwarelizenzen", "Zustand im Objekt",
r"""
**Situation:** Ein Kunde hat für sein Büroprogramm eine feste Anzahl an Lizenzplätzen gekauft. Das Programm vergibt Plätze und gibt sie wieder frei.

**Auftrag:** Setze das Diagramm um.

""" + uml("Lizenz", ["+ Produkt: string «Eigenschaft, von außen nur lesen»", "+ Plaetze: int «Eigenschaft, von außen nur lesen»", "+ Belegt: int «Eigenschaft, von außen nur lesen»"], ["+ Lizenz(produkt: string, plaetze: int)", "+ Zuweisen(): bool", "+ Freigeben(): void", "+ Frei(): int"]) + r"""

- Eine neue Lizenz hat keinen belegten Platz.
- `Zuweisen` belegt einen Platz und liefert `true`. Sind alle Plätze belegt, ändert sich nichts und die Methode liefert `false`.
- `Freigeben` gibt einen Platz frei. Unter 0 sinkt `Belegt` nie.
- `Frei` liefert die Zahl der freien Plätze.
""",
r"""
var lizenz = new Lizenz("Office", 2);
lizenz.Zuweisen();
Console.WriteLine($"{lizenz.Frei()} Platz frei");

public class Lizenz
{
    public string Produkt { get; private set; }
    public int Plaetze { get; private set; }
    public int Belegt { get; private set; }

    public Lizenz(string produkt, int plaetze)
    {
        Produkt = produkt;
        Plaetze = plaetze;
    }

    public bool Zuweisen()
    {
        if (Belegt >= Plaetze)
            return false;
        Belegt++;
        return true;
    }

    public void Freigeben()
    {
        if (Belegt > 0)
            Belegt--;
    }

    public int Frei()
    {
        return Plaetze - Belegt;
    }
}
""",
r"""
var t = K("Lizenz");
Eig(t, "Produkt", typeof(string), false);
Eig(t, "Plaetze", typeof(int), false);
Eig(t, "Belegt", typeof(int), false);
Ktor(t, typeof(string), typeof(int));
M(t, "Zuweisen", typeof(bool));
M(t, "Freigeben", null);
M(t, "Frei", typeof(int));
var l = Neu(t, "Office", 2);
Gleich("Office", Lies(l, "Produkt"), "Produkt nach dem Anlegen");
Gleich(2, Lies(l, "Plaetze"), "Plaetze nach dem Anlegen");
Gleich(0, Lies(l, "Belegt"), "Belegt bei einer neuen Lizenz");
Gleich(true, Ruf(l, "Zuweisen"), "erstes Zuweisen bei 2 Plätzen");
Gleich(true, Ruf(l, "Zuweisen"), "zweites Zuweisen bei 2 Plätzen");
Gleich(false, Ruf(l, "Zuweisen"), "drittes Zuweisen bei 2 Plätzen");
Gleich(2, Lies(l, "Belegt"), "Belegt nach drei Versuchen");
Gleich(0, Ruf(l, "Frei"), "Frei bei voller Lizenz");
Ruf(l, "Freigeben"); Ruf(l, "Freigeben"); Ruf(l, "Freigeben");
Gleich(0, Lies(l, "Belegt"), "Belegt nach dreimal Freigeben");
Gleich(2, Ruf(l, "Frei"), "Frei nach dem Freigeben");
""",
[r"""
public class Lizenz
{
    public string Produkt { get; private set; }
    public int Plaetze { get; private set; }
    public int Belegt { get; private set; }
    public Lizenz(string produkt, int plaetze) { Produkt = produkt; Plaetze = plaetze; }
    public bool Zuweisen() { Belegt++; return Belegt <= Plaetze; }
    public void Freigeben() { if (Belegt > 0) Belegt--; }
    public int Frei() { return Plaetze - Belegt; }
}
"""],
"Erst prüfen, dann ändern: Ein abgelehnter Versuch darf am Zustand nichts verändern.")

aufgabe("pc06", "Mitarbeiterausweis", "Konstruktor prüft Werte",
r"""
**Situation:** Die Zutrittskontrolle erzeugt Ausweise. Ein Ausweis mit leerem Namen oder ungültiger Nummer darf gar nicht erst entstehen.

**Auftrag:** Setze das Diagramm um.

""" + uml("Ausweis", ["+ Name: string «Eigenschaft, von außen nur lesen»", "+ Nummer: int «Eigenschaft, von außen nur lesen»", "+ Gesperrt: bool «Eigenschaft, von außen nur lesen»"], ["+ Ausweis(name: string, nummer: int)", "+ Sperren(): void"]) + r"""

- Ist der Name leer, nur aus Leerzeichen oder `null`, löst der Konstruktor eine `ArgumentException` aus.
- Ist die Nummer kleiner als 1, löst der Konstruktor ebenfalls eine `ArgumentException` aus.
- Ein neuer Ausweis ist nicht gesperrt. `Sperren` sperrt ihn.
""",
r"""
var a = new Ausweis("Jana Ott", 1042);
a.Sperren();
Console.WriteLine($"{a.Name}: gesperrt = {a.Gesperrt}");

public class Ausweis
{
    public string Name { get; private set; }
    public int Nummer { get; private set; }
    public bool Gesperrt { get; private set; }

    public Ausweis(string name, int nummer)
    {
        if (string.IsNullOrWhiteSpace(name))
            throw new ArgumentException("Der Name fehlt.");
        if (nummer < 1)
            throw new ArgumentException("Die Nummer muss mindestens 1 sein.");
        Name = name;
        Nummer = nummer;
    }

    public void Sperren()
    {
        Gesperrt = true;
    }
}
""",
r"""
var t = K("Ausweis");
Eig(t, "Name", typeof(string), false);
Eig(t, "Nummer", typeof(int), false);
Eig(t, "Gesperrt", typeof(bool), false);
Ktor(t, typeof(string), typeof(int));
OhneLeerKtor(t);
M(t, "Sperren", null);
var a = Neu(t, "Jana Ott", 1042);
Gleich("Jana Ott", Lies(a, "Name"), "Name nach dem Anlegen");
Gleich(1042, Lies(a, "Nummer"), "Nummer nach dem Anlegen");
Gleich(false, Lies(a, "Gesperrt"), "Gesperrt bei einem neuen Ausweis");
Ruf(a, "Sperren");
Gleich(true, Lies(a, "Gesperrt"), "Gesperrt nach Sperren");
Wirft(() => Neu(t, "", 5), "Ein Ausweis mit leerem Namen soll einen Fehler auslösen.");
Wirft(() => Neu(t, "   ", 5), "Ein Ausweis mit einem Namen nur aus Leerzeichen soll einen Fehler auslösen.");
Wirft(() => Neu(t, null, 5), "Ein Ausweis ohne Namen (null) soll einen Fehler auslösen.");
Wirft(() => Neu(t, "Ben", 0), "Ein Ausweis mit der Nummer 0 soll einen Fehler auslösen.");
Gleich(1, Lies(Neu(t, "Ben", 1), "Nummer"), "Nummer bei new Ausweis(„Ben“, 1)");
""",
[r"""
public class Ausweis
{
    public string Name { get; private set; }
    public int Nummer { get; private set; }
    public bool Gesperrt { get; private set; }
    public Ausweis(string name, int nummer)
    {
        if (name == "") throw new ArgumentException("Der Name fehlt.");
        if (nummer < 1) throw new ArgumentException("Die Nummer muss mindestens 1 sein.");
        Name = name;
        Nummer = nummer;
    }
    public void Sperren() { Gesperrt = true; }
}
"""],
"Für Texte gibt es eine fertige Prüfung, die null, leer und nur Leerzeichen auf einmal erkennt.")

aufgabe("pc07", "Termin mit Uhrzeit", "Überladung und berechnete Eigenschaft",
r"""
**Situation:** Der Kalender der Werkstatt legt Termine meist zur vollen Stunde an. Die Uhrzeit wird immer zweistellig angezeigt.

**Auftrag:** Setze das Diagramm um.

""" + uml("Termin", ["+ Titel: string «Eigenschaft, von außen nur lesen»", "+ Stunde: int «Eigenschaft, von außen nur lesen»", "+ Minute: int «Eigenschaft, von außen nur lesen»", "+ Uhrzeit: string «Eigenschaft, nur lesen, berechnet»"], ["+ Termin(titel: string, stunde: int, minute: int)", "+ Termin(titel: string, stunde: int)"]) + r"""

- Ohne Minutenangabe beginnt der Termin zur vollen Stunde.
- `Uhrzeit` liefert zum Beispiel `09:30`.
- Liegt die Stunde nicht zwischen 0 und 23 oder die Minute nicht zwischen 0 und 59, löst der Konstruktor eine `ArgumentException` aus.
""",
r"""
var t = new Termin("Reifenwechsel", 9, 30);
Console.WriteLine($"{t.Titel} um {t.Uhrzeit}");

public class Termin
{
    public string Titel { get; private set; }
    public int Stunde { get; private set; }
    public int Minute { get; private set; }

    public string Uhrzeit
    {
        get { return $"{Stunde:00}:{Minute:00}"; }
    }

    public Termin(string titel, int stunde, int minute)
    {
        if (stunde < 0 || stunde > 23 || minute < 0 || minute > 59)
            throw new ArgumentException("Ungültige Uhrzeit.");
        Titel = titel;
        Stunde = stunde;
        Minute = minute;
    }

    public Termin(string titel, int stunde) : this(titel, stunde, 0)
    {
    }
}
""",
r"""
var t = K("Termin");
Eig(t, "Titel", typeof(string), false);
Eig(t, "Stunde", typeof(int), false);
Eig(t, "Minute", typeof(int), false);
Eig(t, "Uhrzeit", typeof(string), false);
Ktor(t, typeof(string), typeof(int), typeof(int));
Ktor(t, typeof(string), typeof(int));
var a = Neu(t, "Reifenwechsel", 9, 30);
Gleich("Reifenwechsel", Lies(a, "Titel"), "Titel nach dem Anlegen");
Gleich("09:30", Lies(a, "Uhrzeit"), "Uhrzeit bei 9 Uhr 30");
var b = Neu(t, "Inspektion", 14);
Gleich(0, Lies(b, "Minute"), "Minute bei new Termin(„Inspektion“, 14)");
Gleich("14:00", Lies(b, "Uhrzeit"), "Uhrzeit bei new Termin(„Inspektion“, 14)");
Wirft(() => Neu(t, "Nacht", 24), "Ein Termin um 24 Uhr soll einen Fehler auslösen.");
Wirft(() => Neu(t, "Falsch", 10, 60), "Ein Termin mit Minute 60 soll einen Fehler auslösen.");
Wirft(() => Neu(t, "Falsch", -1, 0), "Ein Termin mit Stunde -1 soll einen Fehler auslösen.");
Gleich("23:59", Lies(Neu(t, "Spät", 23, 59), "Uhrzeit"), "Uhrzeit bei 23 Uhr 59");
""",
[r"""
public class Termin
{
    public string Titel { get; private set; }
    public int Stunde { get; private set; }
    public int Minute { get; private set; }
    public string Uhrzeit { get { return $"{Stunde:00}:{Minute:00}"; } }
    public Termin(string titel, int stunde, int minute) { Titel = titel; Stunde = stunde; Minute = minute; }
    public Termin(string titel, int stunde) : this(titel, stunde, 0) { }
}
"""],
"Eine Eigenschaft, die nur liest, kann ihren Wert jedes Mal neu aus anderen Daten zusammensetzen. Die Prüfung der Grenzen gehört an eine einzige Stelle.")

aufgabe("pc08", "Fehler im Router", "Fehler finden",
r"""
**Situation:** Für die Netzwerkdokumentation gibt es eine Klasse `Router`. Sie lässt sich übersetzen, weicht aber an fünf Stellen von der Vorgabe ab. Unter anderem kommt der Name nie im Objekt an.

**Auftrag:** Finde und korrigiere die fünf Abweichungen.

""" + uml("Router", ["- name: string", "+ Name: string «Eigenschaft, von außen nur lesen, liefert name»", "+ Ports: int «Eigenschaft, von außen nur lesen»"], ["+ Router(name: string, ports: int)"]) + r"""

Einen Router ohne Angaben soll man nicht anlegen können.
""",
r"""
var r = new Router("Core-01", 24);
Console.WriteLine($"{r.Name} mit {r.Ports} Ports");

public class Router
{
    private string name;
    public int Ports { get; private set; }
    public string Name { get { return name; } }

    public Router(string name, int ports)
    {
        this.name = name;
        Ports = ports;
    }
}
""",
r"""
var t = K("Router");
Feld(t, "name", typeof(string));
Eig(t, "Name", typeof(string), false);
Eig(t, "Ports", typeof(int), false);
Ktor(t, typeof(string), typeof(int));
OhneLeerKtor(t);
var r = Neu(t, "Core-01", 24);
Gleich("Core-01", Lies(r, "Name"), "Name nach new Router(„Core-01“, 24)");
Gleich(24, Lies(r, "Ports"), "Ports nach new Router(„Core-01“, 24)");
Gleich("Core-01", LiesFeld(r, "name"), "Feld name nach dem Anlegen");
""",
[r"""
public class Router
{
    private string name;
    public int Ports { get; private set; }
    public string Name { get { return name; } }
    public Router(string name, int ports)
    {
        name = name;
        Ports = ports;
    }
}
"""],
"Achte im Konstruktor darauf, welches name gemeint ist: Parameter und Feld heißen gleich. Die Warnungen des Compilers helfen dir dabei.",
start=r"""
// Hier oben kannst du die Klasse ausprobieren.
// Die Prüfung beachtet diesen Teil nicht.
var r = new Router("Core-01", 24);
Console.WriteLine($"{r.Name} mit {r.Ports} Ports");

public class Router
{
    public string name;
    public int Ports { get; set; }
    public string Name { get { return name; } set { name = value; } }

    public Router(string name, int ports)
    {
        name = name;
        Ports = ports;
    }

    public Router()
    {
    }
}
""")

aufgabe("pc09", "Paket ergänzen", "Code ergänzen",
r"""
**Situation:** Der Versand berechnet das Porto für Pakete. Im Editor fehlen im Konstruktor noch die Zuweisungen und die Prüfung des Gewichts, außerdem die Portoberechnung.

**Auftrag:** Ergänze die Klasse nach der Vorgabe.

""" + uml("Paket", ["+ Empfaenger: string «Eigenschaft, von außen nur lesen»", "+ GewichtKg: double «Eigenschaft, von außen nur lesen»"], ["+ Paket(empfaenger: string, gewichtKg: double)", "+ Porto(): decimal"]) + r"""

- Das Gewicht muss größer als 0 und höchstens 31,5 kg sein. Sonst löst der Konstruktor eine `ArgumentException` aus.

| Gewicht | Porto |
|---|---|
| bis einschließlich 5 kg | 6,99 € |
| bis einschließlich 10 kg | 9,49 € |
| darüber | 16,49 € |
""",
r"""
var p = new Paket("Berg, Detmold", 7.5);
Console.WriteLine($"Porto: {p.Porto()} €");

public class Paket
{
    public string Empfaenger { get; private set; }
    public double GewichtKg { get; private set; }

    public Paket(string empfaenger, double gewichtKg)
    {
        if (gewichtKg <= 0 || gewichtKg > 31.5)
            throw new ArgumentException("Das Gewicht ist ungültig.");
        Empfaenger = empfaenger;
        GewichtKg = gewichtKg;
    }

    public decimal Porto()
    {
        if (GewichtKg <= 5)
            return 6.99m;
        if (GewichtKg <= 10)
            return 9.49m;
        return 16.49m;
    }
}
""",
r"""
var t = K("Paket");
Eig(t, "Empfaenger", typeof(string), false);
Eig(t, "GewichtKg", typeof(double), false);
Ktor(t, typeof(string), typeof(double));
M(t, "Porto", typeof(decimal));
var p = Neu(t, "Berg, Detmold", 7.5);
Gleich("Berg, Detmold", Lies(p, "Empfaenger"), "Empfaenger nach dem Anlegen");
Gleich(7.5, Lies(p, "GewichtKg"), "GewichtKg nach dem Anlegen");
Gleich(9.49m, Ruf(p, "Porto"), "Porto bei 7,5 kg");
Gleich(6.99m, Ruf(Neu(t, "A", 5.0), "Porto"), "Porto bei 5 kg");
Gleich(9.49m, Ruf(Neu(t, "A", 10.0), "Porto"), "Porto bei 10 kg");
Gleich(16.49m, Ruf(Neu(t, "A", 10.1), "Porto"), "Porto bei 10,1 kg");
Gleich(16.49m, Ruf(Neu(t, "A", 31.5), "Porto"), "Porto bei 31,5 kg");
Wirft(() => Neu(t, "A", 0.0), "Ein Paket mit 0 kg soll einen Fehler auslösen.");
Wirft(() => Neu(t, "A", 32.0), "Ein Paket mit 32 kg soll einen Fehler auslösen.");
""",
[r"""
public class Paket
{
    public string Empfaenger { get; private set; }
    public double GewichtKg { get; private set; }
    public Paket(string empfaenger, double gewichtKg)
    {
        Empfaenger = empfaenger;
        GewichtKg = gewichtKg;
    }
    public decimal Porto()
    {
        if (GewichtKg <= 5) return 6.99m;
        if (GewichtKg <= 10) return 9.49m;
        return 16.49m;
    }
}
""", r"""
public class Paket
{
    public string Empfaenger { get; private set; }
    public double GewichtKg { get; private set; }
    public Paket(string empfaenger, double gewichtKg)
    {
        if (gewichtKg <= 0 || gewichtKg > 31.5) throw new ArgumentException("Das Gewicht ist ungültig.");
        Empfaenger = empfaenger;
        GewichtKg = gewichtKg;
    }
    public decimal Porto()
    {
        if (GewichtKg < 5) return 6.99m;
        if (GewichtKg < 10) return 9.49m;
        return 16.49m;
    }
}
"""],
"Prüfe das Gewicht, bevor du etwas speicherst. Beim Porto gehst du die Stufen von leicht nach schwer durch.",
start=r"""
// Hier oben kannst du die Klasse ausprobieren.
// Die Prüfung beachtet diesen Teil nicht.
var p = new Paket("Berg, Detmold", 7.5);
Console.WriteLine(p.Porto());

public class Paket
{
    public string Empfaenger { get; private set; }
    public double GewichtKg { get; private set; }

    public Paket(string empfaenger, double gewichtKg)
    {
        // Hier fehlen die Prüfung des Gewichts und zwei Zuweisungen.
    }

    public decimal Porto()
    {
        // Hier fehlt die Berechnung.
        return 0;
    }
}
""")

aufgabe("pc10", "Firmenwagen", "UML in Code",
r"""
**Situation:** Die Firmenwagen der NetzWerk Detmold GmbH müssen alle 15.000 km zur Inspektion. Der Kilometerstand darf nur durch Fahrten steigen.

**Auftrag:** Setze das Diagramm um.

""" + uml("Fahrzeug", ["- kilometerstand: int", "+ Kennzeichen: string «Eigenschaft, von außen nur lesen»", "+ Kilometerstand: int «Eigenschaft, nur lesen, liefert kilometerstand»"], ["+ Fahrzeug(kennzeichen: string, kilometerstand: int)", "+ Fahren(km: int): void", "+ KmBisInspektion(): int"]) + r"""

- `Fahren` erhöht den Kilometerstand. Werte kleiner als 1 werden nicht beachtet.
- `KmBisInspektion` liefert die Kilometer bis zur nächsten Inspektion. Inspektionen sind bei 15.000, 30.000, 45.000 km und so weiter.

| Kilometerstand | `KmBisInspektion()` |
|---|---|
| 12.000 | 3.000 |
| 15.000 | 15.000 |
| 31.000 | 14.000 |
""",
r"""
var auto = new Fahrzeug("LIP-ND 42", 12000);
auto.Fahren(2500);
Console.WriteLine($"{auto.Kennzeichen}: noch {auto.KmBisInspektion()} km bis zur Inspektion");

public class Fahrzeug
{
    private int kilometerstand;

    public string Kennzeichen { get; private set; }

    public int Kilometerstand
    {
        get { return kilometerstand; }
    }

    public Fahrzeug(string kennzeichen, int kilometerstand)
    {
        Kennzeichen = kennzeichen;
        this.kilometerstand = kilometerstand;
    }

    public void Fahren(int km)
    {
        if (km > 0)
            kilometerstand += km;
    }

    public int KmBisInspektion()
    {
        return 15000 - kilometerstand % 15000;
    }
}
""",
r"""
var t = K("Fahrzeug");
Feld(t, "kilometerstand", typeof(int));
Eig(t, "Kennzeichen", typeof(string), false);
Eig(t, "Kilometerstand", typeof(int), false);
Ktor(t, typeof(string), typeof(int));
M(t, "Fahren", null, typeof(int));
M(t, "KmBisInspektion", typeof(int));
var f = Neu(t, "LIP-ND 42", 12000);
Gleich("LIP-ND 42", Lies(f, "Kennzeichen"), "Kennzeichen nach dem Anlegen");
Gleich(12000, Lies(f, "Kilometerstand"), "Kilometerstand nach dem Anlegen");
Gleich(3000, Ruf(f, "KmBisInspektion"), "KmBisInspektion bei 12.000 km");
Ruf(f, "Fahren", 3000);
Gleich(15000, LiesFeld(f, "kilometerstand"), "Feld kilometerstand nach Fahren(3000)");
Gleich(15000, Ruf(f, "KmBisInspektion"), "KmBisInspektion bei 15.000 km");
Ruf(f, "Fahren", -500);
Ruf(f, "Fahren", 0);
Gleich(15000, Lies(f, "Kilometerstand"), "Kilometerstand nach Fahren(-500) und Fahren(0)");
Ruf(f, "Fahren", 16000);
Gleich(14000, Ruf(f, "KmBisInspektion"), "KmBisInspektion bei 31.000 km");
Gleich(1, Ruf(Neu(t, "X", 29999), "KmBisInspektion"), "KmBisInspektion bei 29.999 km");
""",
[r"""
public class Fahrzeug
{
    private int kilometerstand;
    public string Kennzeichen { get; private set; }
    public int Kilometerstand { get { return kilometerstand; } }
    public Fahrzeug(string kennzeichen, int kilometerstand) { Kennzeichen = kennzeichen; this.kilometerstand = kilometerstand; }
    public void Fahren(int km) { kilometerstand += km; }
    public int KmBisInspektion() { return 15000 - kilometerstand % 15000; }
}
""", r"""
public class Fahrzeug
{
    private int kilometerstand;
    public string Kennzeichen { get; private set; }
    public int Kilometerstand { get { return kilometerstand; } }
    public Fahrzeug(string kennzeichen, int kilometerstand) { Kennzeichen = kennzeichen; this.kilometerstand = kilometerstand; }
    public void Fahren(int km) { if (km > 0) kilometerstand += km; }
    public int KmBisInspektion() { return 15000 - kilometerstand; }
}
"""],
"Überleg, wie viele Kilometer seit der letzten Inspektion vergangen sind. Dafür ist der Rest einer ganzzahligen Division nützlich.")

aufgabe("pc11", "Rechteck mit berechneten Werten", "Berechnete Eigenschaften",
r"""
**Situation:** Für die Planung von Serverschränken berechnest du Flächen. Fläche und Umfang sollen immer zu den aktuellen Maßen passen, auch nach dem Skalieren.

**Auftrag:** Setze das Diagramm um.

""" + uml("Rechteck", ["+ Breite: double «Eigenschaft, von außen nur lesen»", "+ Hoehe: double «Eigenschaft, von außen nur lesen»", "+ Flaeche: double «Eigenschaft, nur lesen, berechnet»", "+ Umfang: double «Eigenschaft, nur lesen, berechnet»", "+ IstQuadrat: bool «Eigenschaft, nur lesen, berechnet»"], ["+ Rechteck(breite: double, hoehe: double)", "+ Skalieren(faktor: double): void"]) + r"""

- Breite und Höhe müssen größer als 0 sein, sonst löst der Konstruktor eine `ArgumentException` aus.
- `Skalieren` multipliziert Breite und Höhe mit dem Faktor. Ein Faktor von 0 oder kleiner wird nicht beachtet.
""",
r"""
var r = new Rechteck(2, 3);
r.Skalieren(2);
Console.WriteLine($"Fläche {r.Flaeche}, Umfang {r.Umfang}");

public class Rechteck
{
    public double Breite { get; private set; }
    public double Hoehe { get; private set; }

    public double Flaeche { get { return Breite * Hoehe; } }
    public double Umfang { get { return 2 * (Breite + Hoehe); } }
    public bool IstQuadrat { get { return Breite == Hoehe; } }

    public Rechteck(double breite, double hoehe)
    {
        if (breite <= 0 || hoehe <= 0)
            throw new ArgumentException("Breite und Höhe müssen größer als 0 sein.");
        Breite = breite;
        Hoehe = hoehe;
    }

    public void Skalieren(double faktor)
    {
        if (faktor <= 0)
            return;
        Breite *= faktor;
        Hoehe *= faktor;
    }
}
""",
r"""
var t = K("Rechteck");
Eig(t, "Breite", typeof(double), false);
Eig(t, "Hoehe", typeof(double), false);
Eig(t, "Flaeche", typeof(double), false);
Eig(t, "Umfang", typeof(double), false);
Eig(t, "IstQuadrat", typeof(bool), false);
Ktor(t, typeof(double), typeof(double));
M(t, "Skalieren", null, typeof(double));
var r = Neu(t, 2.0, 3.0);
Gleich(6.0, Lies(r, "Flaeche"), "Flaeche bei 2 x 3");
Gleich(10.0, Lies(r, "Umfang"), "Umfang bei 2 x 3");
Gleich(false, Lies(r, "IstQuadrat"), "IstQuadrat bei 2 x 3");
Ruf(r, "Skalieren", 2.0);
Gleich(4.0, Lies(r, "Breite"), "Breite nach Skalieren(2)");
Gleich(24.0, Lies(r, "Flaeche"), "Flaeche nach Skalieren(2)");
Gleich(20.0, Lies(r, "Umfang"), "Umfang nach Skalieren(2)");
Ruf(r, "Skalieren", -1.0);
Gleich(24.0, Lies(r, "Flaeche"), "Flaeche nach Skalieren(-1)");
Gleich(true, Lies(Neu(t, 1.5, 1.5), "IstQuadrat"), "IstQuadrat bei 1,5 x 1,5");
Wirft(() => Neu(t, 0.0, 3.0), "Ein Rechteck mit Breite 0 soll einen Fehler auslösen.");
Wirft(() => Neu(t, 2.0, -1.0), "Ein Rechteck mit Höhe -1 soll einen Fehler auslösen.");
""",
[r"""
public class Rechteck
{
    public double Breite { get; private set; }
    public double Hoehe { get; private set; }
    public double Flaeche { get; private set; }
    public double Umfang { get; private set; }
    public bool IstQuadrat { get; private set; }
    public Rechteck(double breite, double hoehe)
    {
        if (breite <= 0 || hoehe <= 0) throw new ArgumentException("ungültig");
        Breite = breite; Hoehe = hoehe;
        Flaeche = breite * hoehe; Umfang = 2 * (breite + hoehe); IstQuadrat = breite == hoehe;
    }
    public void Skalieren(double faktor)
    {
        if (faktor <= 0) return;
        Breite *= faktor; Hoehe *= faktor;
    }
}
"""],
"Speichere Fläche und Umfang nicht beim Anlegen, sondern rechne sie bei jedem Lesen aus den aktuellen Maßen neu aus.")
