from basis import block, aufgabe, uml, code, START

block("pruefungsnah", "Prüfungsnah: UML, Fehler, Ergänzen",
      "Größere Aufgaben wie in der Prüfung: mehrere Klassen nach Diagramm, Fehlersuche, Lücken füllen und Pseudocode umsetzen.")

aufgabe("pf01", "Werkstattauftrag", "UML umsetzen",
r"""
**Situation:** Die Kfz-Werkstatt erfasst Aufträge. Jeder Auftrag besteht aus Positionen wie Material und Arbeitszeit.

**Auftrag:** Setze beide Klassendiagramme um. Ein Auftrag kennt beliebig viele Positionen.

""" + uml("Position", ["+ Bezeichnung: string «Eigenschaft, von außen nur lesen»", "+ Menge: int «Eigenschaft, von außen nur lesen»", "+ Einzelpreis: decimal «Eigenschaft, von außen nur lesen»"], ["+ Position(bezeichnung: string, menge: int, einzelpreis: decimal)", "+ Gesamt(): decimal"], legende=False) + r"""

""" + uml("Auftrag", ["+ Nummer: int «Eigenschaft, von außen nur lesen»", "+ Kunde: string «Eigenschaft, von außen nur lesen»", "- positionen: List<Position>", "+ AnzahlPositionen: int «Eigenschaft, nur lesen»"], ["+ Auftrag(nummer: int, kunde: string)", "+ Hinzufuegen(p: Position): void", "+ Netto(): decimal", "+ Brutto(): decimal"]) + r"""

- `Gesamt` ist Menge mal Einzelpreis.
- `Netto` ist die Summe aller Positionen, `Brutto` der Nettobetrag plus 19 Prozent Mehrwertsteuer, kaufmännisch auf zwei Nachkommastellen gerundet.
- `AnzahlPositionen` nennt die Zahl der erfassten Positionen.
""",
r"""
var a = new Auftrag(5012, "Autohaus Hellweg");
a.Hinzufuegen(new Position("Ölwechsel", 1, 49.90m));
a.Hinzufuegen(new Position("Arbeitszeit", 2, 65m));
Console.WriteLine($"Netto {a.Netto()} €, brutto {a.Brutto()} €");

public class Position
{
    public string Bezeichnung { get; private set; }
    public int Menge { get; private set; }
    public decimal Einzelpreis { get; private set; }

    public Position(string bezeichnung, int menge, decimal einzelpreis)
    {
        Bezeichnung = bezeichnung;
        Menge = menge;
        Einzelpreis = einzelpreis;
    }

    public decimal Gesamt()
    {
        return Menge * Einzelpreis;
    }
}

public class Auftrag
{
    private List<Position> positionen = new List<Position>();

    public int Nummer { get; private set; }
    public string Kunde { get; private set; }
    public int AnzahlPositionen
    {
        get { return positionen.Count; }
    }

    public Auftrag(int nummer, string kunde)
    {
        Nummer = nummer;
        Kunde = kunde;
    }

    public void Hinzufuegen(Position p)
    {
        positionen.Add(p);
    }

    public decimal Netto()
    {
        decimal summe = 0;
        foreach (var p in positionen)
            summe += p.Gesamt();
        return summe;
    }

    public decimal Brutto()
    {
        return Math.Round(Netto() * 1.19m, 2, MidpointRounding.AwayFromZero);
    }
}
""",
r"""
var tp = K("Position");
Eig(tp, "Bezeichnung", typeof(string), false);
Eig(tp, "Menge", typeof(int), false);
Eig(tp, "Einzelpreis", typeof(decimal), false);
Ktor(tp, typeof(string), typeof(int), typeof(decimal));
M(tp, "Gesamt", typeof(decimal));
var ta = K("Auftrag");
Eig(ta, "Nummer", typeof(int), false);
Eig(ta, "Kunde", typeof(string), false);
Feld(ta, "positionen", ListeVon(tp));
Eig(ta, "AnzahlPositionen", typeof(int), null);
Ktor(ta, typeof(int), typeof(string));
M(ta, "Hinzufuegen", null, tp);
M(ta, "Netto", typeof(decimal));
M(ta, "Brutto", typeof(decimal));
Gleich(130m, Ruf(Neu(tp, "Arbeitszeit", 2, 65m), "Gesamt"), "Gesamt von 2 × 65 €");
var a = Neu(ta, 5012, "Autohaus Hellweg");
Gleich(0, Lies(a, "AnzahlPositionen"), "AnzahlPositionen eines neuen Auftrags");
Gleich(0m, Ruf(a, "Netto"), "Netto eines neuen Auftrags");
Ruf(a, "Hinzufuegen", Neu(tp, "Ölwechsel", 1, 49.90m));
Ruf(a, "Hinzufuegen", Neu(tp, "Arbeitszeit", 2, 65m));
Ruf(a, "Hinzufuegen", Neu(tp, "Zündkerze", 4, 7.45m));
Gleich(3, Lies(a, "AnzahlPositionen"), "AnzahlPositionen nach drei Positionen");
Gleich(209.70m, Ruf(a, "Netto"), "Netto für Ölwechsel, Arbeitszeit und Zündkerzen");
Gleich(249.54m, Ruf(a, "Brutto"), "Brutto bei 209,70 € netto");
var b = Neu(ta, 1, "Test");
Ruf(b, "Hinzufuegen", Neu(tp, "Schraube", 1, 0.5m));
Gleich(0.60m, Ruf(b, "Brutto"), "Brutto bei 0,50 € netto");
""",
[r"""
public class Position
{
    public string Bezeichnung { get; private set; }
    public int Menge { get; private set; }
    public decimal Einzelpreis { get; private set; }
    public Position(string bezeichnung, int menge, decimal einzelpreis) { Bezeichnung = bezeichnung; Menge = menge; Einzelpreis = einzelpreis; }
    public decimal Gesamt() { return Menge * Einzelpreis; }
}

public class Auftrag
{
    private List<Position> positionen = new List<Position>();
    public int Nummer { get; private set; }
    public string Kunde { get; private set; }
    public int AnzahlPositionen { get { return positionen.Count; } }
    public Auftrag(int nummer, string kunde) { Nummer = nummer; Kunde = kunde; }
    public void Hinzufuegen(Position p) { positionen.Add(p); }
    public decimal Netto()
    {
        decimal summe = 0;
        foreach (var p in positionen) summe += p.Einzelpreis;
        return summe;
    }
    public decimal Brutto() { return Math.Round(Netto() * 1.19m, 2); }
}
"""],
"Der Auftrag fragt jede Position nach ihrem Gesamtbetrag, statt selbst zu rechnen.")

aufgabe("pf02", "Hotel in Detmold", "UML umsetzen",
r"""
**Situation:** Ein kleines Hotel in Detmold verwaltet seine Zimmer. Gäste sollen ein freies Zimmer mit genug Betten bekommen.

**Auftrag:** Setze beide Klassendiagramme um.

""" + uml("Zimmer", ["+ Nummer: int «Eigenschaft, von außen nur lesen»", "+ Betten: int «Eigenschaft, von außen nur lesen»", "+ Belegt: bool «Eigenschaft, von außen nur lesen»"], ["+ Zimmer(nummer: int, betten: int)", "+ Belegen(): bool", "+ Freigeben(): void"], legende=False) + r"""

""" + uml("Hotel", ["- zimmer: List<Zimmer>"], ["+ Hinzufuegen(z: Zimmer): void", "+ Einchecken(personen: int): int", "+ Auschecken(nummer: int): bool"]) + r"""

- Ein neues Zimmer ist frei. `Belegen` belegt ein freies Zimmer und liefert dann `true`. Ist das Zimmer schon belegt, ändert sich nichts und das Ergebnis ist `false`.
- `Einchecken` belegt das erste freie Zimmer in der Reihenfolge des Hinzufügens, das genug Betten hat, und liefert dessen Nummer. Gibt es keins, ist das Ergebnis -1.
- `Auschecken` gibt das Zimmer mit der Nummer frei und liefert `true`. War es nicht belegt oder gibt es die Nummer nicht, ist das Ergebnis `false`.
""",
r"""
var hotel = new Hotel();
hotel.Hinzufuegen(new Zimmer(101, 1));
hotel.Hinzufuegen(new Zimmer(102, 2));
Console.WriteLine(hotel.Einchecken(2));

public class Zimmer
{
    public int Nummer { get; private set; }
    public int Betten { get; private set; }
    public bool Belegt { get; private set; }

    public Zimmer(int nummer, int betten)
    {
        Nummer = nummer;
        Betten = betten;
    }

    public bool Belegen()
    {
        if (Belegt)
            return false;
        Belegt = true;
        return true;
    }

    public void Freigeben()
    {
        Belegt = false;
    }
}

public class Hotel
{
    private List<Zimmer> zimmer = new List<Zimmer>();

    public void Hinzufuegen(Zimmer z)
    {
        zimmer.Add(z);
    }

    public int Einchecken(int personen)
    {
        foreach (var z in zimmer)
        {
            if (!z.Belegt && z.Betten >= personen)
            {
                z.Belegen();
                return z.Nummer;
            }
        }
        return -1;
    }

    public bool Auschecken(int nummer)
    {
        foreach (var z in zimmer)
        {
            if (z.Nummer == nummer && z.Belegt)
            {
                z.Freigeben();
                return true;
            }
        }
        return false;
    }
}
""",
r"""
var tz = K("Zimmer");
Eig(tz, "Nummer", typeof(int), false);
Eig(tz, "Betten", typeof(int), false);
Eig(tz, "Belegt", typeof(bool), false);
Ktor(tz, typeof(int), typeof(int));
M(tz, "Belegen", typeof(bool));
M(tz, "Freigeben", null);
var th = K("Hotel");
Feld(th, "zimmer", ListeVon(tz));
M(th, "Hinzufuegen", null, tz);
M(th, "Einchecken", typeof(int), typeof(int));
M(th, "Auschecken", typeof(bool), typeof(int));
var z = Neu(tz, 7, 2);
Gleich(false, Lies(z, "Belegt"), "Belegt bei einem neuen Zimmer");
Gleich(true, Ruf(z, "Belegen"), "erstes Belegen()");
Gleich(false, Ruf(z, "Belegen"), "Belegen() eines belegten Zimmers");
Ruf(z, "Freigeben");
Gleich(false, Lies(z, "Belegt"), "Belegt nach Freigeben()");
var h = Neu(th);
Gleich(-1, Ruf(h, "Einchecken", 1), "Einchecken in ein Hotel ohne Zimmer");
Ruf(h, "Hinzufuegen", Neu(tz, 101, 1));
Ruf(h, "Hinzufuegen", Neu(tz, 102, 2));
Ruf(h, "Hinzufuegen", Neu(tz, 103, 2));
Gleich(102, Ruf(h, "Einchecken", 2), "Einchecken(2) bei Zimmern 101 (1 Bett), 102 und 103 (je 2 Betten)");
Gleich(101, Ruf(h, "Einchecken", 1), "danach Einchecken(1)");
Gleich(103, Ruf(h, "Einchecken", 1), "danach noch einmal Einchecken(1)");
Gleich(-1, Ruf(h, "Einchecken", 1), "Einchecken(1), wenn alle Zimmer belegt sind");
Gleich(true, Ruf(h, "Auschecken", 102), "Auschecken(102)");
Gleich(false, Ruf(h, "Auschecken", 102), "noch einmal Auschecken(102)");
Gleich(false, Ruf(h, "Auschecken", 999), "Auschecken(999)");
Gleich(-1, Ruf(h, "Einchecken", 3), "Einchecken(3) bei höchstens 2 Betten");
Gleich(102, Ruf(h, "Einchecken", 2), "Einchecken(2) nach dem Auschecken aus 102");
""",
[r"""
public class Zimmer
{
    public int Nummer { get; private set; }
    public int Betten { get; private set; }
    public bool Belegt { get; private set; }
    public Zimmer(int nummer, int betten) { Nummer = nummer; Betten = betten; }
    public bool Belegen() { Belegt = true; return true; }
    public void Freigeben() { Belegt = false; }
}

public class Hotel
{
    private List<Zimmer> zimmer = new List<Zimmer>();
    public void Hinzufuegen(Zimmer z) { zimmer.Add(z); }
    public int Einchecken(int personen)
    {
        foreach (var z in zimmer)
            if (!z.Belegt && z.Betten >= personen) { z.Belegen(); return z.Nummer; }
        return -1;
    }
    public bool Auschecken(int nummer)
    {
        foreach (var z in zimmer)
            if (z.Nummer == nummer && z.Belegt) { z.Freigeben(); return true; }
        return false;
    }
}
""", r"""
public class Zimmer
{
    public int Nummer { get; private set; }
    public int Betten { get; private set; }
    public bool Belegt { get; private set; }
    public Zimmer(int nummer, int betten) { Nummer = nummer; Betten = betten; }
    public bool Belegen() { if (Belegt) return false; Belegt = true; return true; }
    public void Freigeben() { Belegt = false; }
}

public class Hotel
{
    private List<Zimmer> zimmer = new List<Zimmer>();
    public void Hinzufuegen(Zimmer z) { zimmer.Add(z); }
    public int Einchecken(int personen)
    {
        foreach (var z in zimmer)
            if (!z.Belegt && z.Betten == personen) { z.Belegen(); return z.Nummer; }
        return -1;
    }
    public bool Auschecken(int nummer)
    {
        foreach (var z in zimmer)
            if (z.Nummer == nummer) { z.Freigeben(); return true; }
        return false;
    }
}
"""],
"Das Hotel geht seine Zimmer der Reihe nach durch und fragt jedes, ob es frei ist und genug Betten hat.")

aufgabe("pf03", "Fehler in der Fahrkarte", "Fehler finden",
r"""
**Situation:** Der Fahrkartenautomat rechnet falsch. Der Code im Editor lässt sich übersetzen, enthält aber vier Fehler gegenüber der Vorgabe.

**Auftrag:** Finde und korrigiere die vier Fehler.

""" + uml("Fahrkarte", ["- preis: decimal", "+ Preis: decimal «Eigenschaft mit Prüfung»", "+ Ermaessigt: bool «Eigenschaft, von außen nur lesen»"], ["+ Fahrkarte(preis: decimal, ermaessigt: bool)", "+ Endpreis(): decimal"]) + r"""

- Der Preis muss größer als 0 sein. Sonst löst das Setzen eine `ArgumentException` aus, auch schon im Konstruktor.
- Ermäßigte Fahrkarten kosten die Hälfte des Preises, alle anderen den vollen Preis.
""",
r"""
var karte = new Fahrkarte(8.40m, true);
Console.WriteLine(karte.Endpreis());

public class Fahrkarte
{
    private decimal preis;

    public decimal Preis
    {
        get { return preis; }
        set
        {
            if (value <= 0)
                throw new ArgumentException("Der Preis muss größer als 0 sein.");
            preis = value;
        }
    }

    public bool Ermaessigt { get; private set; }

    public Fahrkarte(decimal preis, bool ermaessigt)
    {
        Preis = preis;
        Ermaessigt = ermaessigt;
    }

    public decimal Endpreis()
    {
        return Ermaessigt ? Preis / 2 : Preis;
    }
}
""",
r"""
var t = K("Fahrkarte");
Feld(t, "preis", typeof(decimal));
Eig(t, "Preis", typeof(decimal));
Eig(t, "Ermaessigt", typeof(bool), false);
Ktor(t, typeof(decimal), typeof(bool));
M(t, "Endpreis", typeof(decimal));
var k = Neu(t, 8.40m, true);
Gleich(8.40m, Lies(k, "Preis"), "Preis von new Fahrkarte(8.40m, true)");
Gleich(4.20m, Ruf(k, "Endpreis"), "Endpreis einer ermäßigten Karte zu 8,40 €");
Gleich(8.40m, Ruf(Neu(t, 8.40m, false), "Endpreis"), "Endpreis einer normalen Karte zu 8,40 €");
Wirft(() => Setz(k, "Preis", 0m), "Der Preis 0 soll einen Fehler auslösen.");
Wirft(() => Neu(t, -3m, false), "Ein negativer Preis im Konstruktor soll einen Fehler auslösen.");
""",
[r"""
public class Fahrkarte
{
    private decimal preis;
    public decimal Preis
    {
        get { return preis; }
        set { if (value < 0) throw new ArgumentException("ungültig"); preis = value; }
    }
    public bool Ermaessigt { get; private set; }
    public Fahrkarte(decimal preis, bool ermaessigt) { Preis = preis; Ermaessigt = ermaessigt; }
    public decimal Endpreis() { return Ermaessigt ? Preis / 2 : Preis; }
}
"""],
"Vergleiche Sichtbarkeit, Konstruktor, Prüfung und Rechnung Zeile für Zeile mit der Vorgabe.",
start=r"""
// Hier oben kannst du die Klasse ausprobieren. Die Prüfung beachtet diesen Teil nicht.
var karte = new Fahrkarte(8.40m, true);
Console.WriteLine(karte.Endpreis());

public class Fahrkarte
{
    public decimal preis;

    public decimal Preis
    {
        get { return preis; }
        set
        {
            if (value < 0)
                throw new ArgumentException("Der Preis muss größer als 0 sein.");
            preis = value;
        }
    }

    public bool Ermaessigt { get; private set; }

    public Fahrkarte(decimal preis, bool ermaessigt)
    {
        preis = preis;
        Ermaessigt = ermaessigt;
    }

    public decimal Endpreis()
    {
        return Ermaessigt ? Preis * 2 : Preis;
    }
}
""")

VORSTELLUNG_KOPF = r"""
public class Vorstellung
{
    private bool[] plaetze;

    public string Film { get; private set; }

    public Vorstellung(string film, int anzahlPlaetze)
    {
        Film = film;
        plaetze = new bool[anzahlPlaetze];
    }
"""

aufgabe("pf04", "Kinovorstellung ergänzen", "Code ergänzen",
r"""
**Situation:** Das Kino am Detmolder Marktplatz verkauft Plätze für eine Vorstellung. Die Klasse `Vorstellung` ist angefangen. Das Array `plaetze` merkt sich für jeden Platz, ob er gebucht ist. Platz 1 steht an Position 0.

**Auftrag:** Ergänze in `Vorstellung` die drei fehlenden Methoden.

""" + uml("Vorstellung", ["- plaetze: bool[]", "+ Film: string «Eigenschaft, von außen nur lesen»"], ["+ Vorstellung(film: string, anzahlPlaetze: int)", "+ Buchen(platz: int): bool", "+ FreiePlaetze(): int", "+ AuslastungProzent(): double"]) + r"""

- `Buchen` bucht den Platz mit der angegebenen Nummer und liefert `true`. Ist der Platz schon gebucht oder gibt es die Nummer nicht, ändert sich nichts und das Ergebnis ist `false`.
- `FreiePlaetze` zählt die noch nicht gebuchten Plätze.
- `AuslastungProzent` liefert den Anteil der gebuchten Plätze in Prozent, zum Beispiel 25 bei einem von vier Plätzen.
""",
r"""
var v = new Vorstellung("Hermann der Cherusker", 4);
v.Buchen(2);
Console.WriteLine($"{v.FreiePlaetze()} frei, {v.AuslastungProzent()} % belegt");
""" + VORSTELLUNG_KOPF + r"""
    public bool Buchen(int platz)
    {
        if (platz < 1 || platz > plaetze.Length || plaetze[platz - 1])
            return false;
        plaetze[platz - 1] = true;
        return true;
    }

    public int FreiePlaetze()
    {
        int frei = 0;
        foreach (bool gebucht in plaetze)
            if (!gebucht)
                frei++;
        return frei;
    }

    public double AuslastungProzent()
    {
        int gebucht = plaetze.Length - FreiePlaetze();
        return 100.0 * gebucht / plaetze.Length;
    }
}
""",
r"""
var t = K("Vorstellung");
Feld(t, "plaetze", typeof(bool[]));
Eig(t, "Film", typeof(string), false);
Ktor(t, typeof(string), typeof(int));
M(t, "Buchen", typeof(bool), typeof(int));
M(t, "FreiePlaetze", typeof(int));
M(t, "AuslastungProzent", typeof(double));
var v = Neu(t, "Hermann der Cherusker", 4);
Gleich(4, Ruf(v, "FreiePlaetze"), "FreiePlaetze einer neuen Vorstellung mit 4 Plätzen");
Gleich(0.0, Ruf(v, "AuslastungProzent"), "AuslastungProzent einer neuen Vorstellung");
Gleich(true, Ruf(v, "Buchen", 2), "Buchen(2)");
Gleich(false, Ruf(v, "Buchen", 2), "noch einmal Buchen(2)");
Gleich(true, (bool)Element(LiesFeld(v, "plaetze"), 1), "Eintrag für Platz 2 im Array nach Buchen(2)");
Gleich(false, Ruf(v, "Buchen", 0), "Buchen(0)");
Gleich(false, Ruf(v, "Buchen", 5), "Buchen(5) bei 4 Plätzen");
Gleich(3, Ruf(v, "FreiePlaetze"), "FreiePlaetze nach einer Buchung");
Gleich(25.0, Ruf(v, "AuslastungProzent"), "AuslastungProzent bei 1 von 4 Plätzen");
Gleich(true, Ruf(v, "Buchen", 4), "Buchen(4)");
Gleich(true, Ruf(v, "Buchen", 1), "Buchen(1)");
Gleich(75.0, Ruf(v, "AuslastungProzent"), "AuslastungProzent bei 3 von 4 Plätzen");
var w = Neu(t, "Kurzfilm", 3);
Ruf(w, "Buchen", 3);
Gleich(100.0 / 3, Ruf(w, "AuslastungProzent"), "AuslastungProzent bei 1 von 3 Plätzen");
""",
[r"""
public class Vorstellung
{
    private bool[] plaetze;
    public string Film { get; private set; }
    public Vorstellung(string film, int anzahlPlaetze) { Film = film; plaetze = new bool[anzahlPlaetze]; }
    public bool Buchen(int platz)
    {
        if (platz < 1 || platz > plaetze.Length || plaetze[platz - 1]) return false;
        plaetze[platz - 1] = true;
        return true;
    }
    public int FreiePlaetze()
    {
        int frei = 0;
        foreach (bool g in plaetze) if (!g) frei++;
        return frei;
    }
    public double AuslastungProzent()
    {
        int gebucht = plaetze.Length - FreiePlaetze();
        return 100 * gebucht / plaetze.Length;
    }
}
"""],
"Achte bei der Platznummer auf den Unterschied zwischen Nummer und Position im Array. Bei der Prozentrechnung zählt jede Nachkommastelle.",
start=r"""
// Hier oben kannst du die Klasse ausprobieren. Die Prüfung beachtet diesen Teil nicht.
var v = new Vorstellung("Hermann der Cherusker", 4);
Console.WriteLine(v.Film);
""" + VORSTELLUNG_KOPF + r"""
    // Hier fehlen Buchen, FreiePlaetze und AuslastungProzent.
}
""")

aufgabe("pf05", "Mediathek mit Leihfristen", "Abstrakte Klasse und DateTime",
r"""
**Situation:** Die Stadtbibliothek verleiht Bücher für 28 Tage und DVDs für 7 Tage. Wer zu spät zurückgibt, zahlt 0,50 € je Tag.

**Auftrag:** Setze die Diagramme um. `Medium` ist abstrakt, `Buch` und `Dvd` erben davon.

""" + uml("Medium", ["+ Titel: string «Eigenschaft, von außen nur lesen»"], ["# Medium(titel: string)", "+ LeihfristTage(): int «abstrakt»"], stereotyp="abstrakt", legende=False) + r"""

""" + uml("Buch", [], ["+ Buch(titel: string)", "+ LeihfristTage(): int"], legende=False) + r"""

""" + uml("Dvd", [], ["+ Dvd(titel: string)", "+ LeihfristTage(): int"], legende=False) + r"""

""" + uml("Ausleihe", ["+ Medium: Medium «Eigenschaft, von außen nur lesen»", "+ Beginn: DateTime «Eigenschaft, von außen nur lesen»", "+ Rueckgabe: DateTime «Eigenschaft, nur lesen»"], ["+ Ausleihe(medium: Medium, beginn: DateTime)", "+ TageUeberfaellig(heute: DateTime): int", "+ Gebuehr(heute: DateTime): decimal"]) + r"""

- `Rueckgabe` ist das Datum des Beginns plus die Leihfrist des Mediums.
- `TageUeberfaellig` zählt die ganzen Tage nach dem Rückgabedatum, an oder vor dem Rückgabedatum ist das Ergebnis 0.
- `Gebuehr` ist 0,50 € je überfälligem Tag.
""",
r"""
var a = new Ausleihe(new Dvd("Teutoburger Wald"), new DateTime(2026, 3, 2));
Console.WriteLine($"Rückgabe bis {a.Rueckgabe:dd.MM.yyyy}, Gebühr am 12.03.: {a.Gebuehr(new DateTime(2026, 3, 12))} €");

public abstract class Medium
{
    public string Titel { get; private set; }

    protected Medium(string titel)
    {
        Titel = titel;
    }

    public abstract int LeihfristTage();
}

public class Buch : Medium
{
    public Buch(string titel) : base(titel) { }

    public override int LeihfristTage() { return 28; }
}

public class Dvd : Medium
{
    public Dvd(string titel) : base(titel) { }

    public override int LeihfristTage() { return 7; }
}

public class Ausleihe
{
    public Medium Medium { get; private set; }
    public DateTime Beginn { get; private set; }

    public DateTime Rueckgabe
    {
        get { return Beginn.AddDays(Medium.LeihfristTage()); }
    }

    public Ausleihe(Medium medium, DateTime beginn)
    {
        Medium = medium;
        Beginn = beginn;
    }

    public int TageUeberfaellig(DateTime heute)
    {
        int tage = (heute.Date - Rueckgabe.Date).Days;
        return tage > 0 ? tage : 0;
    }

    public decimal Gebuehr(DateTime heute)
    {
        return TageUeberfaellig(heute) * 0.50m;
    }
}
""",
r"""
var tm = K("Medium");
Abstrakt(tm);
Eig(tm, "Titel", typeof(string), false);
Ktor(tm, typeof(string));
AbstraktM(M(tm, "LeihfristTage", typeof(int)));
var tb = K("Buch");
var td = K("Dvd");
Erbt(tb, tm);
Erbt(td, tm);
Ktor(tb, typeof(string));
Ktor(td, typeof(string));
var ta = K("Ausleihe");
Eig(ta, "Medium", tm, false);
Eig(ta, "Beginn", typeof(System.DateTime), false);
Eig(ta, "Rueckgabe", typeof(System.DateTime), null);
Ktor(ta, tm, typeof(System.DateTime));
M(ta, "TageUeberfaellig", typeof(int), typeof(System.DateTime));
M(ta, "Gebuehr", typeof(decimal), typeof(System.DateTime));
var buch = Neu(tb, "Lippische Sagen");
Gleich("Lippische Sagen", Lies(buch, "Titel"), "Titel des Buches");
Gleich(28, RufAls(tm, buch, "LeihfristTage"), "LeihfristTage eines Buches");
var dvd = Neu(td, "Teutoburger Wald");
Gleich(7, RufAls(tm, dvd, "LeihfristTage"), "LeihfristTage einer DVD");
var start = new System.DateTime(2026, 3, 2);
var a = Neu(ta, dvd, start);
Gleich(new System.DateTime(2026, 3, 9), Lies(a, "Rueckgabe"), "Rueckgabe einer DVD, ausgeliehen am 02.03.2026");
Gleich(0, Ruf(a, "TageUeberfaellig", new System.DateTime(2026, 3, 9)), "TageUeberfaellig am Rückgabetag");
Gleich(0, Ruf(a, "TageUeberfaellig", new System.DateTime(2026, 3, 5)), "TageUeberfaellig vor dem Rückgabetag");
Gleich(3, Ruf(a, "TageUeberfaellig", new System.DateTime(2026, 3, 12)), "TageUeberfaellig am 12.03.2026");
Gleich(1.50m, Ruf(a, "Gebuehr", new System.DateTime(2026, 3, 12)), "Gebuehr am 12.03.2026");
Gleich(0m, Ruf(a, "Gebuehr", new System.DateTime(2026, 3, 3)), "Gebuehr am 03.03.2026");
var b = Neu(ta, buch, new System.DateTime(2026, 2, 10));
Gleich(new System.DateTime(2026, 3, 10), Lies(b, "Rueckgabe"), "Rueckgabe eines Buches, ausgeliehen am 10.02.2026");
Gleich(5.00m, Ruf(b, "Gebuehr", new System.DateTime(2026, 3, 20)), "Gebuehr für das Buch am 20.03.2026");
""",
[r"""
public abstract class Medium
{
    public string Titel { get; private set; }
    protected Medium(string titel) { Titel = titel; }
    public abstract int LeihfristTage();
}
public class Buch : Medium { public Buch(string titel) : base(titel) { } public override int LeihfristTage() { return 28; } }
public class Dvd : Medium { public Dvd(string titel) : base(titel) { } public override int LeihfristTage() { return 7; } }
public class Ausleihe
{
    public Medium Medium { get; private set; }
    public DateTime Beginn { get; private set; }
    public DateTime Rueckgabe { get { return Beginn.AddDays(Medium.LeihfristTage()); } }
    public Ausleihe(Medium medium, DateTime beginn) { Medium = medium; Beginn = beginn; }
    public int TageUeberfaellig(DateTime heute) { return (heute - Rueckgabe).Days; }
    public decimal Gebuehr(DateTime heute) { return TageUeberfaellig(heute) * 0.50m; }
}
"""],
"Ein Datum lässt sich um Tage weiterschieben, und zwei Daten voneinander abgezogen ergeben eine Zeitspanne mit einer Zahl von Tagen.")

aufgabe("pf06", "Rabatte an der Kasse", "Interface und Polymorphie",
r"""
**Situation:** Die Kasse im Elektronikmarkt kennt verschiedene Rabattarten. Neue Arten sollen später dazukommen, ohne die Kasse zu ändern.

**Auftrag:** Setze die Diagramme um.

""" + uml("IRabatt", [], ["+ Abzug(betrag: decimal): decimal"], stereotyp="interface", legende=False) + r"""

""" + uml("Prozentrabatt", ["+ Prozent: decimal «Eigenschaft, von außen nur lesen»"], ["+ Prozentrabatt(prozent: decimal)", "+ Abzug(betrag: decimal): decimal"], legende=False) + r"""

""" + uml("Festbetragrabatt", ["+ Betrag: decimal «Eigenschaft, von außen nur lesen»"], ["+ Festbetragrabatt(betrag: decimal)", "+ Abzug(betrag: decimal): decimal"], legende=False) + r"""

""" + uml("Kasse", [], ["+ Endpreis(betrag: decimal, rabatt: IRabatt): decimal"]) + r"""

- `Prozentrabatt` zieht den Prozentsatz vom Betrag ab, kaufmännisch auf zwei Nachkommastellen gerundet.
- `Festbetragrabatt` zieht den festen Betrag ab, aber nie mehr als den Betrag selbst.
- `Endpreis` ist der Betrag minus Abzug. Wird statt eines Rabatts `null` übergeben, bleibt der Betrag unverändert.
""",
r"""
var kasse = new Kasse();
Console.WriteLine(kasse.Endpreis(199.99m, new Prozentrabatt(10)));

public interface IRabatt
{
    decimal Abzug(decimal betrag);
}

public class Prozentrabatt : IRabatt
{
    public decimal Prozent { get; private set; }

    public Prozentrabatt(decimal prozent)
    {
        Prozent = prozent;
    }

    public decimal Abzug(decimal betrag)
    {
        return Math.Round(betrag * Prozent / 100, 2, MidpointRounding.AwayFromZero);
    }
}

public class Festbetragrabatt : IRabatt
{
    public decimal Betrag { get; private set; }

    public Festbetragrabatt(decimal betrag)
    {
        Betrag = betrag;
    }

    public decimal Abzug(decimal betrag)
    {
        return Math.Min(Betrag, betrag);
    }
}

public class Kasse
{
    public decimal Endpreis(decimal betrag, IRabatt rabatt)
    {
        if (rabatt == null)
            return betrag;
        return betrag - rabatt.Abzug(betrag);
    }
}
""",
r"""
var ti = I("IRabatt");
M(ti, "Abzug", typeof(decimal), typeof(decimal));
var tp = K("Prozentrabatt");
var tf = K("Festbetragrabatt");
Impl(tp, ti);
Impl(tf, ti);
Eig(tp, "Prozent", typeof(decimal), false);
Eig(tf, "Betrag", typeof(decimal), false);
Ktor(tp, typeof(decimal));
Ktor(tf, typeof(decimal));
var tk = K("Kasse");
M(tk, "Endpreis", typeof(decimal), typeof(decimal), ti);
var p = Neu(tp, 10m);
var f = Neu(tf, 25m);
Gleich(20.00m, RufAls(ti, p, "Abzug", 199.99m), "Abzug von 10 % bei 199,99 €");
Gleich(25m, RufAls(ti, f, "Abzug", 100m), "Abzug von 25 € bei 100 €");
Gleich(19.90m, RufAls(ti, f, "Abzug", 19.90m), "Abzug von 25 € bei 19,90 €");
var k = Neu(tk);
Gleich(179.99m, Ruf(k, "Endpreis", 199.99m, p), "Endpreis bei 199,99 € und 10 %");
Gleich(75m, Ruf(k, "Endpreis", 100m, f), "Endpreis bei 100 € und 25 € Rabatt");
Gleich(0m, Ruf(k, "Endpreis", 19.90m, f), "Endpreis bei 19,90 € und 25 € Rabatt");
Gleich(49.95m, Ruf(k, "Endpreis", 49.95m, null), "Endpreis ohne Rabatt");
Gleich(0.03m, RufAls(ti, Neu(tp, 5m), "Abzug", 0.5m), "Abzug von 5 % bei 0,50 €");
""",
[r"""
public interface IRabatt { decimal Abzug(decimal betrag); }
public class Prozentrabatt : IRabatt
{
    public decimal Prozent { get; private set; }
    public Prozentrabatt(decimal prozent) { Prozent = prozent; }
    public decimal Abzug(decimal betrag) { return Math.Round(betrag * Prozent / 100, 2, MidpointRounding.AwayFromZero); }
}
public class Festbetragrabatt : IRabatt
{
    public decimal Betrag { get; private set; }
    public Festbetragrabatt(decimal betrag) { Betrag = betrag; }
    public decimal Abzug(decimal betrag) { return Betrag; }
}
public class Kasse
{
    public decimal Endpreis(decimal betrag, IRabatt rabatt) { return betrag - rabatt.Abzug(betrag); }
}
"""],
"Die Kasse kennt nur das Interface. Denk auch an den Fall, dass gar kein Rabatt übergeben wird.")

aufgabe("pf07", "Supportticket mit Status", "Enum und Zustände",
r"""
**Situation:** Im IT-Support durchläuft jedes Ticket feste Zustände. Nicht jeder Wechsel ist erlaubt.

**Auftrag:** Setze das Aufzählungsdiagramm und das Klassendiagramm um.

""" + uml("Ticketstatus", ["Offen", "InBearbeitung", "Geschlossen"], stereotyp="enum", legende=False) + r"""

""" + uml("Supportticket", ["+ Titel: string «Eigenschaft, von außen nur lesen»", "+ Status: Ticketstatus «Eigenschaft, von außen nur lesen»"], ["+ Supportticket(titel: string)", "+ Bearbeiten(): void", "+ Schliessen(): void", "+ Wiedereroeffnen(): void"]) + r"""

| Methode | erlaubt bei Status | neuer Status |
|---|---|---|
| `Bearbeiten` | Offen | InBearbeitung |
| `Schliessen` | InBearbeitung | Geschlossen |
| `Wiedereroeffnen` | Geschlossen | Offen |

- Ein neues Ticket ist offen.
- Ein nicht erlaubter Wechsel löst eine `InvalidOperationException` aus, der Status bleibt dann unverändert.
""",
r"""
var t = new Supportticket("Drucker druckt nicht");
t.Bearbeiten();
Console.WriteLine(t.Status);

public enum Ticketstatus
{
    Offen,
    InBearbeitung,
    Geschlossen
}

public class Supportticket
{
    public string Titel { get; private set; }
    public Ticketstatus Status { get; private set; }

    public Supportticket(string titel)
    {
        Titel = titel;
        Status = Ticketstatus.Offen;
    }

    private void Wechseln(Ticketstatus von, Ticketstatus nach)
    {
        if (Status != von)
            throw new InvalidOperationException($"Das geht nur, wenn das Ticket {von} ist.");
        Status = nach;
    }

    public void Bearbeiten() { Wechseln(Ticketstatus.Offen, Ticketstatus.InBearbeitung); }
    public void Schliessen() { Wechseln(Ticketstatus.InBearbeitung, Ticketstatus.Geschlossen); }
    public void Wiedereroeffnen() { Wechseln(Ticketstatus.Geschlossen, Ticketstatus.Offen); }
}
""",
r"""
var te = En("Ticketstatus", "Offen", "InBearbeitung", "Geschlossen");
var t = K("Supportticket");
Eig(t, "Titel", typeof(string), false);
Eig(t, "Status", te, false);
Ktor(t, typeof(string));
M(t, "Bearbeiten", null);
M(t, "Schliessen", null);
M(t, "Wiedereroeffnen", null);
var offen = EnWert(te, "Offen");
var inB = EnWert(te, "InBearbeitung");
var zu = EnWert(te, "Geschlossen");
var k = Neu(t, "Drucker druckt nicht");
Gleich(offen, Lies(k, "Status"), "Status eines neuen Tickets");
Wirft(() => Ruf(k, "Schliessen"), "Schliessen() bei einem offenen Ticket soll einen Fehler auslösen.");
Gleich(offen, Lies(k, "Status"), "Status nach dem abgelehnten Schliessen()");
Wirft(() => Ruf(k, "Wiedereroeffnen"), "Wiedereroeffnen() bei einem offenen Ticket soll einen Fehler auslösen.");
Ruf(k, "Bearbeiten");
Gleich(inB, Lies(k, "Status"), "Status nach Bearbeiten()");
Wirft(() => Ruf(k, "Bearbeiten"), "Bearbeiten() bei einem Ticket in Bearbeitung soll einen Fehler auslösen.");
Ruf(k, "Schliessen");
Gleich(zu, Lies(k, "Status"), "Status nach Schliessen()");
Wirft(() => Ruf(k, "Bearbeiten"), "Bearbeiten() bei einem geschlossenen Ticket soll einen Fehler auslösen.");
Gleich(zu, Lies(k, "Status"), "Status nach dem abgelehnten Bearbeiten()");
Ruf(k, "Wiedereroeffnen");
Gleich(offen, Lies(k, "Status"), "Status nach Wiedereroeffnen()");
""",
[r"""
public enum Ticketstatus { Offen, InBearbeitung, Geschlossen }
public class Supportticket
{
    public string Titel { get; private set; }
    public Ticketstatus Status { get; private set; }
    public Supportticket(string titel) { Titel = titel; }
    public void Bearbeiten() { Status = Ticketstatus.InBearbeitung; }
    public void Schliessen() { if (Status != Ticketstatus.InBearbeitung) throw new InvalidOperationException(); Status = Ticketstatus.Geschlossen; }
    public void Wiedereroeffnen() { if (Status != Ticketstatus.Geschlossen) throw new InvalidOperationException(); Status = Ticketstatus.Offen; }
}
"""],
"Jede der drei Methoden prüft zuerst, ob der aktuelle Status passt, und ändert ihn erst danach.")

aufgabe("pf08", "Rechnungsnummern je Jahr", "Klassenattribute",
r"""
**Situation:** Die Buchhaltung braucht fortlaufende Rechnungsnummern. Jedes Jahr beginnt die Zählung wieder bei 1.

**Auftrag:** Setze das Diagramm um. Unterstrichene Elemente sind im Diagramm hier mit «Klassenattribut» und «Klassenmethode» markiert. Sie gehören zur Klasse und nicht zu einzelnen Objekten. Von `Nummernkreis` sollen sich keine Objekte erzeugen lassen.

""" + uml("Nummernkreis", ["- jahr: int «Klassenattribut»", "- zaehler: int «Klassenattribut»"], ["+ Naechste(jahr: int): string «Klassenmethode»"]) + r"""

- `Naechste` liefert die nächste Nummer im Format `RE-2026-0001`, also Jahr und vierstelliger Zähler mit führenden Nullen.
- Wechselt das übergebene Jahr gegenüber dem letzten Aufruf, beginnt der Zähler wieder bei 1.
""",
r"""
Console.WriteLine(Nummernkreis.Naechste(2026));
Console.WriteLine(Nummernkreis.Naechste(2026));

public static class Nummernkreis
{
    private static int jahr;
    private static int zaehler;

    public static string Naechste(int jahr)
    {
        if (jahr != Nummernkreis.jahr)
        {
            Nummernkreis.jahr = jahr;
            zaehler = 0;
        }
        zaehler++;
        return $"RE-{jahr}-{zaehler:D4}";
    }
}
""",
r"""
var t = K("Nummernkreis");
Statisch(t);
Feld(t, "jahr", typeof(int), true, true);
Feld(t, "zaehler", typeof(int), true, true);
MS(t, "Naechste", typeof(string), typeof(int));
Gleich("RE-2026-0001", RufS(t, "Naechste", 2026), "erster Aufruf von Naechste(2026)");
Gleich("RE-2026-0002", RufS(t, "Naechste", 2026), "zweiter Aufruf von Naechste(2026)");
for (int i = 0; i < 9; i++) RufS(t, "Naechste", 2026);
Gleich("RE-2026-0012", RufS(t, "Naechste", 2026), "zwölfter Aufruf von Naechste(2026)");
Gleich("RE-2027-0001", RufS(t, "Naechste", 2027), "erster Aufruf von Naechste(2027)");
Gleich("RE-2027-0002", RufS(t, "Naechste", 2027), "zweiter Aufruf von Naechste(2027)");
""",
[r"""
public static class Nummernkreis
{
    private static int jahr;
    private static int zaehler;
    public static string Naechste(int jahr)
    {
        Nummernkreis.jahr = jahr;
        zaehler++;
        return $"RE-{jahr}-{zaehler:D4}";
    }
}
""", r"""
public static class Nummernkreis
{
    private static int jahr;
    private static int zaehler;
    public static string Naechste(int jahr)
    {
        if (jahr != Nummernkreis.jahr) { Nummernkreis.jahr = jahr; zaehler = 0; }
        zaehler++;
        return $"RE-{jahr}-{zaehler}";
    }
}
"""],
"Die Klasse muss sich das Jahr des letzten Aufrufs merken, um einen Wechsel zu erkennen. Für führende Nullen gibt es ein Zahlenformat.")

aufgabe("pf09", "Staffelpreis nach Pseudocode", "Pseudocode umsetzen",
r"""
**Situation:** Der Großhandel gewährt Mengenrabatt. Die Fachabteilung hat die Regel als Pseudocode aufgeschrieben.

**Auftrag:** Setze das Diagramm um. `Preisrechner` ist eine Klasse, von der sich keine Objekte erzeugen lassen. Die Methode folgt dem Pseudocode.

""" + uml("Preisrechner", [], ["+ Staffelpreis(menge: int, einzelpreis: decimal): decimal «Klassenmethode»"]) + r"""

```text
FUNKTION Staffelpreis(menge, einzelpreis)
    WENN menge < 1 DANN
        Fehler auslösen (ArgumentException)
    ENDE WENN
    summe ← menge · einzelpreis
    WENN menge ≥ 100 DANN
        summe ← summe · 0,90
    SONST WENN menge ≥ 50 DANN
        summe ← summe · 0,95
    ENDE WENN
    Ergebnis: summe kaufmännisch auf 2 Nachkommastellen gerundet
ENDE FUNKTION
```
""",
r"""
Console.WriteLine(Preisrechner.Staffelpreis(120, 2.49m));

public static class Preisrechner
{
    public static decimal Staffelpreis(int menge, decimal einzelpreis)
    {
        if (menge < 1)
            throw new ArgumentException("Die Menge muss mindestens 1 sein.");
        decimal summe = menge * einzelpreis;
        if (menge >= 100)
            summe = summe * 0.90m;
        else if (menge >= 50)
            summe = summe * 0.95m;
        return Math.Round(summe, 2, MidpointRounding.AwayFromZero);
    }
}
""",
r"""
var t = K("Preisrechner");
Statisch(t);
MS(t, "Staffelpreis", typeof(decimal), typeof(int), typeof(decimal));
Gleich(24.90m, RufS(t, "Staffelpreis", 10, 2.49m), "Staffelpreis(10, 2,49)");
Gleich(122.01m, RufS(t, "Staffelpreis", 49, 2.49m), "Staffelpreis(49, 2,49)");
Gleich(118.28m, RufS(t, "Staffelpreis", 50, 2.49m), "Staffelpreis(50, 2,49)");
Gleich(234.18m, RufS(t, "Staffelpreis", 99, 2.49m), "Staffelpreis(99, 2,49)");
Gleich(224.10m, RufS(t, "Staffelpreis", 100, 2.49m), "Staffelpreis(100, 2,49)");
Gleich(0.05m, RufS(t, "Staffelpreis", 1, 0.045m), "Staffelpreis(1, 0,045)");
Wirft(() => RufS(t, "Staffelpreis", 0, 2.49m), "Die Menge 0 soll einen Fehler auslösen.");
""",
[r"""
public static class Preisrechner
{
    public static decimal Staffelpreis(int menge, decimal einzelpreis)
    {
        if (menge < 1) throw new ArgumentException("ungültig");
        decimal summe = menge * einzelpreis;
        if (menge >= 50) summe = summe * 0.95m;
        else if (menge >= 100) summe = summe * 0.90m;
        return Math.Round(summe, 2, MidpointRounding.AwayFromZero);
    }
}
""", r"""
public static class Preisrechner
{
    public static decimal Staffelpreis(int menge, decimal einzelpreis)
    {
        decimal summe = menge * einzelpreis;
        if (menge >= 100) summe = summe * 0.90m;
        else if (menge > 50) summe = summe * 0.95m;
        return Math.Round(summe, 2, MidpointRounding.AwayFromZero);
    }
}
"""],
"Übersetze den Pseudocode Zeile für Zeile. Die Reihenfolge der Bedingungen ist wichtig.")

aufgabe("pf10", "Netzplaner", "Klassenmethoden",
r"""
**Situation:** Für die Netzplanung im Ausbildungsbetrieb soll ein kleines Werkzeug zu einem Präfix die Subnetzmaske und die Zahl nutzbarer Hosts liefern.

**Auftrag:** Setze das Diagramm um. Von `Netzplaner` sollen sich keine Objekte erzeugen lassen.

""" + uml("Netzplaner", [], ["+ Hosts(praefix: int): long «Klassenmethode»", "+ Subnetzmaske(praefix: int): string «Klassenmethode»"]) + r"""

| Präfix | `Hosts` | `Subnetzmaske` |
|---|---|---|
| 24 | 254 | 255.255.255.0 |
| 26 | 62 | 255.255.255.192 |
| 20 | 4094 | 255.255.240.0 |
| 8 | 16777214 | 255.0.0.0 |

- Die Zahl der Hosts ist 2 hoch (32 minus Präfix), davon zwei abgezogen für Netz- und Broadcastadresse.
- Erlaubt sind Präfixe von 8 bis 30. Bei anderen Werten lösen beide Methoden eine `ArgumentException` aus.
""",
r"""
Console.WriteLine($"/26: {Netzplaner.Subnetzmaske(26)}, {Netzplaner.Hosts(26)} Hosts");

public static class Netzplaner
{
    private static void Pruefen(int praefix)
    {
        if (praefix < 8 || praefix > 30)
            throw new ArgumentException("Erlaubt sind Präfixe von 8 bis 30.");
    }

    public static long Hosts(int praefix)
    {
        Pruefen(praefix);
        return (1L << (32 - praefix)) - 2;
    }

    public static string Subnetzmaske(int praefix)
    {
        Pruefen(praefix);
        uint maske = uint.MaxValue << (32 - praefix);
        return $"{maske >> 24}.{(maske >> 16) & 255}.{(maske >> 8) & 255}.{maske & 255}";
    }
}
""",
r"""
var t = K("Netzplaner");
Statisch(t);
MS(t, "Hosts", typeof(long), typeof(int));
MS(t, "Subnetzmaske", typeof(string), typeof(int));
Gleich(254L, RufS(t, "Hosts", 24), "Hosts(24)");
Gleich(62L, RufS(t, "Hosts", 26), "Hosts(26)");
Gleich(2L, RufS(t, "Hosts", 30), "Hosts(30)");
Gleich(16777214L, RufS(t, "Hosts", 8), "Hosts(8)");
Gleich("255.255.255.0", RufS(t, "Subnetzmaske", 24), "Subnetzmaske(24)");
Gleich("255.255.255.192", RufS(t, "Subnetzmaske", 26), "Subnetzmaske(26)");
Gleich("255.255.240.0", RufS(t, "Subnetzmaske", 20), "Subnetzmaske(20)");
Gleich("255.0.0.0", RufS(t, "Subnetzmaske", 8), "Subnetzmaske(8)");
Gleich("255.255.255.252", RufS(t, "Subnetzmaske", 30), "Subnetzmaske(30)");
Gleich("255.255.128.0", RufS(t, "Subnetzmaske", 17), "Subnetzmaske(17)");
Wirft(() => RufS(t, "Hosts", 31), "Hosts(31) soll einen Fehler auslösen.");
Wirft(() => RufS(t, "Hosts", 7), "Hosts(7) soll einen Fehler auslösen.");
Wirft(() => RufS(t, "Subnetzmaske", 32), "Subnetzmaske(32) soll einen Fehler auslösen.");
""",
[r"""
public static class Netzplaner
{
    public static long Hosts(int praefix)
    {
        if (praefix < 8 || praefix > 30) throw new ArgumentException("ungültig");
        return (1L << (32 - praefix));
    }
    public static string Subnetzmaske(int praefix)
    {
        if (praefix < 8 || praefix > 30) throw new ArgumentException("ungültig");
        uint maske = uint.MaxValue << (32 - praefix);
        return $"{maske >> 24}.{(maske >> 16) & 255}.{(maske >> 8) & 255}.{maske & 255}";
    }
}
"""],
"Die Maske besteht aus so vielen Einsen, wie das Präfix angibt. Teile sie in vier Gruppen zu je acht Bit auf.")

LAGER_START = r"""
// Hier oben kannst du die Klassen ausprobieren. Die Prüfung beachtet diesen Teil nicht.
var lager = new Lager();
lager.Einlagern("Patchkabel", 20);
lager.Einlagern("Patchkabel", 5);
Console.WriteLine(lager.Bestand("Patchkabel"));

public class Lagerartikel
{
    public string Name { get; private set; }
    public int Bestand { get; set; }

    public Lagerartikel(string name, int bestand)
    {
        Name = name;
        Bestand = bestand;
    }
}

public class Lager
{
    private List<Lagerartikel> artikel;

    public void Einlagern(string name, int menge)
    {
        artikel.Add(new Lagerartikel(name, menge));
    }

    public bool Auslagern(string name, int menge)
    {
        foreach (var a in artikel)
        {
            if (a.Name == name)
            {
                a.Bestand -= menge;
                return true;
            }
        }
        return false;
    }

    public int Bestand(string name)
    {
        foreach (var a in artikel)
        {
            if (a.Name == name)
                return a.Bestand;
        }
        return -1;
    }
}
"""

aufgabe("pf11", "Fehler in der Lagerverwaltung", "Fehler finden",
r"""
**Situation:** Die Lagerverwaltung des Systemhauses stürzt ab und zählt falsch. Der Code im Editor lässt sich übersetzen, weicht aber an vier Stellen von der Vorgabe ab.

**Auftrag:** Finde und korrigiere die vier Fehler.

""" + uml("Lagerartikel", ["+ Name: string «Eigenschaft, von außen nur lesen»", "+ Bestand: int"], ["+ Lagerartikel(name: string, bestand: int)"], legende=False) + r"""

""" + uml("Lager", ["- artikel: List<Lagerartikel>"], ["+ Einlagern(name: string, menge: int): void", "+ Auslagern(name: string, menge: int): bool", "+ Bestand(name: string): int"]) + r"""

- Jeder Artikelname kommt im Lager höchstens einmal vor. Wird ein vorhandener Artikel eingelagert, erhöht sich sein Bestand.
- `Auslagern` verringert den Bestand und liefert `true`. Ist der Artikel unbekannt oder reicht der Bestand nicht, ändert sich nichts und das Ergebnis ist `false`.
- `Bestand` liefert für unbekannte Artikel 0.
""",
r"""
var lager = new Lager();
lager.Einlagern("Patchkabel", 20);
lager.Einlagern("Patchkabel", 5);
Console.WriteLine(lager.Bestand("Patchkabel"));

public class Lagerartikel
{
    public string Name { get; private set; }
    public int Bestand { get; set; }

    public Lagerartikel(string name, int bestand)
    {
        Name = name;
        Bestand = bestand;
    }
}

public class Lager
{
    private List<Lagerartikel> artikel = new List<Lagerartikel>();

    private Lagerartikel Suchen(string name)
    {
        foreach (var a in artikel)
            if (a.Name == name)
                return a;
        return null;
    }

    public void Einlagern(string name, int menge)
    {
        var a = Suchen(name);
        if (a == null)
            artikel.Add(new Lagerartikel(name, menge));
        else
            a.Bestand += menge;
    }

    public bool Auslagern(string name, int menge)
    {
        var a = Suchen(name);
        if (a == null || a.Bestand < menge)
            return false;
        a.Bestand -= menge;
        return true;
    }

    public int Bestand(string name)
    {
        var a = Suchen(name);
        return a == null ? 0 : a.Bestand;
    }
}
""",
r"""
var ta = K("Lagerartikel");
Eig(ta, "Name", typeof(string), false);
Eig(ta, "Bestand", typeof(int));
Ktor(ta, typeof(string), typeof(int));
var tl = K("Lager");
Feld(tl, "artikel", ListeVon(ta));
M(tl, "Einlagern", null, typeof(string), typeof(int));
M(tl, "Auslagern", typeof(bool), typeof(string), typeof(int));
M(tl, "Bestand", typeof(int), typeof(string));
var l = Neu(tl);
Gleich(0, Ruf(l, "Bestand", "Switch"), "Bestand eines unbekannten Artikels");
Ruf(l, "Einlagern", "Patchkabel", 20);
Ruf(l, "Einlagern", "Patchkabel", 5);
Ruf(l, "Einlagern", "Switch", 2);
Gleich(2, Anzahl(LiesFeld(l, "artikel")), "Zahl der Einträge in der Liste nach dreimal Einlagern von zwei Artikeln");
Gleich(25, Ruf(l, "Bestand", "Patchkabel"), "Bestand an Patchkabeln nach 20 und 5");
Gleich(true, Ruf(l, "Auslagern", "Patchkabel", 25), "Auslagern von 25 Patchkabeln bei 25 im Lager");
Gleich(0, Ruf(l, "Bestand", "Patchkabel"), "Bestand danach");
Gleich(false, Ruf(l, "Auslagern", "Switch", 3), "Auslagern von 3 Switches bei 2 im Lager");
Gleich(2, Ruf(l, "Bestand", "Switch"), "Bestand an Switches nach dem abgelehnten Auslagern");
Gleich(false, Ruf(l, "Auslagern", "Router", 1), "Auslagern eines unbekannten Artikels");
""",
[r"""
public class Lagerartikel
{
    public string Name { get; private set; }
    public int Bestand { get; set; }
    public Lagerartikel(string name, int bestand) { Name = name; Bestand = bestand; }
}

public class Lager
{
    private List<Lagerartikel> artikel = new List<Lagerartikel>();
    public void Einlagern(string name, int menge)
    {
        foreach (var a in artikel) if (a.Name == name) { a.Bestand += menge; return; }
        artikel.Add(new Lagerartikel(name, menge));
    }
    public bool Auslagern(string name, int menge)
    {
        foreach (var a in artikel) if (a.Name == name) { a.Bestand -= menge; return true; }
        return false;
    }
    public int Bestand(string name)
    {
        foreach (var a in artikel) if (a.Name == name) return a.Bestand;
        return 0;
    }
}
"""],
"Prüfe, ob die Liste überhaupt existiert, und spiele jede Methode mit einem bekannten und einem unbekannten Artikel im Kopf durch.",
start=LAGER_START)

aufgabe("pf12", "Sportverein Detmold", "Gesamtaufgabe",
r"""
**Situation:** Ein Sportverein in Detmold verwaltet seine Mitglieder. Erwachsene zahlen 120 € im Jahr, Jugendliche 60 €. Ehrenmitglieder zahlen nichts.

**Auftrag:** Setze alle Diagramme um. `Jugendmitglied` und `Ehrenmitglied` erben von `Mitglied` und überschreiben den Jahresbeitrag.

""" + uml("Mitglied", ["+ Name: string «Eigenschaft, von außen nur lesen»"], ["+ Mitglied(name: string)", "+ Jahresbeitrag(): decimal «überschreibbar»"], legende=False) + r"""

""" + uml("Jugendmitglied", [], ["+ Jugendmitglied(name: string)", "+ Jahresbeitrag(): decimal «überschreibt»"], legende=False) + r"""

""" + uml("Ehrenmitglied", [], ["+ Ehrenmitglied(name: string)", "+ Jahresbeitrag(): decimal «überschreibt»"], legende=False) + r"""

""" + uml("Verein", ["- mitglieder: List<Mitglied>", "+ Anzahl: int «Eigenschaft, nur lesen»"], ["+ Aufnehmen(m: Mitglied): void", "+ Beitragssumme(): decimal", "+ Beitragsfrei(): List<string>"]) + r"""

- `Aufnehmen` nimmt ein Mitglied auf. Gibt es schon ein Mitglied mit demselben Namen, löst die Methode eine `InvalidOperationException` aus.
- `Beitragssumme` addiert die Jahresbeiträge aller Mitglieder.
- `Beitragsfrei` liefert die Namen aller Mitglieder, deren Jahresbeitrag 0 ist, in der Reihenfolge der Aufnahme.
""",
r"""
var verein = new Verein();
verein.Aufnehmen(new Mitglied("Kaya"));
verein.Aufnehmen(new Jugendmitglied("Ben"));
verein.Aufnehmen(new Ehrenmitglied("Ott"));
Console.WriteLine($"{verein.Anzahl} Mitglieder, {verein.Beitragssumme()} € im Jahr");

public class Mitglied
{
    public string Name { get; private set; }

    public Mitglied(string name)
    {
        Name = name;
    }

    public virtual decimal Jahresbeitrag()
    {
        return 120m;
    }
}

public class Jugendmitglied : Mitglied
{
    public Jugendmitglied(string name) : base(name) { }

    public override decimal Jahresbeitrag() { return 60m; }
}

public class Ehrenmitglied : Mitglied
{
    public Ehrenmitglied(string name) : base(name) { }

    public override decimal Jahresbeitrag() { return 0m; }
}

public class Verein
{
    private List<Mitglied> mitglieder = new List<Mitglied>();

    public int Anzahl
    {
        get { return mitglieder.Count; }
    }

    public void Aufnehmen(Mitglied m)
    {
        foreach (var vorhanden in mitglieder)
            if (vorhanden.Name == m.Name)
                throw new InvalidOperationException($"{m.Name} ist schon Mitglied.");
        mitglieder.Add(m);
    }

    public decimal Beitragssumme()
    {
        decimal summe = 0;
        foreach (var m in mitglieder)
            summe += m.Jahresbeitrag();
        return summe;
    }

    public List<string> Beitragsfrei()
    {
        var namen = new List<string>();
        foreach (var m in mitglieder)
            if (m.Jahresbeitrag() == 0)
                namen.Add(m.Name);
        return namen;
    }
}
""",
r"""
var tm = K("Mitglied");
Eig(tm, "Name", typeof(string), false);
Ktor(tm, typeof(string));
Virtuell(M(tm, "Jahresbeitrag", typeof(decimal)));
var tj = K("Jugendmitglied");
var te = K("Ehrenmitglied");
Erbt(tj, tm);
Erbt(te, tm);
Ktor(tj, typeof(string));
Ktor(te, typeof(string));
Ueberschreibt(tj, "Jahresbeitrag");
Ueberschreibt(te, "Jahresbeitrag");
var tv = K("Verein");
Feld(tv, "mitglieder", ListeVon(tm));
Eig(tv, "Anzahl", typeof(int), null);
M(tv, "Aufnehmen", null, tm);
M(tv, "Beitragssumme", typeof(decimal));
M(tv, "Beitragsfrei", typeof(System.Collections.Generic.List<string>));
Gleich(120m, Ruf(Neu(tm, "Kaya"), "Jahresbeitrag"), "Jahresbeitrag eines Mitglieds");
Gleich(60m, RufAls(tm, Neu(tj, "Ben"), "Jahresbeitrag"), "Jahresbeitrag eines Jugendmitglieds");
Gleich(0m, RufAls(tm, Neu(te, "Ott"), "Jahresbeitrag"), "Jahresbeitrag eines Ehrenmitglieds");
Gleich("Ben", Lies(Neu(tj, "Ben"), "Name"), "Name eines Jugendmitglieds");
var v = Neu(tv);
Gleich(0, Lies(v, "Anzahl"), "Anzahl in einem neuen Verein");
Ruf(v, "Aufnehmen", Neu(te, "Ott"));
Ruf(v, "Aufnehmen", Neu(tm, "Kaya"));
Ruf(v, "Aufnehmen", Neu(tj, "Ben"));
Ruf(v, "Aufnehmen", Neu(te, "Berg"));
Ruf(v, "Aufnehmen", Neu(tj, "Lina"));
Gleich(5, Lies(v, "Anzahl"), "Anzahl nach fünf Aufnahmen");
Wirft(() => Ruf(v, "Aufnehmen", Neu(tm, "Ben")), "Ein zweites Mitglied namens Ben soll einen Fehler auslösen.");
Gleich(5, Lies(v, "Anzahl"), "Anzahl nach der abgelehnten Aufnahme");
Gleich(240m, Ruf(v, "Beitragssumme"), "Beitragssumme für Ott, Kaya, Ben, Berg und Lina");
var frei = Ruf(v, "Beitragsfrei");
Gleich(2, Anzahl(frei), "Zahl der beitragsfreien Mitglieder");
Gleich("Ott", Element(frei, 0), "erstes beitragsfreies Mitglied");
Gleich("Berg", Element(frei, 1), "zweites beitragsfreies Mitglied");
""",
[r"""
public class Mitglied
{
    public string Name { get; private set; }
    public Mitglied(string name) { Name = name; }
    public virtual decimal Jahresbeitrag() { return 120m; }
}
public class Jugendmitglied : Mitglied { public Jugendmitglied(string name) : base(name) { } public override decimal Jahresbeitrag() { return 60m; } }
public class Ehrenmitglied : Mitglied { public Ehrenmitglied(string name) : base(name) { } public override decimal Jahresbeitrag() { return 0m; } }
public class Verein
{
    private List<Mitglied> mitglieder = new List<Mitglied>();
    public int Anzahl { get { return mitglieder.Count; } }
    public void Aufnehmen(Mitglied m) { mitglieder.Add(m); }
    public decimal Beitragssumme() { decimal s = 0; foreach (var m in mitglieder) s += m.Jahresbeitrag(); return s; }
    public List<string> Beitragsfrei()
    {
        var n = new List<string>();
        foreach (var m in mitglieder) if (m.Jahresbeitrag() == 0) n.Add(m.Name);
        return n;
    }
}
"""],
"Teile die Aufgabe auf: erst die drei Mitgliedsklassen, dann den Verein. Der Verein fragt jedes Mitglied selbst nach seinem Beitrag.")
