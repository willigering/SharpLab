"""Lektion l28: Typen umwandeln mit Cast und Convert (neu, Dez 2026). Die Erklärung steht in erklaerungen/l28.md."""
import gen
from neu import N, E, T

gen.L(1, "l28", "Typen umwandeln: Cast und Convert",
      "Text, ganze Zahlen und Kommazahlen sind verschiedene Dinge. Hier lernst du, sie gezielt ineinander umzuwandeln.",
      "(Erklärung in erklaerungen/l28.md)",
      'Console.Write("Alter: ");\nstring eingabe = Console.ReadLine();\nint alter = Convert.ToInt32(eingabe);\nConsole.WriteLine($"Nächstes Jahr bist du {alter + 1}.");\n',
      "Convert prüft nichts vorab: Steht in der Eingabe keine Zahl, bricht das Programm mit einer FormatException ab.",
      [],
      [gen.Q('Was liefert Convert.ToInt32(2.5)?', ["2", "3", "2.5", "Einen Fehler"], 0,
             "Bei genau einer Hälfte rundet Convert auf die nächste gerade Zahl: aus 2,5 wird 2, aus 3,5 wird 4."),
       gen.Q('Was liefert (int)3.9?', ["4", "3", "3.9", "Einen Fehler"], 1,
             "Der Cast rundet nicht. Er schneidet die Nachkommastellen ab."),
       gen.Q('Was passiert bei Convert.ToBoolean("1")?', ["true", "false", "FormatException", "1"], 2,
             'Als Text sind nur "true" und "false" gültig. Die Zahl 1 (ohne Anführungszeichen) ergäbe true.')],
      ["20"])

N("l28", "Nächstes Jahr", """
    Das Programm liest ein Alter als Text ein, macht daraus eine ganze Zahl und gibt aus, wie alt die Person nächstes Jahr ist.
    Wandle mit der Klasse `Convert` um.
    """, """
    string eingabe = Console.ReadLine();
    int alter = Convert.ToInt32(eingabe);
    Console.WriteLine($"Nächstes Jahr bist du {alter + 1}.");
    """, [T("Nächstes Jahr bist du 21.", "20"), T("Nächstes Jahr bist du 1.", "0")],
  "Erst den Text speichern, dann in eine Zahl umwandeln, dann rechnen.", "lenient",
  [(r"Convert\s*\.\s*ToInt32", "Wandle die Eingabe mit Convert in eine ganze Zahl um.")])

N("l28", "Kleben oder rechnen", """
    Das Programm liest zwei ganze Zahlen ein. Es gibt zuerst aus, was entsteht, wenn man die beiden **Texte** aneinanderhängt,
    und danach die **Summe** der beiden Zahlen. Wandle mit der Klasse `Convert` um.
    """, """
    string a = Console.ReadLine();
    string b = Console.ReadLine();
    Console.WriteLine("Als Text: " + a + b);
    int summe = Convert.ToInt32(a) + Convert.ToInt32(b);
    Console.WriteLine("Als Zahl: " + summe);
    """, [T("Als Text: 53\nAls Zahl: 8", "5", "3"), T("Als Text: 1020\nAls Zahl: 30", "10", "20")],
  "Dieselben zwei Eingaben brauchst du einmal als Text und einmal als Zahl.", "lenient",
  [(r"Convert\s*\.\s*ToInt32", "Für die Summe müssen aus den Texten Zahlen werden.")])

N("l28", "Kassenbon", """
    Das Programm liest den Einzelpreis (Kommazahl) und die Menge (ganze Zahl) ein und gibt den Gesamtpreis mit zwei
    Nachkommastellen aus. Rechne den Preis als `decimal`, so wie man es bei Geld macht.
    """, """
    decimal preis = Convert.ToDecimal(Console.ReadLine());
    int menge = Convert.ToInt32(Console.ReadLine());
    decimal gesamt = preis * menge;
    Console.WriteLine($"Gesamt: {gesamt:F2} Euro");
    """, [T("Gesamt: 7,50 Euro", "2,50", "3"), T("Gesamt: 0,30 Euro", "0,10", "3")],
  "Für Geld gibt es einen eigenen Zahlentyp und eine passende Umwandlung.", "lenient",
  [(r"\bdecimal\b", "Geldbeträge rechnest du hier mit decimal."), (r"Convert\s*\.\s*ToDecimal", "Wandle den Preis mit Convert passend zu decimal um.")])

N("l28", "Runden oder abschneiden", """
    Das Programm liest eine Kommazahl ein. Es gibt zuerst die **gerundete** ganze Zahl (so wie `Convert` rundet) und danach
    die **abgeschnittene** ganze Zahl (per Cast) aus.
    """, """
    double zahl = Convert.ToDouble(Console.ReadLine());
    int gerundet = Convert.ToInt32(zahl);
    int abgeschnitten = (int)zahl;
    Console.WriteLine("Gerundet: " + gerundet);
    Console.WriteLine("Abgeschnitten: " + abgeschnitten);
    """, [T("Gerundet: 4\nAbgeschnitten: 3", "3,7"), T("Gerundet: 2\nAbgeschnitten: 2", "2,5"), T("Gerundet: 4\nAbgeschnitten: 3", "3,5")],
  "Zwei verschiedene Wege zur ganzen Zahl: Der eine rundet, der andere wirft den Rest weg.", "lenient",
  [(r"Convert\s*\.\s*ToInt32\s*\(\s*(?!Console)", "Zum Runden nimmst du Convert auf der Kommazahl."), (r"\(\s*int\s*\)", "Zum Abschneiden nimmst du einen Cast.")])

N("l28", "Volle Kartons", """
    In einen Karton passen 6 Flaschen. Das Programm liest die Anzahl der Flaschen ein und gibt aus, wie viele Kartons
    **ganz voll** werden und wie viele Flaschen übrig bleiben.
    """, """
    int flaschen = Convert.ToInt32(Console.ReadLine());
    Console.WriteLine("Volle Kartons: " + flaschen / 6);
    Console.WriteLine("Übrig: " + flaschen % 6);
    """, [T("Volle Kartons: 3\nÜbrig: 5", "23"), T("Volle Kartons: 2\nÜbrig: 0", "12"), T("Volle Kartons: 0\nÜbrig: 5", "5")],
  "Ein halb voller Karton ist nicht voll. Überleg, ob hier gerundet werden darf.", "lenient")

N("l28", "Durchschnitt retten", """
    Im Code steht ein Programm, das den Durchschnitt von zwei Noten ausrechnen soll. Es liefert bei `2` und `3` aber `2`
    statt `2,5`. Finde den Fehler und korrigiere ihn.
    """, """
    int note1 = Convert.ToInt32(Console.ReadLine());
    int note2 = Convert.ToInt32(Console.ReadLine());
    double schnitt = (note1 + note2) / 2.0;
    Console.WriteLine("Durchschnitt: " + schnitt);
    """, [T("Durchschnitt: 2,5", "2", "3"), T("Durchschnitt: 4", "3", "5"), T("Durchschnitt: 1,5", "1", "2")],
  "Schau dir an, welche Typen die beiden Seiten der Division haben.", "lenient")
gen.LESSONS[-1]["exercises"][-1]["starter"] = ('int note1 = Convert.ToInt32(Console.ReadLine());\nint note2 = Convert.ToInt32(Console.ReadLine());\n'
                                                'double schnitt = (note1 + note2) / 2;\nConsole.WriteLine("Durchschnitt: " + schnitt);\n')

N("l28", "Ja oder Nein", """
    Das Programm liest zuerst den Text `true` oder `false` ein (Newsletter gewünscht?) und danach eine Zahl
    (Anzahl ungelesener Nachrichten). Beides wird in einen Wahrheitswert umgewandelt und ausgegeben. Eine 0 bedeutet nein,
    jede andere Zahl ja.
    """, """
    bool newsletter = Convert.ToBoolean(Console.ReadLine());
    int anzahl = Convert.ToInt32(Console.ReadLine());
    bool neu = Convert.ToBoolean(anzahl);
    Console.WriteLine("Newsletter: " + newsletter);
    Console.WriteLine("Neue Nachrichten: " + neu);
    """, [T("Newsletter: True\nNeue Nachrichten: True", "true", "4"), T("Newsletter: False\nNeue Nachrichten: False", "false", "0")],
  "Ein Text und eine Zahl werden auf unterschiedliche Weise zu ja oder nein.", "lenient",
  [(r"Convert\s*\.\s*ToBoolean", "Wandle beide Werte mit Convert in einen Wahrheitswert um.")])

N("l28", "Quittung als Text", """
    Das Programm liest eine Bestellnummer (ganze Zahl) ein. Es macht daraus mit `Convert` einen Text und gibt aus, aus wie
    vielen Zeichen die Nummer besteht. Danach gibt es die Nummer des Nachfolgers aus.
    """, """
    int nummer = Convert.ToInt32(Console.ReadLine());
    string text = Convert.ToString(nummer);
    Console.WriteLine("Stellen: " + text.Length);
    Console.WriteLine("Nächste Nummer: " + (nummer + 1));
    """, [T("Stellen: 4\nNächste Nummer: 4712", "4711"), T("Stellen: 1\nNächste Nummer: 10", "9")],
  "Zum Zählen der Zeichen brauchst du Text, zum Weiterzählen eine Zahl.", "lenient",
  [(r"Convert\s*\.\s*ToString", "Mach aus der Zahl mit Convert einen Text.")])

gen.G("Cast", "Eine ausdrückliche Typumwandlung mit dem Zieltyp in Klammern. Bei (int) einer Kommazahl werden die Nachkommastellen abgeschnitten.", "int ganz = (int)3.9;   // 3")
gen.G("Convert", "Klasse mit Methoden, die Werte in andere Typen umwandeln. Kommazahlen werden beim Umwandeln in int gerundet.", 'int n = Convert.ToInt32("42");')
gen.G("Implizite Umwandlung", "C# wandelt von selbst um, wenn dabei nichts verloren gehen kann, etwa von int nach double.", "double d = 5;")
gen.G("FormatException", "Fehler beim Umwandeln: Der Text sieht nicht so aus wie ein Wert des Zieltyps.", 'Convert.ToInt32("drei");')
gen.G("OverflowException", "Fehler beim Umwandeln: Die Zahl ist zu groß oder zu klein für den Zieltyp.", 'Convert.ToInt32("3000000000");')
gen.G("Kultur", "Regeln eines Landes für Zahlen und Daten. Auf einem deutschen PC ist das Komma das Dezimaltrennzeichen.", 'Convert.ToDouble("3,5")')
