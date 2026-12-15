from basis import block, aufgabe, uml, START

block("listen", "static, Listen und Zusammenspiel",
      "Klassenmitglieder, Listen von Objekten und Klassen, die zusammenarbeiten.")

aufgabe("pd01", "Fortlaufende Ticketnummern", "Klassenattribut",
r"""
**Situation:** Jedes neue Ticket im Helpdesk bekommt automatisch die nächste freie Nummer. Außerdem soll man jederzeit abfragen können, wie viele Tickets es insgesamt gibt.

**Auftrag:** Setze das Diagramm um. `Anzahl` ist ein Klassenattribut: Es gehört zur Klasse selbst und gilt für alle Tickets gemeinsam.

""" + uml("Ticket", ["+ Anzahl: int «Eigenschaft, Klassenattribut, von außen nur lesen»", "+ Nummer: int «Eigenschaft, von außen nur lesen»", "+ Titel: string «Eigenschaft, von außen nur lesen»"], ["+ Ticket(titel: string)"]) + r"""

- Das erste Ticket bekommt die Nummer 1, das zweite die Nummer 2 und so weiter.
- `Anzahl` ist am Anfang 0 und steigt mit jedem neuen Ticket.
""",
r"""
var a = new Ticket("Drucker offline");
var b = new Ticket("Passwort vergessen");
Console.WriteLine($"{b.Nummer}: {b.Titel} (insgesamt {Ticket.Anzahl})");

public class Ticket
{
    public static int Anzahl { get; private set; }

    public int Nummer { get; private set; }
    public string Titel { get; private set; }

    public Ticket(string titel)
    {
        Anzahl++;
        Nummer = Anzahl;
        Titel = titel;
    }
}
""",
r"""
var t = K("Ticket");
Eig(t, "Anzahl", typeof(int), false, true);
Eig(t, "Nummer", typeof(int), false);
Eig(t, "Titel", typeof(string), false);
Ktor(t, typeof(string));
Gleich(0, LiesS(t, "Anzahl"), "Anzahl, bevor ein Ticket angelegt wurde");
var a = Neu(t, "Drucker offline");
var b = Neu(t, "Passwort vergessen");
var c = Neu(t, "VPN");
Gleich(1, Lies(a, "Nummer"), "Nummer des ersten Tickets");
Gleich(2, Lies(b, "Nummer"), "Nummer des zweiten Tickets");
Gleich(3, Lies(c, "Nummer"), "Nummer des dritten Tickets");
Gleich("Passwort vergessen", Lies(b, "Titel"), "Titel des zweiten Tickets");
Gleich(3, LiesS(t, "Anzahl"), "Anzahl nach drei Tickets");
""",
[r"""
public class Ticket
{
    public int Anzahl { get; private set; }
    public int Nummer { get; private set; }
    public string Titel { get; private set; }
    public Ticket(string titel) { Anzahl++; Nummer = Anzahl; Titel = titel; }
}
""", r"""
public class Ticket
{
    public static int Anzahl { get; set; }
    public int Nummer { get; private set; }
    public string Titel { get; private set; }
    public Ticket(string titel) { Anzahl++; Nummer = Anzahl; Titel = titel; }
}
"""],
"Ein Wert, der für alle Objekte gemeinsam gilt, gehört zur Klasse und nicht zu einem einzelnen Objekt. Jedes neue Ticket merkt sich dann den aktuellen Stand als eigene Nummer.")

aufgabe("pd02", "Umrechner ohne Objekt", "Statische Klasse",
r"""
**Situation:** Für Speicher- und Leitungsangaben brauchst du immer wieder dieselben Umrechnungen. Dafür soll man kein Objekt anlegen müssen.

**Auftrag:** Setze das Diagramm um. Alle Methoden sind Klassenmethoden. Von `Umrechner` soll man gar keine Objekte erzeugen können.

""" + uml("Umrechner", [], ["+ MbInGb(mb: double): double «Klassenmethode»", "+ GbInMb(gb: double): double «Klassenmethode»", "+ MbitInMbyte(mbit: double): double «Klassenmethode»"]) + r"""

- 1 GB sind 1024 MB.
- 1 Megabyte sind 8 Megabit.
""",
r"""
Console.WriteLine(Umrechner.MbInGb(2048));
Console.WriteLine(Umrechner.MbitInMbyte(16));

public static class Umrechner
{
    public static double MbInGb(double mb)
    {
        return mb / 1024;
    }

    public static double GbInMb(double gb)
    {
        return gb * 1024;
    }

    public static double MbitInMbyte(double mbit)
    {
        return mbit / 8;
    }
}
""",
r"""
var t = K("Umrechner");
Statisch(t);
MS(t, "MbInGb", typeof(double), typeof(double));
MS(t, "GbInMb", typeof(double), typeof(double));
MS(t, "MbitInMbyte", typeof(double), typeof(double));
Gleich(2.0, RufS(t, "MbInGb", 2048.0), "MbInGb(2048)");
Gleich(0.5, RufS(t, "MbInGb", 512.0), "MbInGb(512)");
Gleich(3072.0, RufS(t, "GbInMb", 3.0), "GbInMb(3)");
Gleich(2.0, RufS(t, "MbitInMbyte", 16.0), "MbitInMbyte(16)");
Gleich(12.5, RufS(t, "MbitInMbyte", 100.0), "MbitInMbyte(100)");
""",
[r"""
public class Umrechner
{
    public double MbInGb(double mb) { return mb / 1024; }
    public double GbInMb(double gb) { return gb * 1024; }
    public double MbitInMbyte(double mbit) { return mbit / 8; }
}
""", r"""
public class Umrechner
{
    public static double MbInGb(double mb) { return mb / 1024; }
    public static double GbInMb(double gb) { return gb * 1024; }
    public static double MbitInMbyte(double mbit) { return mbit / 8; }
}
"""],
"Klassenmethoden ruft man über den Klassennamen auf. Soll es überhaupt keine Objekte geben, kennzeichnest du die ganze Klasse entsprechend.")

aufgabe("pd03", "Ein Steuersatz für alle", "Klassenattribut und Klassenmethoden",
r"""
**Situation:** Der Steuersatz gilt für alle Berechnungen im Programm gleichzeitig. Ändert er sich, soll eine einzige Änderung genügen.

**Auftrag:** Setze das Diagramm um.

""" + uml("Steuer", ["+ Satz: double «Eigenschaft, Klassenattribut»"], ["+ Brutto(netto: double): double «Klassenmethode»", "+ Netto(brutto: double): double «Klassenmethode»"]) + r"""

- `Satz` beginnt mit 0,19 und lässt sich von außen ändern.
- `Brutto` schlägt den Steuersatz auf den Nettobetrag auf, `Netto` rechnet zurück.

| Satz | Aufruf | Rückgabe |
|---|---|---|
| 0,19 | `Brutto(100)` | 119 |
| 0,19 | `Netto(238)` | 200 |
| 0,07 | `Brutto(100)` | 107 |
""",
r"""
Console.WriteLine(Steuer.Brutto(100));
Steuer.Satz = 0.07;
Console.WriteLine(Steuer.Brutto(100));

public class Steuer
{
    public static double Satz { get; set; } = 0.19;

    public static double Brutto(double netto)
    {
        return netto * (1 + Satz);
    }

    public static double Netto(double brutto)
    {
        return brutto / (1 + Satz);
    }
}
""",
r"""
var t = K("Steuer");
Eig(t, "Satz", typeof(double), true, true);
MS(t, "Brutto", typeof(double), typeof(double));
MS(t, "Netto", typeof(double), typeof(double));
Gleich(0.19, LiesS(t, "Satz"), "Satz am Anfang");
Gleich(119.0, System.Math.Round((double)RufS(t, "Brutto", 100.0), 9), "Brutto(100) bei 19 %");
Gleich(200.0, System.Math.Round((double)RufS(t, "Netto", 238.0), 9), "Netto(238) bei 19 %");
t.GetProperty("Satz").SetValue(null, 0.07);
Gleich(107.0, System.Math.Round((double)RufS(t, "Brutto", 100.0), 9), "Brutto(100) nach dem Ändern des Satzes auf 7 %");
Gleich(100.0, System.Math.Round((double)RufS(t, "Netto", 107.0), 9), "Netto(107) bei 7 %");
""",
[r"""
public class Steuer
{
    public static double Satz { get; set; } = 0.19;
    public static double Brutto(double netto) { return netto * 1.19; }
    public static double Netto(double brutto) { return brutto / 1.19; }
}
""", r"""
public class Steuer
{
    public double Satz { get; set; } = 0.19;
    public static double Brutto(double netto) { return netto * 1.19; }
    public static double Netto(double brutto) { return brutto / 1.19; }
}
"""],
"Nutze in beiden Methoden den gemeinsamen Steuersatz statt einer festen Zahl. Für die Rückrichtung teilst du.")

INVENTAR_GERAET = r"""
public class Geraet
{
    public string Inventarnummer { get; set; }
    public string Bezeichnung { get; set; }

    public Geraet(string inventarnummer, string bezeichnung)
    {
        Inventarnummer = inventarnummer;
        Bezeichnung = bezeichnung;
    }
}
"""

aufgabe("pd04", "Inventar als Liste", "Liste von Objekten",
r"""
**Situation:** Die Klasse `Geraet` steht schon im Editor. Jetzt soll das Inventar beliebig viele Geräte aufnehmen.

**Auftrag:** Schreib die Klasse `Inventar` nach dem Diagramm.

""" + uml("Inventar", ["- geraete: List<Geraet>", "+ Anzahl: int «Eigenschaft, nur lesen»"], ["+ Hinzufuegen(g: Geraet): void", "+ Bezeichnungen(): List<string>"]) + r"""

- Ein neues Inventar ist leer, aber sofort benutzbar.
- `Anzahl` liefert die Zahl der Geräte.
- `Bezeichnungen` liefert die Bezeichnungen aller Geräte in der Reihenfolge, in der sie hinzugefügt wurden.
""",
r"""
var inv = new Inventar();
inv.Hinzufuegen(new Geraet("INV-001", "Laptop Empfang"));
inv.Hinzufuegen(new Geraet("INV-002", "Drucker Büro"));
Console.WriteLine($"{inv.Anzahl} Geräte: {string.Join(", ", inv.Bezeichnungen())}");
""" + INVENTAR_GERAET + r"""
public class Inventar
{
    private List<Geraet> geraete = new List<Geraet>();

    public int Anzahl
    {
        get { return geraete.Count; }
    }

    public void Hinzufuegen(Geraet g)
    {
        geraete.Add(g);
    }

    public List<string> Bezeichnungen()
    {
        var liste = new List<string>();
        foreach (var g in geraete)
            liste.Add(g.Bezeichnung);
        return liste;
    }
}
""",
r"""
var tg = K("Geraet");
var t = K("Inventar");
Feld(t, "geraete", ListeVon(tg));
Eig(t, "Anzahl", typeof(int), false);
M(t, "Hinzufuegen", null, tg);
M(t, "Bezeichnungen", typeof(System.Collections.Generic.List<string>));
var inv = Neu(t);
Gleich(0, Lies(inv, "Anzahl"), "Anzahl in einem neuen Inventar");
Gleich(0, Anzahl(Ruf(inv, "Bezeichnungen")), "Bezeichnungen eines neuen Inventars");
Ruf(inv, "Hinzufuegen", Neu(tg, "INV-001", "Laptop Empfang"));
Ruf(inv, "Hinzufuegen", Neu(tg, "INV-002", "Drucker Büro"));
Ruf(inv, "Hinzufuegen", Neu(tg, "INV-003", "Switch Keller"));
Gleich(3, Lies(inv, "Anzahl"), "Anzahl nach drei Geräten");
var namen = Ruf(inv, "Bezeichnungen");
Gleich(3, Anzahl(namen), "Zahl der Bezeichnungen nach drei Geräten");
Gleich("Laptop Empfang", Element(namen, 0), "erste Bezeichnung");
Gleich("Switch Keller", Element(namen, 2), "dritte Bezeichnung");
""",
[r"""
public class Geraet
{
    public string Inventarnummer { get; set; }
    public string Bezeichnung { get; set; }
    public Geraet(string inventarnummer, string bezeichnung) { Inventarnummer = inventarnummer; Bezeichnung = bezeichnung; }
}

public class Inventar
{
    private List<Geraet> geraete;
    public int Anzahl { get { return geraete.Count; } }
    public void Hinzufuegen(Geraet g) { geraete.Add(g); }
    public List<string> Bezeichnungen()
    {
        var liste = new List<string>();
        foreach (var g in geraete) liste.Add(g.Bezeichnung);
        return liste;
    }
}
""", r"""
public class Geraet
{
    public string Inventarnummer { get; set; }
    public string Bezeichnung { get; set; }
    public Geraet(string inventarnummer, string bezeichnung) { Inventarnummer = inventarnummer; Bezeichnung = bezeichnung; }
}

public class Inventar
{
    public List<Geraet> geraete = new List<Geraet>();
    public int Anzahl { get { return geraete.Count; } }
    public void Hinzufuegen(Geraet g) { geraete.Add(g); }
    public List<string> Bezeichnungen()
    {
        var liste = new List<string>();
        foreach (var g in geraete) liste.Add(g.Bezeichnung);
        return liste;
    }
}
"""],
"Eine Liste muss erst erzeugt werden, bevor man etwas hineinlegen kann. Für die Bezeichnungen baust du eine neue Liste und füllst sie Gerät für Gerät.",
start=r"""
// Hier oben kannst du deine Klassen ausprobieren.
// Die Prüfung beachtet diesen Teil nicht.
Console.WriteLine("Bereit zum Testen.");
""" + INVENTAR_GERAET + r"""
// Schreib die Klasse Inventar unter diese Zeile.
""")

aufgabe("pd05", "Gerät suchen und entfernen", "Suchen in einer Liste",
r"""
**Situation:** Im Inventar müssen Geräte über ihre Inventarnummer gefunden und ausgemusterte Geräte entfernt werden. Die Klasse `Geraet` steht schon im Editor.

**Auftrag:** Schreib die Klasse `Geraeteliste` nach dem Diagramm.

""" + uml("Geraeteliste", ["- geraete: List<Geraet>"], ["+ Aufnehmen(g: Geraet): void", "+ Suche(inventarnummer: string): Geraet", "+ Ausmustern(inventarnummer: string): bool"]) + r"""

- `Suche` liefert das Gerät mit genau dieser Inventarnummer. Gibt es keins, liefert sie `null`.
- `Ausmustern` entfernt das Gerät und liefert `true`. Gibt es kein Gerät mit dieser Nummer, liefert die Methode `false`.
""",
r"""
var liste = new Geraeteliste();
liste.Aufnehmen(new Geraet("INV-007", "Beamer"));
Console.WriteLine(liste.Suche("INV-007").Bezeichnung);
Console.WriteLine(liste.Ausmustern("INV-007"));
""" + INVENTAR_GERAET + r"""
public class Geraeteliste
{
    private List<Geraet> geraete = new List<Geraet>();

    public void Aufnehmen(Geraet g)
    {
        geraete.Add(g);
    }

    public Geraet Suche(string inventarnummer)
    {
        foreach (var g in geraete)
            if (g.Inventarnummer == inventarnummer)
                return g;
        return null;
    }

    public bool Ausmustern(string inventarnummer)
    {
        var g = Suche(inventarnummer);
        if (g == null)
            return false;
        geraete.Remove(g);
        return true;
    }
}
""",
r"""
var tg = K("Geraet");
var t = K("Geraeteliste");
Feld(t, "geraete", ListeVon(tg));
M(t, "Aufnehmen", null, tg);
M(t, "Suche", tg, typeof(string));
M(t, "Ausmustern", typeof(bool), typeof(string));
var l = Neu(t);
Gleich(null, Ruf(l, "Suche", "INV-001"), "Suche in einer leeren Liste");
var beamer = Neu(tg, "INV-007", "Beamer");
Ruf(l, "Aufnehmen", Neu(tg, "INV-001", "Laptop"));
Ruf(l, "Aufnehmen", beamer);
Ruf(l, "Aufnehmen", Neu(tg, "INV-009", "Router"));
Wahr(object.ReferenceEquals(beamer, Ruf(l, "Suche", "INV-007")), "Suche(„INV-007“) soll genau das aufgenommene Beamer-Objekt liefern.");
Gleich("Router", Lies(Ruf(l, "Suche", "INV-009"), "Bezeichnung"), "Bezeichnung des Geräts INV-009");
Gleich(null, Ruf(l, "Suche", "INV-100"), "Suche nach einer unbekannten Nummer");
Gleich(true, Ruf(l, "Ausmustern", "INV-007"), "Ausmustern(„INV-007“)");
Gleich(null, Ruf(l, "Suche", "INV-007"), "Suche nach INV-007 nach dem Ausmustern");
Gleich(false, Ruf(l, "Ausmustern", "INV-007"), "zweites Ausmustern(„INV-007“)");
Gleich(2, Anzahl(LiesFeld(l, "geraete")), "Zahl der Geräte nach dem Ausmustern");
""",
[r"""
public class Geraet
{
    public string Inventarnummer { get; set; }
    public string Bezeichnung { get; set; }
    public Geraet(string inventarnummer, string bezeichnung) { Inventarnummer = inventarnummer; Bezeichnung = bezeichnung; }
}

public class Geraeteliste
{
    private List<Geraet> geraete = new List<Geraet>();
    public void Aufnehmen(Geraet g) { geraete.Add(g); }
    public Geraet Suche(string inventarnummer)
    {
        foreach (var g in geraete) if (g.Inventarnummer == inventarnummer) return g;
        return null;
    }
    public bool Ausmustern(string inventarnummer)
    {
        geraete.Remove(Suche(inventarnummer));
        return true;
    }
}
"""],
"Geh die Geräte nacheinander durch und vergleiche die Nummern. Beim Ausmustern kannst du die Suche wiederverwenden.",
start=r"""
// Hier oben kannst du deine Klassen ausprobieren.
// Die Prüfung beachtet diesen Teil nicht.
Console.WriteLine("Bereit zum Testen.");
""" + INVENTAR_GERAET + r"""
// Schreib die Klasse Geraeteliste unter diese Zeile.
""")

POSITION = r"""
public class Position
{
    public string Artikel { get; private set; }
    public decimal Preis { get; private set; }
    public int Menge { get; private set; }

    public Position(string artikel, decimal preis, int menge)
    {
        Artikel = artikel;
        Preis = preis;
        Menge = menge;
    }

    public decimal Summe()
    {
        return Preis * Menge;
    }
}
"""

aufgabe("pd06", "Warenkorb", "Summe über eine Liste",
r"""
**Situation:** Der Webshop eines Kunden braucht einen Warenkorb. Die Klasse `Position` für eine Zeile im Warenkorb steht schon im Editor.

**Auftrag:** Schreib die Klasse `Warenkorb` nach dem Diagramm.

""" + uml("Warenkorb", ["- positionen: List<Position>"], ["+ Hinzufuegen(p: Position): void", "+ Gesamt(): decimal", "+ Versandkosten(): decimal"]) + r"""

- `Gesamt` liefert die Summe aller Positionen.
- `Versandkosten`: Ein leerer Warenkorb kostet keinen Versand. Ab einem Gesamtwert von 50 € ist der Versand frei, darunter kostet er 4,90 €.
""",
r"""
var korb = new Warenkorb();
korb.Hinzufuegen(new Position("Kabel", 2.50m, 4));
Console.WriteLine($"{korb.Gesamt()} € plus {korb.Versandkosten()} € Versand");
""" + POSITION + r"""
public class Warenkorb
{
    private List<Position> positionen = new List<Position>();

    public void Hinzufuegen(Position p)
    {
        positionen.Add(p);
    }

    public decimal Gesamt()
    {
        decimal summe = 0;
        foreach (var p in positionen)
            summe += p.Summe();
        return summe;
    }

    public decimal Versandkosten()
    {
        if (positionen.Count == 0 || Gesamt() >= 50)
            return 0;
        return 4.90m;
    }
}
""",
r"""
var tp = K("Position");
var t = K("Warenkorb");
Feld(t, "positionen", ListeVon(tp));
M(t, "Hinzufuegen", null, tp);
M(t, "Gesamt", typeof(decimal));
M(t, "Versandkosten", typeof(decimal));
var w = Neu(t);
Gleich(0m, Ruf(w, "Gesamt"), "Gesamt eines leeren Warenkorbs");
Gleich(0m, Ruf(w, "Versandkosten"), "Versandkosten eines leeren Warenkorbs");
Ruf(w, "Hinzufuegen", Neu(tp, "Kabel", 2.50m, 4));
Gleich(10m, Ruf(w, "Gesamt"), "Gesamt mit 4 Kabeln zu 2,50 €");
Gleich(4.90m, Ruf(w, "Versandkosten"), "Versandkosten bei 10 €");
Ruf(w, "Hinzufuegen", Neu(tp, "Maus", 20m, 2));
Gleich(50m, Ruf(w, "Gesamt"), "Gesamt mit zusätzlich 2 Mäusen zu 20 €");
Gleich(0m, Ruf(w, "Versandkosten"), "Versandkosten bei genau 50 €");
""",
[r"""
public class Position
{
    public string Artikel { get; private set; }
    public decimal Preis { get; private set; }
    public int Menge { get; private set; }
    public Position(string artikel, decimal preis, int menge) { Artikel = artikel; Preis = preis; Menge = menge; }
    public decimal Summe() { return Preis * Menge; }
}

public class Warenkorb
{
    private List<Position> positionen = new List<Position>();
    public void Hinzufuegen(Position p) { positionen.Add(p); }
    public decimal Gesamt()
    {
        decimal summe = 0;
        foreach (var p in positionen) summe += p.Preis;
        return summe;
    }
    public decimal Versandkosten() { return Gesamt() >= 50 ? 0 : 4.90m; }
}
"""],
"Jede Position kann ihre eigene Summe ausrechnen. Beim Versand gibt es drei Fälle, der leere Korb ist einer davon.",
start=r"""
// Hier oben kannst du deine Klassen ausprobieren.
// Die Prüfung beachtet diesen Teil nicht.
Console.WriteLine("Bereit zum Testen.");
""" + POSITION + r"""
// Schreib die Klasse Warenkorb unter diese Zeile.
""")

BUCH = r"""
public class Buch
{
    public string Titel { get; private set; }
    public bool Ausgeliehen { get; set; }

    public Buch(string titel)
    {
        Titel = titel;
    }
}
"""

aufgabe("pd07", "Fachbibliothek der Berufsschule", "Filtern einer Liste",
r"""
**Situation:** Die Berufsschule verleiht Fachbücher an Azubis. Die Klasse `Buch` steht schon im Editor.

**Auftrag:** Schreib die Klasse `Bibliothek` nach dem Diagramm.

""" + uml("Bibliothek", ["- buecher: List<Buch>"], ["+ Aufnehmen(b: Buch): void", "+ Ausleihen(titel: string): bool", "+ Ausgeliehene(): List<Buch>", "+ AnzahlVerfuegbar(): int"]) + r"""

- `Ausleihen` leiht das Buch mit diesem Titel aus und liefert `true`. Gibt es den Titel nicht oder ist das Buch schon verliehen, liefert die Methode `false`.
- `Ausgeliehene` liefert alle verliehenen Bücher in der Reihenfolge, in der sie aufgenommen wurden.
- `AnzahlVerfuegbar` liefert die Zahl der Bücher, die gerade nicht verliehen sind.
""",
r"""
var bib = new Bibliothek();
bib.Aufnehmen(new Buch("Netzwerktechnik"));
bib.Aufnehmen(new Buch("C# für Einsteiger"));
bib.Ausleihen("Netzwerktechnik");
Console.WriteLine($"{bib.AnzahlVerfuegbar()} Buch verfügbar");
""" + BUCH + r"""
public class Bibliothek
{
    private List<Buch> buecher = new List<Buch>();

    public void Aufnehmen(Buch b)
    {
        buecher.Add(b);
    }

    public bool Ausleihen(string titel)
    {
        foreach (var b in buecher)
        {
            if (b.Titel == titel && !b.Ausgeliehen)
            {
                b.Ausgeliehen = true;
                return true;
            }
        }
        return false;
    }

    public List<Buch> Ausgeliehene()
    {
        var liste = new List<Buch>();
        foreach (var b in buecher)
            if (b.Ausgeliehen)
                liste.Add(b);
        return liste;
    }

    public int AnzahlVerfuegbar()
    {
        int anzahl = 0;
        foreach (var b in buecher)
            if (!b.Ausgeliehen)
                anzahl++;
        return anzahl;
    }
}
""",
r"""
var tb = K("Buch");
var t = K("Bibliothek");
Feld(t, "buecher", ListeVon(tb));
M(t, "Aufnehmen", null, tb);
M(t, "Ausleihen", typeof(bool), typeof(string));
M(t, "Ausgeliehene", ListeVon(tb));
M(t, "AnzahlVerfuegbar", typeof(int));
var bib = Neu(t);
Gleich(0, Ruf(bib, "AnzahlVerfuegbar"), "AnzahlVerfuegbar einer leeren Bibliothek");
foreach (var titel in new[] { "Netzwerktechnik", "C# für Einsteiger", "Datenbanken", "IT-Sicherheit" })
    Ruf(bib, "Aufnehmen", Neu(tb, titel));
Gleich(4, Ruf(bib, "AnzahlVerfuegbar"), "AnzahlVerfuegbar mit vier Büchern");
Gleich(true, Ruf(bib, "Ausleihen", "Datenbanken"), "Ausleihen(„Datenbanken“)");
Gleich(true, Ruf(bib, "Ausleihen", "Netzwerktechnik"), "Ausleihen(„Netzwerktechnik“)");
Gleich(false, Ruf(bib, "Ausleihen", "Datenbanken"), "zweites Ausleihen(„Datenbanken“)");
Gleich(false, Ruf(bib, "Ausleihen", "Kochbuch"), "Ausleihen eines unbekannten Titels");
Gleich(2, Ruf(bib, "AnzahlVerfuegbar"), "AnzahlVerfuegbar nach zwei Ausleihen");
var weg = Ruf(bib, "Ausgeliehene");
Gleich(2, Anzahl(weg), "Zahl der ausgeliehenen Bücher");
Gleich("Netzwerktechnik", Lies(Element(weg, 0), "Titel"), "erstes ausgeliehenes Buch (Reihenfolge der Aufnahme)");
Gleich("Datenbanken", Lies(Element(weg, 1), "Titel"), "zweites ausgeliehenes Buch");
""",
[r"""
public class Buch
{
    public string Titel { get; private set; }
    public bool Ausgeliehen { get; set; }
    public Buch(string titel) { Titel = titel; }
}

public class Bibliothek
{
    private List<Buch> buecher = new List<Buch>();
    public void Aufnehmen(Buch b) { buecher.Add(b); }
    public bool Ausleihen(string titel)
    {
        foreach (var b in buecher) if (b.Titel == titel) { b.Ausgeliehen = true; return true; }
        return false;
    }
    public List<Buch> Ausgeliehene()
    {
        var liste = new List<Buch>();
        foreach (var b in buecher) if (b.Ausgeliehen) liste.Add(b);
        return liste;
    }
    public int AnzahlVerfuegbar()
    {
        int n = 0;
        foreach (var b in buecher) if (!b.Ausgeliehen) n++;
        return n;
    }
}
"""],
"Beim Ausleihen müssen zwei Dinge zugleich stimmen: der Titel und der Zustand des Buchs.",
start=r"""
// Hier oben kannst du deine Klassen ausprobieren.
// Die Prüfung beachtet diesen Teil nicht.
Console.WriteLine("Bereit zum Testen.");
""" + BUCH + r"""
// Schreib die Klasse Bibliothek unter diese Zeile.
""")

aufgabe("pd08", "Abteilung und Team", "Klassen arbeiten zusammen",
r"""
**Situation:** Für die Personalübersicht gehören Mitarbeiter zu Abteilungen. Jede Abteilung hat eine Leitung und ein Team.

**Auftrag:** Schreib beide Klassen nach den Diagrammen.

""" + uml("Mitarbeiter", ["+ Name: string «Eigenschaft, von außen nur lesen»", "+ Gehalt: decimal «Eigenschaft, von außen nur lesen»"], ["+ Mitarbeiter(name: string, gehalt: decimal)"], legende=False) + r"""

""" + uml("Abteilung", ["- team: List<Mitarbeiter>", "+ Bezeichnung: string «Eigenschaft, von außen nur lesen»", "+ Leitung: Mitarbeiter «Eigenschaft»", "+ AnzahlMitarbeiter: int «Eigenschaft, nur lesen»"], ["+ Abteilung(bezeichnung: string)", "+ Einstellen(m: Mitarbeiter): bool", "+ Gehaltssumme(): decimal"]) + r"""

- `Einstellen` nimmt einen Mitarbeiter ins Team auf und liefert `true`. Ist genau dieses Mitarbeiterobjekt schon im Team, ändert sich nichts und die Methode liefert `false`.
- `Gehaltssumme` addiert die Gehälter des Teams. Die Leitung zählt nur mit, wenn sie auch im Team ist.
""",
r"""
var it = new Abteilung("IT");
var kaya = new Mitarbeiter("Kaya", 3800m);
it.Leitung = kaya;
it.Einstellen(kaya);
it.Einstellen(new Mitarbeiter("Ott", 3100m));
Console.WriteLine($"{it.Bezeichnung}: {it.AnzahlMitarbeiter} Personen, {it.Gehaltssumme()} €");

public class Mitarbeiter
{
    public string Name { get; private set; }
    public decimal Gehalt { get; private set; }

    public Mitarbeiter(string name, decimal gehalt)
    {
        Name = name;
        Gehalt = gehalt;
    }
}

public class Abteilung
{
    private List<Mitarbeiter> team = new List<Mitarbeiter>();

    public string Bezeichnung { get; private set; }
    public Mitarbeiter Leitung { get; set; }

    public int AnzahlMitarbeiter
    {
        get { return team.Count; }
    }

    public Abteilung(string bezeichnung)
    {
        Bezeichnung = bezeichnung;
    }

    public bool Einstellen(Mitarbeiter m)
    {
        if (team.Contains(m))
            return false;
        team.Add(m);
        return true;
    }

    public decimal Gehaltssumme()
    {
        decimal summe = 0;
        foreach (var m in team)
            summe += m.Gehalt;
        return summe;
    }
}
""",
r"""
var tm = K("Mitarbeiter");
Eig(tm, "Name", typeof(string), false);
Eig(tm, "Gehalt", typeof(decimal), false);
Ktor(tm, typeof(string), typeof(decimal));
var t = K("Abteilung");
Feld(t, "team", ListeVon(tm));
Eig(t, "Bezeichnung", typeof(string), false);
Eig(t, "Leitung", tm);
Eig(t, "AnzahlMitarbeiter", typeof(int), false);
Ktor(t, typeof(string));
M(t, "Einstellen", typeof(bool), tm);
M(t, "Gehaltssumme", typeof(decimal));
var it = Neu(t, "IT");
Gleich("IT", Lies(it, "Bezeichnung"), "Bezeichnung nach dem Anlegen");
Gleich(0, Lies(it, "AnzahlMitarbeiter"), "AnzahlMitarbeiter einer neuen Abteilung");
Gleich(0m, Ruf(it, "Gehaltssumme"), "Gehaltssumme einer neuen Abteilung");
var kaya = Neu(tm, "Kaya", 3800m);
Setz(it, "Leitung", kaya);
Gleich(0m, Ruf(it, "Gehaltssumme"), "Gehaltssumme, wenn nur die Leitung gesetzt ist");
Gleich(true, Ruf(it, "Einstellen", kaya), "Einstellen von Kaya");
Gleich(false, Ruf(it, "Einstellen", kaya), "zweites Einstellen von Kaya");
Gleich(true, Ruf(it, "Einstellen", Neu(tm, "Ott", 3100m)), "Einstellen von Ott");
Gleich(2, Lies(it, "AnzahlMitarbeiter"), "AnzahlMitarbeiter nach zwei Einstellungen");
Gleich(6900m, Ruf(it, "Gehaltssumme"), "Gehaltssumme mit Kaya und Ott");
Wahr(object.ReferenceEquals(kaya, Lies(it, "Leitung")), "Die Leitung soll genau das übergebene Mitarbeiterobjekt sein.");
""",
[r"""
public class Mitarbeiter
{
    public string Name { get; private set; }
    public decimal Gehalt { get; private set; }
    public Mitarbeiter(string name, decimal gehalt) { Name = name; Gehalt = gehalt; }
}

public class Abteilung
{
    private List<Mitarbeiter> team = new List<Mitarbeiter>();
    public string Bezeichnung { get; private set; }
    public Mitarbeiter Leitung { get; set; }
    public int AnzahlMitarbeiter { get { return team.Count; } }
    public Abteilung(string bezeichnung) { Bezeichnung = bezeichnung; }
    public bool Einstellen(Mitarbeiter m) { team.Add(m); return true; }
    public decimal Gehaltssumme()
    {
        decimal summe = Leitung == null ? 0 : Leitung.Gehalt;
        foreach (var m in team) summe += m.Gehalt;
        return summe;
    }
}
"""],
"Eine Liste kann dir sagen, ob ein bestimmtes Objekt schon in ihr steckt. Für die Gehaltssumme brauchst du nur das Team.")

aufgabe("pd09", "Fehler in der Teilnehmerliste", "Fehler finden",
r"""
**Situation:** Für Schulungen im Schulungszentrum Detmold gibt es eine Teilnehmerliste mit begrenzten Plätzen. Der Code im Editor stürzt ab und zählt falsch.

**Auftrag:** Finde und korrigiere die vier Fehler.

""" + uml("Teilnehmerliste", ["- namen: List<string>", "+ MaxTeilnehmer: int «Eigenschaft, von außen nur lesen»"], ["+ Teilnehmerliste(maxTeilnehmer: int)", "+ Anmelden(name: string): bool", "+ Anzahl(): int"]) + r"""

- `Anmelden` nimmt den Namen auf und liefert `true`.
- Ist die Liste voll oder steht der Name schon darin, ändert sich nichts und die Methode liefert `false`.
- `Anzahl` liefert die Zahl der angemeldeten Personen.
""",
r"""
var liste = new Teilnehmerliste(2);
Console.WriteLine(liste.Anmelden("Kaya"));
Console.WriteLine(liste.Anmelden("Kaya"));
Console.WriteLine(liste.Anzahl());

public class Teilnehmerliste
{
    private List<string> namen = new List<string>();

    public int MaxTeilnehmer { get; private set; }

    public Teilnehmerliste(int maxTeilnehmer)
    {
        MaxTeilnehmer = maxTeilnehmer;
    }

    public bool Anmelden(string name)
    {
        if (namen.Count >= MaxTeilnehmer || namen.Contains(name))
            return false;
        namen.Add(name);
        return true;
    }

    public int Anzahl()
    {
        return namen.Count;
    }
}
""",
r"""
var t = K("Teilnehmerliste");
Feld(t, "namen", typeof(System.Collections.Generic.List<string>));
Eig(t, "MaxTeilnehmer", typeof(int), false);
Ktor(t, typeof(int));
M(t, "Anmelden", typeof(bool), typeof(string));
M(t, "Anzahl", typeof(int));
var l = Neu(t, 2);
Gleich(0, Ruf(l, "Anzahl"), "Anzahl einer neuen Liste");
Gleich(true, Ruf(l, "Anmelden", "Kaya"), "Anmelden(„Kaya“)");
Gleich(1, Ruf(l, "Anzahl"), "Anzahl nach einer Anmeldung");
Gleich(false, Ruf(l, "Anmelden", "Kaya"), "zweites Anmelden(„Kaya“)");
Gleich(true, Ruf(l, "Anmelden", "Ott"), "Anmelden(„Ott“)");
Gleich(false, Ruf(l, "Anmelden", "Berg"), "Anmelden(„Berg“) bei voller Liste mit 2 Plätzen");
Gleich(2, Ruf(l, "Anzahl"), "Anzahl bei voller Liste");
""",
[r"""
public class Teilnehmerliste
{
    private List<string> namen = new List<string>();
    public int MaxTeilnehmer { get; private set; }
    public Teilnehmerliste(int maxTeilnehmer) { MaxTeilnehmer = maxTeilnehmer; }
    public bool Anmelden(string name)
    {
        if (namen.Count >= MaxTeilnehmer) return false;
        namen.Add(name);
        return true;
    }
    public int Anzahl() { return namen.Count; }
}
""", r"""
public class Teilnehmerliste
{
    private List<string> namen = new List<string>();
    public int MaxTeilnehmer { get; private set; }
    public Teilnehmerliste(int maxTeilnehmer) { MaxTeilnehmer = maxTeilnehmer; }
    public bool Anmelden(string name)
    {
        if (namen.Count > MaxTeilnehmer || namen.Contains(name)) return false;
        namen.Add(name);
        return true;
    }
    public int Anzahl() { return namen.Count; }
}
"""],
"Starte mit dem Absturz: Was ist die Liste, bevor jemand etwas hineinlegt? Dann rechne die Grenzfälle mit 2 Plätzen im Kopf durch.",
start=r"""
// Hier oben kannst du die Klasse ausprobieren.
// Die Prüfung beachtet diesen Teil nicht.
var liste = new Teilnehmerliste(2);
Console.WriteLine(liste.Anzahl());

public class Teilnehmerliste
{
    private List<string> namen;

    public int MaxTeilnehmer { get; private set; }

    public Teilnehmerliste(int maxTeilnehmer)
    {
        MaxTeilnehmer = maxTeilnehmer;
    }

    public bool Anmelden(string name)
    {
        if (namen.Count > MaxTeilnehmer)
            return false;
        namen.Add(name);
        return true;
    }

    public int Anzahl()
    {
        return namen.Count - 1;
    }
}
""")

aufgabe("pd10", "Parkhaus ergänzen", "Code ergänzen",
r"""
**Situation:** Das Parkhaus am Bahnhof Detmold zählt seine Stellplätze. Gerüst, Feld und Konstruktor stehen schon im Editor, die Methoden fehlen noch.

**Auftrag:** Ergänze die Klasse nach der Vorgabe.

""" + uml("Parkhaus", ["- kennzeichen: List<string>", "+ Stellplaetze: int «Eigenschaft, von außen nur lesen»", "+ FreiePlaetze: int «Eigenschaft, nur lesen, berechnet»"], ["+ Parkhaus(stellplaetze: int)", "+ Einfahren(kz: string): bool", "+ Ausfahren(kz: string): bool"]) + r"""

- `Einfahren` merkt sich das Kennzeichen und liefert `true`. Ist das Parkhaus voll oder steht das Kennzeichen schon drin, liefert die Methode `false`.
- `Ausfahren` entfernt das Kennzeichen und liefert `true`. War das Auto gar nicht drin, liefert sie `false`.
""",
r"""
var ph = new Parkhaus(2);
ph.Einfahren("LIP-A 1");
Console.WriteLine($"{ph.FreiePlaetze} Platz frei");

public class Parkhaus
{
    private List<string> kennzeichen = new List<string>();

    public int Stellplaetze { get; private set; }

    public int FreiePlaetze
    {
        get { return Stellplaetze - kennzeichen.Count; }
    }

    public Parkhaus(int stellplaetze)
    {
        Stellplaetze = stellplaetze;
    }

    public bool Einfahren(string kz)
    {
        if (FreiePlaetze == 0 || kennzeichen.Contains(kz))
            return false;
        kennzeichen.Add(kz);
        return true;
    }

    public bool Ausfahren(string kz)
    {
        return kennzeichen.Remove(kz);
    }
}
""",
r"""
var t = K("Parkhaus");
Feld(t, "kennzeichen", typeof(System.Collections.Generic.List<string>));
Eig(t, "Stellplaetze", typeof(int), false);
Eig(t, "FreiePlaetze", typeof(int), false);
Ktor(t, typeof(int));
M(t, "Einfahren", typeof(bool), typeof(string));
M(t, "Ausfahren", typeof(bool), typeof(string));
var p = Neu(t, 2);
Gleich(2, Lies(p, "FreiePlaetze"), "FreiePlaetze eines leeren Parkhauses mit 2 Plätzen");
Gleich(true, Ruf(p, "Einfahren", "LIP-A 1"), "Einfahren(„LIP-A 1“)");
Gleich(false, Ruf(p, "Einfahren", "LIP-A 1"), "zweites Einfahren(„LIP-A 1“)");
Gleich(1, Lies(p, "FreiePlaetze"), "FreiePlaetze nach einem Auto");
Gleich(true, Ruf(p, "Einfahren", "DT-B 2"), "Einfahren(„DT-B 2“)");
Gleich(false, Ruf(p, "Einfahren", "BI-C 3"), "Einfahren bei vollem Parkhaus");
Gleich(0, Lies(p, "FreiePlaetze"), "FreiePlaetze bei vollem Parkhaus");
Gleich(true, Ruf(p, "Ausfahren", "LIP-A 1"), "Ausfahren(„LIP-A 1“)");
Gleich(false, Ruf(p, "Ausfahren", "LIP-A 1"), "zweites Ausfahren(„LIP-A 1“)");
Gleich(1, Lies(p, "FreiePlaetze"), "FreiePlaetze nach dem Ausfahren");
Gleich(true, Ruf(p, "Einfahren", "BI-C 3"), "Einfahren(„BI-C 3“) nach dem Ausfahren");
""",
[r"""
public class Parkhaus
{
    private List<string> kennzeichen = new List<string>();
    public int Stellplaetze { get; private set; }
    public int FreiePlaetze { get { return Stellplaetze - kennzeichen.Count; } }
    public Parkhaus(int stellplaetze) { Stellplaetze = stellplaetze; }
    public bool Einfahren(string kz)
    {
        if (FreiePlaetze == 0) return false;
        kennzeichen.Add(kz);
        return true;
    }
    public bool Ausfahren(string kz) { kennzeichen.Remove(kz); return true; }
}
"""],
"Die freien Plätze ergeben sich aus Stellplätzen und belegten Plätzen. Manche Listenmethoden melden selbst zurück, ob sie etwas gefunden haben.",
start=r"""
// Hier oben kannst du die Klasse ausprobieren.
// Die Prüfung beachtet diesen Teil nicht.
var ph = new Parkhaus(2);
Console.WriteLine(ph.Stellplaetze);

public class Parkhaus
{
    private List<string> kennzeichen = new List<string>();

    public int Stellplaetze { get; private set; }

    // Hier fehlt die Eigenschaft FreiePlaetze.

    public Parkhaus(int stellplaetze)
    {
        Stellplaetze = stellplaetze;
    }

    // Hier fehlen die Methoden Einfahren und Ausfahren.
}
""")

SPIELER = r"""
public class Spieler
{
    public string Name { get; private set; }
    public int Punkte { get; private set; }

    public Spieler(string name, int punkte)
    {
        Name = name;
        Punkte = punkte;
    }
}
"""

aufgabe("pd11", "Rangliste beim Azubi-Turnier", "Auswerten einer Liste",
r"""
**Situation:** Beim Kicker-Turnier der Azubis sammelt eine Rangliste die Punkte. Die Klasse `Spieler` steht schon im Editor.

**Auftrag:** Schreib die Klasse `Rangliste` nach dem Diagramm.

""" + uml("Rangliste", ["- spieler: List<Spieler>"], ["+ Hinzufuegen(s: Spieler): void", "+ Bester(): Spieler", "+ Durchschnitt(): double", "+ AnzahlUeber(grenze: int): int"]) + r"""

- `Bester` liefert den Spieler mit den meisten Punkten. Bei Gleichstand gewinnt, wer zuerst hinzugefügt wurde. In einer leeren Rangliste liefert die Methode `null`.
- `Durchschnitt` liefert den Punkteschnitt mit Nachkommastellen, für eine leere Rangliste 0.
- `AnzahlUeber` zählt die Spieler, die mehr Punkte als `grenze` haben.
""",
r"""
var r = new Rangliste();
r.Hinzufuegen(new Spieler("Kaya", 12));
r.Hinzufuegen(new Spieler("Ott", 17));
Console.WriteLine($"{r.Bester().Name} führt, Schnitt {r.Durchschnitt()}");
""" + SPIELER + r"""
public class Rangliste
{
    private List<Spieler> spieler = new List<Spieler>();

    public void Hinzufuegen(Spieler s)
    {
        spieler.Add(s);
    }

    public Spieler Bester()
    {
        Spieler bester = null;
        foreach (var s in spieler)
            if (bester == null || s.Punkte > bester.Punkte)
                bester = s;
        return bester;
    }

    public double Durchschnitt()
    {
        if (spieler.Count == 0)
            return 0;
        int summe = 0;
        foreach (var s in spieler)
            summe += s.Punkte;
        return (double)summe / spieler.Count;
    }

    public int AnzahlUeber(int grenze)
    {
        int anzahl = 0;
        foreach (var s in spieler)
            if (s.Punkte > grenze)
                anzahl++;
        return anzahl;
    }
}
""",
r"""
var ts = K("Spieler");
var t = K("Rangliste");
Feld(t, "spieler", ListeVon(ts));
M(t, "Hinzufuegen", null, ts);
M(t, "Bester", ts);
M(t, "Durchschnitt", typeof(double));
M(t, "AnzahlUeber", typeof(int), typeof(int));
var r = Neu(t);
Gleich(null, Ruf(r, "Bester"), "Bester in einer leeren Rangliste");
Gleich(0.0, Ruf(r, "Durchschnitt"), "Durchschnitt einer leeren Rangliste");
Ruf(r, "Hinzufuegen", Neu(ts, "Kaya", 12));
Ruf(r, "Hinzufuegen", Neu(ts, "Ott", 17));
Ruf(r, "Hinzufuegen", Neu(ts, "Berg", 17));
Ruf(r, "Hinzufuegen", Neu(ts, "Sahin", 5));
Gleich("Ott", Lies(Ruf(r, "Bester"), "Name"), "Name des besten Spielers (Gleichstand Ott und Berg)");
Gleich(12.75, Ruf(r, "Durchschnitt"), "Durchschnitt von 12, 17, 17, 5");
Gleich(2, Ruf(r, "AnzahlUeber", 12), "AnzahlUeber(12)");
Gleich(4, Ruf(r, "AnzahlUeber", 0), "AnzahlUeber(0)");
Gleich(0, Ruf(r, "AnzahlUeber", 17), "AnzahlUeber(17)");
""",
[r"""
public class Spieler
{
    public string Name { get; private set; }
    public int Punkte { get; private set; }
    public Spieler(string name, int punkte) { Name = name; Punkte = punkte; }
}

public class Rangliste
{
    private List<Spieler> spieler = new List<Spieler>();
    public void Hinzufuegen(Spieler s) { spieler.Add(s); }
    public Spieler Bester()
    {
        Spieler bester = null;
        foreach (var s in spieler) if (bester == null || s.Punkte >= bester.Punkte) bester = s;
        return bester;
    }
    public double Durchschnitt()
    {
        if (spieler.Count == 0) return 0;
        int summe = 0;
        foreach (var s in spieler) summe += s.Punkte;
        return (double)summe / spieler.Count;
    }
    public int AnzahlUeber(int grenze)
    {
        int n = 0;
        foreach (var s in spieler) if (s.Punkte > grenze) n++;
        return n;
    }
}
""", r"""
public class Spieler
{
    public string Name { get; private set; }
    public int Punkte { get; private set; }
    public Spieler(string name, int punkte) { Name = name; Punkte = punkte; }
}

public class Rangliste
{
    private List<Spieler> spieler = new List<Spieler>();
    public void Hinzufuegen(Spieler s) { spieler.Add(s); }
    public Spieler Bester()
    {
        Spieler bester = null;
        foreach (var s in spieler) if (bester == null || s.Punkte > bester.Punkte) bester = s;
        return bester;
    }
    public double Durchschnitt()
    {
        if (spieler.Count == 0) return 0;
        int summe = 0;
        foreach (var s in spieler) summe += s.Punkte;
        return summe / spieler.Count;
    }
    public int AnzahlUeber(int grenze)
    {
        int n = 0;
        foreach (var s in spieler) if (s.Punkte >= grenze) n++;
        return n;
    }
}
"""],
"Merk dir beim Durchlaufen den bisher besten Spieler. Nur wer echt mehr Punkte hat, löst ihn ab.",
start=r"""
// Hier oben kannst du deine Klassen ausprobieren.
// Die Prüfung beachtet diesen Teil nicht.
Console.WriteLine("Bereit zum Testen.");
""" + SPIELER + r"""
// Schreib die Klasse Rangliste unter diese Zeile.
""")
