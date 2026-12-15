from basis import block, aufgabe, uml, START

block("methoden", "Methoden und Rückgabewerte",
      "Methoden mit Parametern und Rückgabe, Überladung und Rechnen mit den Daten eines Objekts.")

aufgabe("pb01", "Festplatte im Blick", "Rechnen mit Eigenschaften",
r"""
**Situation:** Das Monitoring der NetzWerk Detmold GmbH zeigt für jede Festplatte den freien Platz und die Belegung in Prozent.

**Auftrag:** Setze das Diagramm um.

""" + uml("Festplatte", ["+ KapazitaetGB: int", "+ BelegtGB: int"], ["+ FreiGB(): int", "+ ProzentBelegt(): double"]) + r"""

- `FreiGB` liefert den freien Speicher in GB.
- `ProzentBelegt` liefert die Belegung in Prozent mit Nachkommastellen, zum Beispiel 33,3 bei 333 von 1000 GB.
- Bei einer Kapazität von 0 liefert `ProzentBelegt` den Wert 0.
""",
r"""
var p = new Festplatte();
p.KapazitaetGB = 1000;
p.BelegtGB = 333;
Console.WriteLine($"{p.FreiGB()} GB frei, {p.ProzentBelegt()} % belegt");

public class Festplatte
{
    public int KapazitaetGB { get; set; }
    public int BelegtGB { get; set; }

    public int FreiGB()
    {
        return KapazitaetGB - BelegtGB;
    }

    public double ProzentBelegt()
    {
        if (KapazitaetGB == 0)
            return 0;
        return BelegtGB * 100.0 / KapazitaetGB;
    }
}
""",
r"""
var t = K("Festplatte");
Eig(t, "KapazitaetGB", typeof(int));
Eig(t, "BelegtGB", typeof(int));
M(t, "FreiGB", typeof(int));
M(t, "ProzentBelegt", typeof(double));
var p = Neu(t);
Setz(p, "KapazitaetGB", 1000); Setz(p, "BelegtGB", 333);
Gleich(667, Ruf(p, "FreiGB"), "FreiGB bei 333 von 1000 GB");
Gleich(33.3, System.Math.Round((double)Ruf(p, "ProzentBelegt"), 6), "ProzentBelegt bei 333 von 1000 GB");
Setz(p, "KapazitaetGB", 512); Setz(p, "BelegtGB", 128);
Gleich(25.0, Ruf(p, "ProzentBelegt"), "ProzentBelegt bei 128 von 512 GB");
Setz(p, "KapazitaetGB", 0); Setz(p, "BelegtGB", 0);
Gleich(0.0, Ruf(p, "ProzentBelegt"), "ProzentBelegt bei einer Kapazität von 0");
""",
[r"""
public class Festplatte
{
    public int KapazitaetGB { get; set; }
    public int BelegtGB { get; set; }
    public int FreiGB() { return KapazitaetGB - BelegtGB; }
    public double ProzentBelegt()
    {
        if (KapazitaetGB == 0) return 0;
        return BelegtGB * 100 / KapazitaetGB;
    }
}
"""],
"Teilt man zwei ganze Zahlen durcheinander, fallen die Nachkommastellen weg. Sorge dafür, dass mit Kommazahlen gerechnet wird.")

aufgabe("pb02", "Stromkosten des Servers", "Methode mit zwei Parametern",
r"""
**Situation:** Ein Kunde möchte wissen, was sein Server im Keller an Strom kostet.

**Auftrag:** Setze das Diagramm um.

""" + uml("Stromrechner", ["+ PreisProKwh: double"], ["+ Kosten(watt: double, stunden: double): double"]) + r"""

`Kosten` rechnet die Leistung in Watt über die Laufzeit in Stunden in Kilowattstunden um (1 kWh = 1000 Wattstunden) und liefert den Preis in Euro.

| PreisProKwh | Aufruf | Rückgabe |
|---|---|---|
| 0,32 | `Kosten(400, 24)` | 3,072 |
| 0,32 | `Kosten(60, 10)` | 0,192 |
""",
r"""
var rechner = new Stromrechner();
rechner.PreisProKwh = 0.32;
Console.WriteLine(rechner.Kosten(400, 24));

public class Stromrechner
{
    public double PreisProKwh { get; set; }

    public double Kosten(double watt, double stunden)
    {
        double kwh = watt * stunden / 1000;
        return kwh * PreisProKwh;
    }
}
""",
r"""
var t = K("Stromrechner");
Eig(t, "PreisProKwh", typeof(double));
M(t, "Kosten", typeof(double), typeof(double), typeof(double));
var r = Neu(t);
Setz(r, "PreisProKwh", 0.32);
Gleich(3.072, System.Math.Round((double)Ruf(r, "Kosten", 400.0, 24.0), 9), "Kosten(400, 24) bei 0,32 € pro kWh");
Gleich(0.192, System.Math.Round((double)Ruf(r, "Kosten", 60.0, 10.0), 9), "Kosten(60, 10) bei 0,32 € pro kWh");
Setz(r, "PreisProKwh", 0.5);
Gleich(12.0, System.Math.Round((double)Ruf(r, "Kosten", 1000.0, 24.0), 9), "Kosten(1000, 24) bei 0,50 € pro kWh");
""",
[r"""
public class Stromrechner
{
    public double PreisProKwh { get; set; }
    public double Kosten(double watt, double stunden)
    {
        return watt * stunden * PreisProKwh;
    }
}
""", r"""
public class Stromrechner
{
    public double PreisProKwh { get; set; }
    public double Kosten(double stunden, double watt, double preis)
    {
        return watt * stunden / 1000 * preis;
    }
}
"""],
"Rechne zuerst Watt mal Stunden, dann in Kilowattstunden um und zuletzt mit dem Preis mal.")

aufgabe("pb03", "Passwortregel", "Methode mit bool-Rückgabe",
r"""
**Situation:** Für ein Kundenportal prüfst du neue Passwörter, bevor sie gespeichert werden.

**Auftrag:** Setze das Diagramm um.

""" + uml("Passwortregel", ["+ MindestLaenge: int"], ["+ IstGueltig(passwort: string): bool"]) + r"""

Ein Passwort ist gültig, wenn es mindestens `MindestLaenge` Zeichen lang ist und mindestens eine Ziffer enthält. Ein leerer Text oder `null` ist nie gültig.

| MindestLaenge | Passwort | Ergebnis |
|---|---|---|
| 8 | Sommer2026 | true |
| 8 | Sommerwiese | false |
| 8 | Abc1 | false |
| 4 | Abc1 | true |
""",
r"""
var regel = new Passwortregel();
regel.MindestLaenge = 8;
Console.WriteLine(regel.IstGueltig("Sommer2026"));

public class Passwortregel
{
    public int MindestLaenge { get; set; }

    public bool IstGueltig(string passwort)
    {
        if (string.IsNullOrEmpty(passwort) || passwort.Length < MindestLaenge)
            return false;
        foreach (char c in passwort)
        {
            if (char.IsDigit(c))
                return true;
        }
        return false;
    }
}
""",
r"""
var t = K("Passwortregel");
Eig(t, "MindestLaenge", typeof(int));
M(t, "IstGueltig", typeof(bool), typeof(string));
var r = Neu(t);
Setz(r, "MindestLaenge", 8);
Gleich(true, Ruf(r, "IstGueltig", "Sommer2026"), "IstGueltig(„Sommer2026“) bei Mindestlänge 8");
Gleich(false, Ruf(r, "IstGueltig", "Sommerwiese"), "IstGueltig(„Sommerwiese“) bei Mindestlänge 8");
Gleich(false, Ruf(r, "IstGueltig", "Abc1"), "IstGueltig(„Abc1“) bei Mindestlänge 8");
Gleich(false, Ruf(r, "IstGueltig", "12345"), "IstGueltig(„12345“) bei Mindestlänge 8");
Gleich(false, Ruf(r, "IstGueltig", ""), "IstGueltig mit leerem Text");
Gleich(false, Ruf(r, "IstGueltig", new object[] { null }), "IstGueltig mit null");
Setz(r, "MindestLaenge", 4);
Gleich(true, Ruf(r, "IstGueltig", "Abc1"), "IstGueltig(„Abc1“) bei Mindestlänge 4");
""",
[r"""
public class Passwortregel
{
    public int MindestLaenge { get; set; }
    public bool IstGueltig(string passwort)
    {
        return passwort != null && passwort.Length >= MindestLaenge;
    }
}
"""],
"Zwei Bedingungen müssen gleichzeitig stimmen. Für die Ziffer schaust du dir die Zeichen des Passworts nacheinander an.")

aufgabe("pb04", "Etiketten mit Überladung", "Methoden überladen",
r"""
**Situation:** Der Etikettendrucker im Lager beschriftet Kisten mal nur mit Text, mal nur mit einer Nummer, mal mit beidem. Alle drei Varianten heißen gleich.

**Auftrag:** Setze das Diagramm um.

""" + uml("Etikettendrucker", [], ["+ Etikett(text: string): string", "+ Etikett(nummer: int): string", "+ Etikett(text: string, nummer: int): string"]) + r"""

| Aufruf | Rückgabe |
|---|---|
| `Etikett("Kabel")` | == Kabel == |
| `Etikett(7)` | == Nr. 7 == |
| `Etikett("Kabel", 7)` | == Kabel (Nr. 7) == |
""",
r"""
var drucker = new Etikettendrucker();
Console.WriteLine(drucker.Etikett("Kabel"));
Console.WriteLine(drucker.Etikett(7));
Console.WriteLine(drucker.Etikett("Kabel", 7));

public class Etikettendrucker
{
    public string Etikett(string text)
    {
        return $"== {text} ==";
    }

    public string Etikett(int nummer)
    {
        return $"== Nr. {nummer} ==";
    }

    public string Etikett(string text, int nummer)
    {
        return $"== {text} (Nr. {nummer}) ==";
    }
}
""",
r"""
var t = K("Etikettendrucker");
M(t, "Etikett", typeof(string), typeof(string));
M(t, "Etikett", typeof(string), typeof(int));
M(t, "Etikett", typeof(string), typeof(string), typeof(int));
var d = Neu(t);
Gleich("== Kabel ==", Ruf(d, "Etikett", "Kabel"), "Etikett(„Kabel“)");
Gleich("== Nr. 7 ==", Ruf(d, "Etikett", 7), "Etikett(7)");
Gleich("== Kabel (Nr. 7) ==", Ruf(d, "Etikett", "Kabel", 7), "Etikett(„Kabel“, 7)");
Gleich("== Router (Nr. 12) ==", Ruf(d, "Etikett", "Router", 12), "Etikett(„Router“, 12)");
""",
[r"""
public class Etikettendrucker
{
    public string Etikett(string text) { return $"== {text} =="; }
    public string Etikett(string text, int nummer) { return $"== {text} (Nr. {nummer}) =="; }
}
"""],
"Methoden dürfen denselben Namen haben, solange sich ihre Parameterlisten unterscheiden.")

aufgabe("pb05", "Lagerplatz", "Methode prüft vor dem Ändern",
r"""
**Situation:** Im Lager darf nie mehr entnommen werden, als da ist. Ein Lagerplatz meldet zurück, ob die Entnahme geklappt hat.

**Auftrag:** Setze das Diagramm um.

""" + uml("Lagerplatz", ["+ Bestand: int «Eigenschaft, von außen nur lesen»"], ["+ Einlagern(menge: int): void", "+ Entnehmen(menge: int): bool"]) + r"""

- Ein neuer Lagerplatz ist leer.
- `Einlagern` erhöht den Bestand. Mengen kleiner als 1 werden nicht eingelagert.
- `Entnehmen` verringert den Bestand und liefert `true`. Ist nicht genug da oder ist die Menge kleiner als 1, bleibt der Bestand gleich und die Methode liefert `false`.
""",
r"""
var platz = new Lagerplatz();
platz.Einlagern(10);
Console.WriteLine(platz.Entnehmen(4));
Console.WriteLine(platz.Bestand);

public class Lagerplatz
{
    public int Bestand { get; private set; }

    public void Einlagern(int menge)
    {
        if (menge > 0)
            Bestand += menge;
    }

    public bool Entnehmen(int menge)
    {
        if (menge < 1 || menge > Bestand)
            return false;
        Bestand -= menge;
        return true;
    }
}
""",
r"""
var t = K("Lagerplatz");
Eig(t, "Bestand", typeof(int), false);
M(t, "Einlagern", null, typeof(int));
M(t, "Entnehmen", typeof(bool), typeof(int));
var p = Neu(t);
Gleich(0, Lies(p, "Bestand"), "Bestand eines neuen Lagerplatzes");
Ruf(p, "Einlagern", 10);
Ruf(p, "Einlagern", -3);
Gleich(10, Lies(p, "Bestand"), "Bestand nach Einlagern(10) und Einlagern(-3)");
Gleich(true, Ruf(p, "Entnehmen", 4), "Entnehmen(4) bei Bestand 10");
Gleich(6, Lies(p, "Bestand"), "Bestand nach Entnehmen(4)");
Gleich(false, Ruf(p, "Entnehmen", 7), "Entnehmen(7) bei Bestand 6");
Gleich(6, Lies(p, "Bestand"), "Bestand nach dem abgelehnten Entnehmen(7)");
Gleich(false, Ruf(p, "Entnehmen", 0), "Entnehmen(0)");
Gleich(true, Ruf(p, "Entnehmen", 6), "Entnehmen(6) bei Bestand 6");
Gleich(0, Lies(p, "Bestand"), "Bestand nach Entnehmen(6)");
""",
[r"""
public class Lagerplatz
{
    public int Bestand { get; private set; }
    public void Einlagern(int menge) { Bestand += menge; }
    public bool Entnehmen(int menge)
    {
        Bestand -= menge;
        return true;
    }
}
"""],
"Lies den Text Satz für Satz: Erst wenn alle Bedingungen passen, darf sich der Bestand ändern.")

aufgabe("pb06", "Private IP-Adressen", "Logik in Methoden",
r"""
**Situation:** Für die Firewall-Dokumentation sollen IP-Adressen als Text erscheinen und es soll erkennbar sein, ob eine Adresse aus einem privaten Bereich stammt.

**Auftrag:** Setze das Diagramm um.

""" + uml("IpAdresse", ["+ Oktett1: int", "+ Oktett2: int", "+ Oktett3: int", "+ Oktett4: int"], ["+ AlsText(): string", "+ IstPrivat(): bool"]) + r"""

`AlsText` liefert die Adresse in der üblichen Punktschreibweise, zum Beispiel 192.168.0.1. `IstPrivat` liefert `true` für Adressen aus diesen Bereichen:

| Bereich | von | bis |
|---|---|---|
| A | 10.0.0.0 | 10.255.255.255 |
| B | 172.16.0.0 | 172.31.255.255 |
| C | 192.168.0.0 | 192.168.255.255 |
""",
r"""
var ip = new IpAdresse();
ip.Oktett1 = 192; ip.Oktett2 = 168; ip.Oktett3 = 10; ip.Oktett4 = 5;
Console.WriteLine($"{ip.AlsText()} privat: {ip.IstPrivat()}");

public class IpAdresse
{
    public int Oktett1 { get; set; }
    public int Oktett2 { get; set; }
    public int Oktett3 { get; set; }
    public int Oktett4 { get; set; }

    public string AlsText()
    {
        return $"{Oktett1}.{Oktett2}.{Oktett3}.{Oktett4}";
    }

    public bool IstPrivat()
    {
        if (Oktett1 == 10)
            return true;
        if (Oktett1 == 172 && Oktett2 >= 16 && Oktett2 <= 31)
            return true;
        return Oktett1 == 192 && Oktett2 == 168;
    }
}
""",
r"""
var t = K("IpAdresse");
for (int i = 1; i <= 4; i++) Eig(t, "Oktett" + i, typeof(int));
M(t, "AlsText", typeof(string));
M(t, "IstPrivat", typeof(bool));
int[][] adressen = {
    new[] { 192, 168, 10, 5 }, new[] { 10, 0, 0, 1 }, new[] { 172, 16, 0, 1 }, new[] { 172, 31, 255, 255 },
    new[] { 172, 32, 0, 1 }, new[] { 172, 15, 9, 9 }, new[] { 8, 8, 8, 8 }, new[] { 193, 168, 1, 1 }, new[] { 192, 169, 0, 1 } };
bool[] privat = { true, true, true, true, false, false, false, false, false };
for (int i = 0; i < adressen.Length; i++)
{
    var ip = Neu(t);
    for (int k = 0; k < 4; k++) Setz(ip, "Oktett" + (k + 1), adressen[i][k]);
    string text = string.Join(".", adressen[i]);
    Gleich(text, Ruf(ip, "AlsText"), "AlsText für " + text);
    Gleich(privat[i], Ruf(ip, "IstPrivat"), "IstPrivat für " + text);
}
""",
[r"""
public class IpAdresse
{
    public int Oktett1 { get; set; }
    public int Oktett2 { get; set; }
    public int Oktett3 { get; set; }
    public int Oktett4 { get; set; }
    public string AlsText() { return $"{Oktett1}.{Oktett2}.{Oktett3}.{Oktett4}"; }
    public bool IstPrivat()
    {
        return Oktett1 == 10 || Oktett1 == 172 || Oktett1 == 192;
    }
}
"""],
"Prüfe die Bereiche einzeln. Beim mittleren Bereich kommt es auf das erste und das zweite Oktett an.")

aufgabe("pb07", "Rechnung mit Steuer", "Methode ruft Methode",
r"""
**Situation:** Für Rechnungen an Privatkunden brauchst du Steuer und Bruttobetrag.

**Auftrag:** Setze das Diagramm um.

""" + uml("Rechnung", ["+ Netto: decimal"], ["+ Steuer(): decimal", "+ Brutto(): decimal"]) + r"""

- `Steuer` liefert 19 Prozent des Nettobetrags, kaufmännisch auf zwei Nachkommastellen gerundet.
- `Brutto` liefert Netto plus Steuer und nutzt dafür `Steuer`.

| Netto | Steuer | Brutto |
|---|---|---|
| 100,00 | 19,00 | 119,00 |
| 19,99 | 3,80 | 23,79 |
| 7,35 | 1,40 | 8,75 |
""",
r"""
var r = new Rechnung();
r.Netto = 19.99m;
Console.WriteLine($"Steuer: {r.Steuer()} €, Brutto: {r.Brutto()} €");

public class Rechnung
{
    public decimal Netto { get; set; }

    public decimal Steuer()
    {
        return Math.Round(Netto * 0.19m, 2, MidpointRounding.AwayFromZero);
    }

    public decimal Brutto()
    {
        return Netto + Steuer();
    }
}
""",
r"""
var t = K("Rechnung");
Eig(t, "Netto", typeof(decimal));
M(t, "Steuer", typeof(decimal));
M(t, "Brutto", typeof(decimal));
decimal[] netto = { 100m, 19.99m, 7.35m, 0.5m };
decimal[] steuer = { 19m, 3.80m, 1.40m, 0.10m };
for (int i = 0; i < netto.Length; i++)
{
    var r = Neu(t);
    Setz(r, "Netto", netto[i]);
    Gleich(steuer[i], Ruf(r, "Steuer"), "Steuer bei " + netto[i] + " € netto");
    Gleich(netto[i] + steuer[i], Ruf(r, "Brutto"), "Brutto bei " + netto[i] + " € netto");
}
""",
[r"""
public class Rechnung
{
    public decimal Netto { get; set; }
    public decimal Steuer() { return Netto * 0.19m; }
    public decimal Brutto() { return Netto + Steuer(); }
}
""", r"""
public class Rechnung
{
    public decimal Netto { get; set; }
    public decimal Steuer() { return Math.Round(Netto * 0.19m, 2, MidpointRounding.AwayFromZero); }
    public decimal Brutto() { return Netto * 1.19m; }
}
"""],
"Zum Runden auf eine feste Anzahl Nachkommastellen bietet C# eine fertige Funktion. Kaufmännisch heißt: Bei einer 5 wird aufgerundet.")

aufgabe("pb08", "Fehler im Notenrechner", "Fehler finden",
r"""
**Situation:** In der Berufsschule soll ein kleines Programm Noten auswerten. Der Code im Editor lässt sich übersetzen, liefert aber falsche Ergebnisse und weicht vom Diagramm ab.

**Auftrag:** Finde und korrigiere die drei Fehler.

""" + uml("Notenrechner", [], ["+ Durchschnitt(noten: int[]): double", "+ Bestanden(schnitt: double): bool", "+ BesteNote(noten: int[]): int"]) + r"""

- `Durchschnitt` liefert den Mittelwert mit Nachkommastellen, für 1, 2 und 2 also 1,666…
- `Bestanden` liefert `true` bis einschließlich 4,0.
- `BesteNote` liefert die beste, also kleinste Note.
""",
r"""
var rechner = new Notenrechner();
int[] noten = { 1, 2, 2 };
Console.WriteLine(rechner.Durchschnitt(noten));

public class Notenrechner
{
    public double Durchschnitt(int[] noten)
    {
        int summe = 0;
        for (int i = 0; i < noten.Length; i++)
            summe += noten[i];
        return (double)summe / noten.Length;
    }

    public bool Bestanden(double schnitt)
    {
        return schnitt <= 4.0;
    }

    public int BesteNote(int[] noten)
    {
        int beste = noten[0];
        for (int i = 1; i < noten.Length; i++)
            if (noten[i] < beste)
                beste = noten[i];
        return beste;
    }
}
""",
r"""
var t = K("Notenrechner");
M(t, "Durchschnitt", typeof(double), typeof(int[]));
M(t, "Bestanden", typeof(bool), typeof(double));
M(t, "BesteNote", typeof(int), typeof(int[]));
var r = Neu(t);
Gleich(5.0 / 3, Ruf(r, "Durchschnitt", new int[] { 1, 2, 2 }), "Durchschnitt von 1, 2, 2");
Gleich(4.0, Ruf(r, "Durchschnitt", new int[] { 4, 4 }), "Durchschnitt von 4, 4");
Gleich(true, Ruf(r, "Bestanden", 4.0), "Bestanden(4,0)");
Gleich(true, Ruf(r, "Bestanden", 2.3), "Bestanden(2,3)");
Gleich(false, Ruf(r, "Bestanden", 4.1), "Bestanden(4,1)");
Gleich(1, Ruf(r, "BesteNote", new int[] { 3, 1, 5 }), "BesteNote von 3, 1, 5");
Gleich(2, Ruf(r, "BesteNote", new int[] { 2 }), "BesteNote von 2");
""",
[r"""
public class Notenrechner
{
    public double Durchschnitt(int[] noten)
    {
        int summe = 0;
        for (int i = 0; i < noten.Length; i++) summe += noten[i];
        return (double)summe / noten.Length;
    }
    public bool Bestanden(double schnitt) { return schnitt <= 4.0; }
    public int BesteNote(int[] noten)
    {
        int beste = noten[0];
        for (int i = 1; i < noten.Length; i++) if (noten[i] > beste) beste = noten[i];
        return beste;
    }
}
"""],
"Vergleiche zuerst die Methodenköpfe mit dem Diagramm, dann rechne jede Methode mit den Beispielwerten im Kopf nach.",
start=r"""
// Hier oben kannst du die Klasse ausprobieren.
// Die Prüfung beachtet diesen Teil nicht.
var rechner = new Notenrechner();
Console.WriteLine(rechner.Durchschnitt(new int[] { 1, 2, 2 }));

public class Notenrechner
{
    public int Durchschnitt(int[] noten)
    {
        int summe = 0;
        for (int i = 0; i < noten.Length; i++)
            summe += noten[i];
        return summe / noten.Length;
    }

    public bool Bestanden(double schnitt)
    {
        return schnitt < 4.0;
    }

    public int BesteNote(int[] noten)
    {
        int beste = noten[0];
        for (int i = 1; i < noten.Length; i++)
            if (noten[i] > beste)
                beste = noten[i];
        return beste;
    }
}
""")

aufgabe("pb09", "Langsame Leitung in Detmold", "Code ergänzen",
r"""
**Situation:** Die Außenstelle in Detmold hat eine schlechte Internetleitung mit nur 16 Mbit/s. Bevor jemand große Updates lädt, soll das Programm die Wartezeit abschätzen.

**Auftrag:** Ergänze die Methoden im Editor. Die Methodenköpfe sind schon da, es fehlen die Berechnungen.

""" + uml("Internetleitung", ["+ MbitProSekunde: double"], ["+ DownloadSekunden(megabyte: double): double", "+ DownloadMinuten(megabyte: double): double", "+ IstSchnellGenug(megabyte: double, maxSekunden: double): bool"]) + r"""

- Ein Megabyte sind 8 Megabit.
- `DownloadMinuten` nutzt `DownloadSekunden`.
- `IstSchnellGenug` liefert `true`, wenn der Download höchstens `maxSekunden` dauert.

| Leitung | Aufruf | Rückgabe |
|---|---|---|
| 16 Mbit/s | `DownloadSekunden(100)` | 50 |
| 16 Mbit/s | `DownloadMinuten(1200)` | 10 |
| 16 Mbit/s | `IstSchnellGenug(100, 60)` | true |
| 16 Mbit/s | `IstSchnellGenug(200, 60)` | false |
""",
r"""
var leitung = new Internetleitung();
leitung.MbitProSekunde = 16;
Console.WriteLine($"Ein Update mit 1200 MB dauert {leitung.DownloadMinuten(1200)} Minuten.");

public class Internetleitung
{
    public double MbitProSekunde { get; set; }

    public double DownloadSekunden(double megabyte)
    {
        return megabyte * 8 / MbitProSekunde;
    }

    public double DownloadMinuten(double megabyte)
    {
        return DownloadSekunden(megabyte) / 60;
    }

    public bool IstSchnellGenug(double megabyte, double maxSekunden)
    {
        return DownloadSekunden(megabyte) <= maxSekunden;
    }
}
""",
r"""
var t = K("Internetleitung");
Eig(t, "MbitProSekunde", typeof(double));
M(t, "DownloadSekunden", typeof(double), typeof(double));
M(t, "DownloadMinuten", typeof(double), typeof(double));
M(t, "IstSchnellGenug", typeof(bool), typeof(double), typeof(double));
var l = Neu(t);
Setz(l, "MbitProSekunde", 16.0);
Gleich(50.0, Ruf(l, "DownloadSekunden", 100.0), "DownloadSekunden(100) bei 16 Mbit/s");
Gleich(10.0, Ruf(l, "DownloadMinuten", 1200.0), "DownloadMinuten(1200) bei 16 Mbit/s");
Gleich(true, Ruf(l, "IstSchnellGenug", 100.0, 60.0), "IstSchnellGenug(100, 60) bei 16 Mbit/s");
Gleich(true, Ruf(l, "IstSchnellGenug", 120.0, 60.0), "IstSchnellGenug(120, 60) bei 16 Mbit/s");
Gleich(false, Ruf(l, "IstSchnellGenug", 200.0, 60.0), "IstSchnellGenug(200, 60) bei 16 Mbit/s");
Setz(l, "MbitProSekunde", 100.0);
Gleich(8.0, Ruf(l, "DownloadSekunden", 100.0), "DownloadSekunden(100) bei 100 Mbit/s");
""",
[r"""
public class Internetleitung
{
    public double MbitProSekunde { get; set; }
    public double DownloadSekunden(double megabyte) { return megabyte / MbitProSekunde; }
    public double DownloadMinuten(double megabyte) { return DownloadSekunden(megabyte) / 60; }
    public bool IstSchnellGenug(double megabyte, double maxSekunden) { return DownloadSekunden(megabyte) <= maxSekunden; }
}
""", r"""
public class Internetleitung
{
    public double MbitProSekunde { get; set; }
    public double DownloadSekunden(double megabyte) { return megabyte * 8 / MbitProSekunde; }
    public double DownloadMinuten(double megabyte) { return DownloadSekunden(megabyte) / 60; }
    public bool IstSchnellGenug(double megabyte, double maxSekunden) { return DownloadSekunden(megabyte) < maxSekunden; }
}
"""],
"Rechne die Dateigröße zuerst in Megabit um und teile dann durch die Geschwindigkeit der Leitung.",
start=r"""
// Hier oben kannst du die Klasse ausprobieren.
// Die Prüfung beachtet diesen Teil nicht.
var leitung = new Internetleitung();
leitung.MbitProSekunde = 16;
Console.WriteLine(leitung.DownloadSekunden(100));

public class Internetleitung
{
    public double MbitProSekunde { get; set; }

    public double DownloadSekunden(double megabyte)
    {
        // Hier fehlt noch die Berechnung.
        return 0;
    }

    public double DownloadMinuten(double megabyte)
    {
        // Hier fehlt noch die Berechnung.
        return 0;
    }

    public bool IstSchnellGenug(double megabyte, double maxSekunden)
    {
        // Hier fehlt noch die Entscheidung.
        return false;
    }
}
""")

aufgabe("pb10", "Messreihe im Serverraum", "Array als Parameter",
r"""
**Situation:** Ein Temperaturfühler im Serverraum liefert mehrere Messwerte in einem Array. Die Werte können auch negativ sein, etwa bei einem Fühler im Außenbereich.

**Auftrag:** Setze das Diagramm um.

""" + uml("Messreihe", [], ["+ Maximum(werte: int[]): int", "+ Summe(werte: int[]): int", "+ Durchschnitt(werte: int[]): double"]) + r"""

- Für `Maximum` enthält das Array immer mindestens einen Wert.
- `Durchschnitt` liefert für ein leeres Array den Wert 0.

| Werte | Maximum | Summe | Durchschnitt |
|---|---|---|---|
| 21, 25, 19, 23 | 25 | 88 | 22 |
| -3, -7 | -3 | -10 | -5 |
""",
r"""
var reihe = new Messreihe();
int[] werte = { 21, 25, 19, 23 };
Console.WriteLine($"Maximum {reihe.Maximum(werte)}, Durchschnitt {reihe.Durchschnitt(werte)}");

public class Messreihe
{
    public int Maximum(int[] werte)
    {
        int max = werte[0];
        foreach (int w in werte)
            if (w > max)
                max = w;
        return max;
    }

    public int Summe(int[] werte)
    {
        int summe = 0;
        foreach (int w in werte)
            summe += w;
        return summe;
    }

    public double Durchschnitt(int[] werte)
    {
        if (werte.Length == 0)
            return 0;
        return (double)Summe(werte) / werte.Length;
    }
}
""",
r"""
var t = K("Messreihe");
M(t, "Maximum", typeof(int), typeof(int[]));
M(t, "Summe", typeof(int), typeof(int[]));
M(t, "Durchschnitt", typeof(double), typeof(int[]));
var m = Neu(t);
Gleich(25, Ruf(m, "Maximum", new int[] { 21, 25, 19, 23 }), "Maximum von 21, 25, 19, 23");
Gleich(88, Ruf(m, "Summe", new int[] { 21, 25, 19, 23 }), "Summe von 21, 25, 19, 23");
Gleich(22.0, Ruf(m, "Durchschnitt", new int[] { 21, 25, 19, 23 }), "Durchschnitt von 21, 25, 19, 23");
Gleich(-3, Ruf(m, "Maximum", new int[] { -3, -7 }), "Maximum von -3, -7");
Gleich(-10, Ruf(m, "Summe", new int[] { -3, -7 }), "Summe von -3, -7");
Gleich(-5.0, Ruf(m, "Durchschnitt", new int[] { -3, -7 }), "Durchschnitt von -3, -7");
Gleich(20.5, Ruf(m, "Durchschnitt", new int[] { 20, 21 }), "Durchschnitt von 20, 21");
Gleich(0.0, Ruf(m, "Durchschnitt", new int[0]), "Durchschnitt eines leeren Arrays");
""",
[r"""
public class Messreihe
{
    public int Maximum(int[] werte)
    {
        int max = 0;
        foreach (int w in werte) if (w > max) max = w;
        return max;
    }
    public int Summe(int[] werte)
    {
        int summe = 0;
        foreach (int w in werte) summe += w;
        return summe;
    }
    public double Durchschnitt(int[] werte)
    {
        if (werte.Length == 0) return 0;
        return (double)Summe(werte) / werte.Length;
    }
}
""", r"""
public class Messreihe
{
    public int Maximum(int[] werte)
    {
        int max = werte[0];
        foreach (int w in werte) if (w > max) max = w;
        return max;
    }
    public int Summe(int[] werte)
    {
        int summe = 0;
        foreach (int w in werte) summe += w;
        return summe;
    }
    public double Durchschnitt(int[] werte)
    {
        return Summe(werte) / werte.Length;
    }
}
"""],
"Starte beim Maximum nicht mit einer festen Zahl, sondern mit einem Wert aus dem Array. Denk beim Durchschnitt an das leere Array.")

aufgabe("pb11", "Temperatur umrechnen", "Methoden lesen und schreiben",
r"""
**Situation:** Ein Klimagerät aus den USA meldet Fahrenheit, das Monitoring rechnet in Celsius. Ab 27 °C gilt der Serverraum als kritisch.

**Auftrag:** Setze das Diagramm um.

""" + uml("Temperatur", ["+ Celsius: double"], ["+ InFahrenheit(): double", "+ SetzeFahrenheit(fahrenheit: double): void", "+ IstKritisch(): bool"]) + r"""

- Umrechnung: Fahrenheit = Celsius · 1,8 + 32
- `SetzeFahrenheit` rechnet den Wert zurück und speichert ihn in `Celsius`.
- `IstKritisch` liefert `true` ab 27 °C.

| Celsius | `InFahrenheit()` | `IstKritisch()` |
|---|---|---|
| 20 | 68 | false |
| 27 | 80,6 | true |
| -10 | 14 | false |
""",
r"""
var temp = new Temperatur();
temp.SetzeFahrenheit(86);
Console.WriteLine($"{temp.Celsius} °C, kritisch: {temp.IstKritisch()}");

public class Temperatur
{
    public double Celsius { get; set; }

    public double InFahrenheit()
    {
        return Celsius * 1.8 + 32;
    }

    public void SetzeFahrenheit(double fahrenheit)
    {
        Celsius = (fahrenheit - 32) / 1.8;
    }

    public bool IstKritisch()
    {
        return Celsius >= 27;
    }
}
""",
r"""
var t = K("Temperatur");
Eig(t, "Celsius", typeof(double));
M(t, "InFahrenheit", typeof(double));
M(t, "SetzeFahrenheit", null, typeof(double));
M(t, "IstKritisch", typeof(bool));
var a = Neu(t);
Setz(a, "Celsius", 20.0);
Gleich(68.0, System.Math.Round((double)Ruf(a, "InFahrenheit"), 9), "InFahrenheit bei 20 °C");
Gleich(false, Ruf(a, "IstKritisch"), "IstKritisch bei 20 °C");
Setz(a, "Celsius", 27.0);
Gleich(80.6, System.Math.Round((double)Ruf(a, "InFahrenheit"), 9), "InFahrenheit bei 27 °C");
Gleich(true, Ruf(a, "IstKritisch"), "IstKritisch bei 27 °C");
Setz(a, "Celsius", -10.0);
Gleich(14.0, System.Math.Round((double)Ruf(a, "InFahrenheit"), 9), "InFahrenheit bei -10 °C");
Ruf(a, "SetzeFahrenheit", 86.0);
Gleich(30.0, System.Math.Round((double)Lies(a, "Celsius"), 9), "Celsius nach SetzeFahrenheit(86)");
Gleich(true, Ruf(a, "IstKritisch"), "IstKritisch nach SetzeFahrenheit(86)");
Ruf(a, "SetzeFahrenheit", 32.0);
Gleich(0.0, System.Math.Round((double)Lies(a, "Celsius"), 9), "Celsius nach SetzeFahrenheit(32)");
""",
[r"""
public class Temperatur
{
    public double Celsius { get; set; }
    public double InFahrenheit() { return Celsius * 1.8 + 32; }
    public void SetzeFahrenheit(double fahrenheit) { Celsius = (fahrenheit - 32) * 1.8; }
    public bool IstKritisch() { return Celsius >= 27; }
}
""", r"""
public class Temperatur
{
    public double Celsius { get; set; }
    public double InFahrenheit() { return Celsius * 1.8 + 32; }
    public void SetzeFahrenheit(double fahrenheit) { Celsius = (fahrenheit - 32) / 1.8; }
    public bool IstKritisch() { return Celsius > 27; }
}
"""],
"Stell die Formel für die Rückrichtung um: Was zuletzt addiert wurde, ziehst du zuerst wieder ab.")
