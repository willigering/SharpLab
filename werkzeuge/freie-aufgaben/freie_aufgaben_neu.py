#!/usr/bin/env python3
"""Zusätzliche freie Aufgaben (C#Lab 1.0.27), eingebunden von freie_aufgaben.py.

Recherchiert und frei nachempfunden nach klassischen Übungssammlungen (u. a. Exercism-C#-Track, PYnative,
W3Schools-Übungen, Kata-Klassiker wie Bowling, Minensucher, Game of Life, Kaprekar). Alle Texte sind eigene
Formulierungen. Die erwarteten Ausgaben rechnet hier ein unabhängiges Python-Referenzprogramm aus; die Tests
prüfen dann, dass die C#-Musterlösung genau dasselbe ausgibt (zwei Implementierungen, ein Ergebnis).
"""
import textwrap, re, math
from decimal import Decimal

def c(s):
    return textwrap.dedent(s).strip("\n") + "\n"

START = "// Schreib hier deinen Code\n"
FRAGE = "Eine Frage vor der Eingabe ist erlaubt."
FRAGEN = "Fragen vor den Eingaben sind erlaubt."
NUR = "Außer dem Ergebnis erscheint nichts in der Konsole, also auch keine Fragen."

def t(eingabe, erwartet):
    return {"input": [str(x) for x in eingabe], "expected": erwartet}

def a(id, titel, thema, text, loesung, tipp, tests, vergleich="lenient", falsch=None):
    return {"id": id, "title": titel, "topic": thema, "task": text, "starter": START, "solution": loesung,
            "hint": tipp, "compare": vergleich, "tests": tests, "requirements": [], "wrong": falsch or []}

def bsp(*zeilen):
    return "\n\n```\n" + "\n".join(zeilen) + "\n```"

def de(x, n):
    return f"{x:.{n}f}".replace(".", ",")

def feld(s): return s.split("\n")

# ------------------------------------------------------------------ Referenzen (Python)
def ref_bmi(kg, cm):
    b = kg / (cm / 100) ** 2
    k = "Untergewicht" if b < 18.5 else "Normalgewicht" if b < 25 else "Übergewicht" if b < 30 else "Adipositas"
    return f"BMI: {de(b, 1)}\nEinstufung: {k}"

def ref_dreieck(x, y, z):
    if min(x, y, z) <= 0 or x + y <= z or x + z <= y or y + z <= x: return "Kein Dreieck"
    if x == y == z: return "Gleichseitiges Dreieck"
    if x == y or y == z or x == z: return "Gleichschenkliges Dreieck"
    return "Allgemeines Dreieck"

def ref_rahmen(b, h):
    return "\n".join("#" * b if r in (0, h - 1) or b == 1 else "#" + " " * (b - 2) + "#" for r in range(h))

def ref_quad(n):
    s = n * (n + 1) // 2; q = sum(i * i for i in range(1, n + 1))
    return f"Quadrat der Summe: {s*s}\nSumme der Quadrate: {q}\nDifferenz: {s*s-q}"

def ref_dna(x, y):
    if len(x) != len(y): return "Die Stränge sind unterschiedlich lang."
    return f"Unterschiede: {sum(1 for p, q in zip(x, y) if p != q)}"

def ref_wecker(hm, plus):
    h, m = map(int, hm.split(":")); n = (h * 60 + m + plus) % 1440
    return f"Neue Uhrzeit: {n//60:02d}:{n%60:02d}"

def ref_wechsel(preis, gegeben):
    p, g = Decimal(preis.replace(",", ".")), Decimal(gegeben.replace(",", "."))
    if g < p: return "Das Geld reicht nicht."
    rest = int((g - p) * 100); z = [f"Rückgeld: {de(g - p, 2)} €"]
    for w in [5000, 2000, 1000, 500, 200, 100, 50, 20, 10, 5, 2, 1]:
        if rest // w: z.append(f"{rest // w} × " + (f"{w // 100} €" if w >= 100 else f"{w} Cent")); rest %= w
    return "\n".join(z)

def ref_zahlenpyramide(h):
    return "\n".join(" " * (h - z) + "".join(str(i) for i in range(1, z + 1)) + "".join(str(i) for i in range(z - 1, 0, -1)) for z in range(1, h + 1))

def ref_pyramide(h):
    return "\n".join(" " * (h - i) + "*" * (2 * i - 1) for i in range(1, h + 1))

def ref_pangramm(s):
    return "Pangramm: " + ("ja" if all(ch in s.lower() for ch in "abcdefghijklmnopqrstuvwxyz") else "nein")

def ref_isogramm(s):
    b = [ch for ch in s.lower() if ch.isalpha()]
    return "Isogramm: " + ("ja" if len(b) == len(set(b)) else "nein")

def ref_armstrong(n):
    s = str(n); return "Armstrong-Zahl: " + ("ja" if sum(int(d) ** len(s) for d in s) == n else "nein")

def ref_vollkommen(n):
    s = sum(d for d in range(1, n) if n % d == 0)
    return "Einordnung: " + ("vollkommen" if s == n else "abundant" if s > n else "defizient")

SCRABBLE = {**{ch: 1 for ch in "ENSIRTUAD"}, **{ch: 2 for ch in "HGLO"}, **{ch: 3 for ch in "MBWZ"}, **{ch: 4 for ch in "CFKP"},
            **{ch: 6 for ch in "ÄJÜV"}, **{ch: 8 for ch in "ÖX"}, **{ch: 10 for ch in "QY"}}
def ref_scrabble(w):
    return f"Punkte: {sum(SCRABBLE.get(ch, 0) for ch in w.upper())}"

def ref_teen(s):
    s = s.strip()
    if s == "": return "Na gut, dann eben nicht."
    laut = any(ch.isalpha() for ch in s) and s == s.upper()
    frage = s.endswith("?")
    if laut and frage: return "Chill mal, ich denk ja schon nach!"
    if laut: return "Hey, nicht so laut!"
    if frage: return "Klar."
    return "Ist mir egal."

def ref_ggt(x, y):
    g = math.gcd(x, y); return f"ggT: {g}\nkgV: {x // g * y}"

def ref_drehen(zeilen):
    m = [z.split() for z in zeilen]
    return "\n".join(" ".join(r[s] for r in m) for s in range(len(m[0])))

ROEM = [(1000, "M"), (900, "CM"), (500, "D"), (400, "CD"), (100, "C"), (90, "XC"), (50, "L"), (40, "XL"), (10, "X"), (9, "IX"), (5, "V"), (4, "IV"), (1, "I")]
def roem(n):
    s = ""
    for w, z in ROEM:
        while n >= w: s += z; n -= w
    return s

def ref_wurzel(n):
    s = str(n)
    while len(s) > 1: s = str(sum(int(d) for d in s))
    return f"Ziffernwurzel: {s}"

def ref_serie(zahlen):
    best, bw, lauf = 0, None, 0
    for i, z in enumerate(zahlen):
        lauf = lauf + 1 if i and zahlen[i - 1] == z else 1
        if lauf > best: best, bw = lauf, z
    return f"Längste Serie: {best} × {bw}"

def ref_fair(p):
    p = sorted(p)[1:-1]; return f"Wertung: {de(sum(p) / len(p), 1)}"

def ref_reis(n):
    return f"Auf Feld {n}: {2 ** (n - 1)} Körner\nInsgesamt: {2 ** n - 1} Körner"

def ref_loeffel(s):
    return "".join(ch + ("lew" + ch.lower() if ch in "aeiouäöüAEIOUÄÖÜ" else "") for ch in s)

def ref_tag(d):
    tag, mon, j = map(int, d.split("."))
    sj = (j % 4 == 0 and j % 100 != 0) or j % 400 == 0
    mt = [31, 29 if sj else 28, 31, 30, 31, 30, 31, 31, 30, 31, 30, 31]
    return f"Tag {sum(mt[:mon - 1]) + tag} von {366 if sj else 365}"

def ref_isbn(s):
    s = s.strip().replace("-", "")
    if len(s) != 10: return "ISBN fehlerhaft"
    summe = 0
    for i, ch in enumerate(s):
        if ch.isdigit(): w = int(ch)
        elif ch in "Xx" and i == 9: w = 10
        else: return "ISBN fehlerhaft"
        summe += w * (10 - i)
    return "ISBN in Ordnung" if summe % 11 == 0 else "ISBN fehlerhaft"

EIN = "null eins zwei drei vier fünf sechs sieben acht neun zehn elf zwölf dreizehn vierzehn fünfzehn sechzehn siebzehn achtzehn neunzehn".split()
ZEHN = ["", "", "zwanzig", "dreißig", "vierzig", "fünfzig", "sechzig", "siebzig", "achtzig", "neunzig"]
def worte(n):
    def u100(n):
        if n < 20: return EIN[n]
        e, z = n % 10, n // 10
        return ZEHN[z] if e == 0 else ("ein" if e == 1 else EIN[e]) + "und" + ZEHN[z]
    if n == 0: return "null"
    h, r = divmod(n, 100)
    return (("ein" if h == 1 else EIN[h]) + "hundert" if h else "") + (u100(r) if r else "")

def ref_roem_lesen(s):
    W = {"I": 1, "V": 5, "X": 10, "L": 50, "C": 100, "D": 500, "M": 1000}
    s = s.strip().upper()
    if not s or any(ch not in W for ch in s): return "Keine römische Zahl."
    v = 0
    for i, ch in enumerate(s):
        v += -W[ch] if i + 1 < len(s) and W[ch] < W[s[i + 1]] else W[ch]
    return f"Wert: {v}"

def nachbarn(g, r, cc, zeichen):
    return sum(1 for dr in (-1, 0, 1) for dc in (-1, 0, 1)
               if (dr or dc) and 0 <= r + dr < len(g) and 0 <= cc + dc < len(g[0]) and g[r + dr][cc + dc] == zeichen)

def ref_minen(g):
    return "\n".join("".join("*" if g[r][cc] == "*" else (str(nachbarn(g, r, cc, "*")) if nachbarn(g, r, cc, "*") else "-")
                             for cc in range(len(g[0]))) for r in range(len(g)))

def ref_leben(g):
    def neu(r, cc):
        n = nachbarn(g, r, cc, "#")
        return "#" if (g[r][cc] == "#" and n in (2, 3)) or (g[r][cc] != "#" and n == 3) else "-"
    return "\n".join("".join(neu(r, cc) for cc in range(len(g[0]))) for r in range(len(g)))

def ref_schnecke(n):
    m = [[0] * n for _ in range(n)]; r = cc = 0; dr, dc = 0, 1
    for k in range(1, n * n + 1):
        m[r][cc] = k; nr, nc = r + dr, cc + dc
        if not (0 <= nr < n and 0 <= nc < n) or m[nr][nc]: dr, dc = dc, -dr; nr, nc = r + dr, cc + dc
        r, cc = nr, nc
    return "\n".join("".join(f"{x:>3}" for x in row) for row in m)

def ref_bowling(s):
    w = list(map(int, s.split())); p = i = 0
    for _ in range(10):
        if w[i] == 10: p += 10 + w[i + 1] + w[i + 2]; i += 1
        elif w[i] + w[i + 1] == 10: p += 10 + w[i + 2]; i += 2
        else: p += w[i] + w[i + 1]; i += 2
    return f"Punkte: {p}"

def ref_mm(g, t):
    s = sum(1 for x, y in zip(g, t) if x == y)
    rg = [x for x, y in zip(g, t) if x != y]; ws = 0
    for x, y in zip(g, t):
        if x != y and y in rg: rg.remove(y); ws += 1
    return f"Schwarz: {s}, Weiß: {ws}"

def ref_rechnen(s):
    tok = s.split(); erg = 0; term = int(tok[0]); vz = "+"
    for i in range(1, len(tok), 2):
        op, z = tok[i], int(tok[i + 1])
        if op == "*": term *= z
        elif op == "/": term = int(term / z)
        else: erg += term if vz == "+" else -term; vz = op; term = z
    erg += term if vz == "+" else -term
    return f"Ergebnis: {erg}"

def ref_diamant(ch):
    n = ord(ch) - 65; z = []
    for i in list(range(n + 1)) + list(range(n - 1, -1, -1)):
        b = chr(65 + i)
        z.append(" " * (n - i) + (b if i == 0 else b + " " * (2 * i - 1) + b))
    return "\n".join(z)

def ref_sudoku(g):
    gr = [set(r) for r in g]; sp = [set(r[j] for r in g) for j in range(9)]
    bl = [set(g[r][cc] for r in range(br, br + 3) for cc in range(bc, bc + 3)) for br in (0, 3, 6) for bc in (0, 3, 6)]
    return "Alles korrekt." if all(x == set("123456789") for x in gr + sp + bl) else "Fehler gefunden."

def ref_text(zeilen):
    woerter = [w for z in zeilen for w in z.split()]
    lang = ""
    for w in woerter:
        k = re.sub(r"^[^\w]+|[^\w]+$", "", w)
        if len(k) > len(lang): lang = k
    return f"Zeilen: {len(zeilen)}\nWörter: {len(woerter)}\nBuchstaben: {sum(ch.isalpha() for z in zeilen for ch in z)}\nLängstes Wort: {lang}"

def ref_kaprekar(n):
    z = []; s = 0
    while True:
        d = f"{n:04d}"; auf = "".join(sorted(d)); ab = auf[::-1]; n = int(ab) - int(auf); s += 1
        z.append(f"{ab} - {auf} = {n:04d}")
        if n == 6174: break
    return "\n".join(z + [f"Schritte: {s}"])

MINEN = ["-*--\n----\n--*-\n----", "***\n*-*\n***", "*---*\n-----\n--*--", "----\n----", "*"]
LEBEN = ["-----\n--#--\n--#--\n--#--\n-----", "----\n-##-\n-##-\n----", "-#----\n--#---\n###---\n------\n------", "#"]
SUDOKU_OK = ["".join(str((r * 3 + r // 3 + s) % 9 + 1) for s in range(9)) for r in range(9)]
SUDOKU_SPALTE = [SUDOKU_OK[0][1] + SUDOKU_OK[0][0] + SUDOKU_OK[0][2:]] + SUDOKU_OK[1:]
SUDOKU_BLOCK = ["".join(str((r + s) % 9 + 1) for s in range(9)) for r in range(9)]
SUDOKU_DOPPELT = [SUDOKU_OK[0][:8] + SUDOKU_OK[0][0]] + SUDOKU_OK[1:]

# ============================================================== LEICHT (neu)
leicht_neu = [
a("fl13", "Eins für dich", "Texte & Entscheidungen",
  "Das Programm liest einen Namen ein und teilt gerecht. Bleibt die Eingabe leer, ist einfach „dich“ gemeint." +
  bsp("Anna    →  Eins für Anna, eins für mich.", "(leer)  →  Eins für dich, eins für mich."),
  c('''
    string name = Console.ReadLine()?.Trim();
    if (string.IsNullOrEmpty(name))
        name = "dich";
    Console.WriteLine($"Eins für {name}, eins für mich.");
  '''),
  "Prüfe zuerst, ob überhaupt etwas eingegeben wurde, und setz erst dann den Satz zusammen.",
  [t(["Anna"], "Eins für Anna, eins für mich."), t([""], "Eins für dich, eins für mich."), t(["Mehmet"], "Eins für Mehmet, eins für mich.")],
  falsch=[c('''
    string name = Console.ReadLine();
    Console.WriteLine($"Eins für {name}, eins für mich.");
  ''')]),

a("fl14", "Eintritt im Zoo", "Entscheidungen",
  "Im Zoo gelten diese Preise: Kinder unter 4 Jahren sind frei, bis einschließlich 15 Jahre kostet es 8 €, Erwachsene zahlen 15 € und ab 65 Jahren 11 €. "
  "Das Programm liest das Alter ein und nennt den Eintritt. " + FRAGE +
  bsp("3   →  Eintritt: frei", "4   →  Eintritt: 8 €", "40  →  Eintritt: 15 €", "65  →  Eintritt: 11 €"),
  c('''
    Console.Write("Alter: ");
    int alter = int.Parse(Console.ReadLine());
    if (alter < 4)
        Console.WriteLine("Eintritt: frei");
    else if (alter <= 15)
        Console.WriteLine("Eintritt: 8 €");
    else if (alter < 65)
        Console.WriteLine("Eintritt: 15 €");
    else
        Console.WriteLine("Eintritt: 11 €");
  '''),
  "Geh die Altersgruppen der Reihe nach von jung nach alt durch und achte genau auf die Grenzen.",
  [t([3], "Eintritt: frei"), t([4], "Eintritt: 8 €"), t([15], "Eintritt: 8 €"), t([16], "Eintritt: 15 €"),
   t([64], "Eintritt: 15 €"), t([65], "Eintritt: 11 €"), t([90], "Eintritt: 11 €"), t([0], "Eintritt: frei")],
  falsch=[c('''
    int alter = int.Parse(Console.ReadLine());
    if (alter <= 4) Console.WriteLine("Eintritt: frei");
    else if (alter <= 15) Console.WriteLine("Eintritt: 8 €");
    else if (alter < 65) Console.WriteLine("Eintritt: 15 €");
    else Console.WriteLine("Eintritt: 11 €");
  '''), c('''
    int alter = int.Parse(Console.ReadLine());
    if (alter < 4) Console.WriteLine("Eintritt: frei");
    else if (alter < 15) Console.WriteLine("Eintritt: 8 €");
    else if (alter <= 65) Console.WriteLine("Eintritt: 15 €");
    else Console.WriteLine("Eintritt: 11 €");
  ''')]),

a("fl15", "Handytarif", "Rechnen & Entscheidungen",
  "Ein Handytarif kostet 4,99 € im Monat, 100 Gesprächsminuten sind inklusive. Jede weitere Minute kostet 9 Cent. "
  "Das Programm liest die telefonierten Minuten ein und gibt den Rechnungsbetrag mit zwei Nachkommastellen aus. " + FRAGE +
  bsp("80   →  Rechnung: 4,99 €", "150  →  Rechnung: 9,49 €"),
  c('''
    Console.Write("Minuten: ");
    int minuten = int.Parse(Console.ReadLine());
    decimal betrag = 4.99m;
    if (minuten > 100)
        betrag += (minuten - 100) * 0.09m;
    Console.WriteLine($"Rechnung: {betrag:F2} €");
  '''),
  "Nur die Minuten über der Freigrenze kosten extra. Für Geldbeträge gibt es einen Datentyp, der Kommazahlen genau speichert.",
  [t([80], "Rechnung: 4,99 €"), t([150], "Rechnung: 9,49 €"), t([0], "Rechnung: 4,99 €"), t([100], "Rechnung: 4,99 €"),
   t([101], "Rechnung: 5,08 €"), t([1000], "Rechnung: 85,99 €")],
  falsch=[c('''
    int minuten = int.Parse(Console.ReadLine());
    decimal betrag = 4.99m + minuten * 0.09m;
    Console.WriteLine($"Rechnung: {betrag:F2} €");
  ''')]),

a("fl16", "BMI-Rechner", "Rechnen & Entscheidungen",
  "Der Body-Mass-Index ist das Gewicht in Kilogramm geteilt durch das Quadrat der Körpergröße in Metern. Das Programm liest das Gewicht (kg) und die Größe (cm) ein, "
  "gibt den BMI mit einer Nachkommastelle aus und ordnet ihn ein: unter 18,5 Untergewicht, unter 25 Normalgewicht, unter 30 Übergewicht, sonst Adipositas. " + FRAGEN +
  bsp("70 kg, 175 cm  →  BMI: 22,9", "                  Einstufung: Normalgewicht"),
  c('''
    Console.Write("Gewicht in kg: ");
    int kg = int.Parse(Console.ReadLine());
    Console.Write("Größe in cm: ");
    int cm = int.Parse(Console.ReadLine());
    double meter = cm / 100.0;
    double bmi = kg / (meter * meter);
    Console.WriteLine($"BMI: {bmi:F1}");
    if (bmi < 18.5)
        Console.WriteLine("Einstufung: Untergewicht");
    else if (bmi < 25)
        Console.WriteLine("Einstufung: Normalgewicht");
    else if (bmi < 30)
        Console.WriteLine("Einstufung: Übergewicht");
    else
        Console.WriteLine("Einstufung: Adipositas");
  '''),
  "Wandle die Zentimeter zuerst in Meter um. Vorsicht: Teilst du zwei ganze Zahlen, fallen die Nachkommastellen weg.",
  [t([70, 175], ref_bmi(70, 175)), t([50, 180], ref_bmi(50, 180)), t([90, 180], ref_bmi(90, 180)), t([120, 170], ref_bmi(120, 170)),
   t([62, 160], ref_bmi(62, 160))],
  falsch=[c('''
    int kg = int.Parse(Console.ReadLine());
    int cm = int.Parse(Console.ReadLine());
    int meter = cm / 100;
    double bmi = kg / (meter * meter);
    Console.WriteLine($"BMI: {bmi:F1}");
    if (bmi < 18.5) Console.WriteLine("Einstufung: Untergewicht");
    else if (bmi < 25) Console.WriteLine("Einstufung: Normalgewicht");
    else if (bmi < 30) Console.WriteLine("Einstufung: Übergewicht");
    else Console.WriteLine("Einstufung: Adipositas");
  ''')]),

a("fl17", "Dreiecksprüfer", "Entscheidungen",
  "Das Programm liest drei Seitenlängen (ganze Zahlen) ein und sagt, was für ein Dreieck daraus entsteht. Lassen sich die drei Seiten nicht zu einem echten Dreieck "
  "zusammenlegen, meldet es „Kein Dreieck“. Das gilt auch, wenn das Dreieck völlig flach wäre. " + FRAGEN +
  bsp("3, 3, 3  →  Gleichseitiges Dreieck", "5, 3, 3  →  Gleichschenkliges Dreieck", "3, 4, 5  →  Allgemeines Dreieck", "1, 2, 3  →  Kein Dreieck"),
  c('''
    int a = int.Parse(Console.ReadLine());
    int b = int.Parse(Console.ReadLine());
    int c = int.Parse(Console.ReadLine());
    if (a <= 0 || b <= 0 || c <= 0 || a + b <= c || a + c <= b || b + c <= a)
        Console.WriteLine("Kein Dreieck");
    else if (a == b && b == c)
        Console.WriteLine("Gleichseitiges Dreieck");
    else if (a == b || b == c || a == c)
        Console.WriteLine("Gleichschenkliges Dreieck");
    else
        Console.WriteLine("Allgemeines Dreieck");
  '''),
  "Ein Dreieck gibt es nur, wenn jede Seite kürzer ist als die beiden anderen zusammen. Prüfe das zuerst.",
  [t(x, ref_dreieck(*x)) for x in [(3, 3, 3), (3, 3, 5), (5, 3, 3), (3, 5, 3), (3, 4, 5), (1, 2, 3), (1, 1, 5), (2, 5, 5), (0, 0, 0)]],
  falsch=[c('''
    int a = int.Parse(Console.ReadLine());
    int b = int.Parse(Console.ReadLine());
    int c = int.Parse(Console.ReadLine());
    if (a == b && b == c) Console.WriteLine("Gleichseitiges Dreieck");
    else if (a == b || b == c || a == c) Console.WriteLine("Gleichschenkliges Dreieck");
    else Console.WriteLine("Allgemeines Dreieck");
  '''), c('''
    int a = int.Parse(Console.ReadLine());
    int b = int.Parse(Console.ReadLine());
    int c = int.Parse(Console.ReadLine());
    if (a + b <= c || a + c <= b || b + c <= a) Console.WriteLine("Kein Dreieck");
    else if (a == b && b == c) Console.WriteLine("Gleichseitiges Dreieck");
    else if (a == b) Console.WriteLine("Gleichschenkliges Dreieck");
    else Console.WriteLine("Allgemeines Dreieck");
  ''')]),

a("fl18", "Sparschwein", "Rechnen",
  "Du sparst für ein Ziel und wirfst jeden Monat denselben Betrag ins Sparschwein. Das Programm liest zuerst den Zielbetrag und dann den Monatsbetrag ein "
  "(beides ganze Euro) und gibt aus, nach wie vielen Monaten das Ziel erreicht oder überschritten ist. " + FRAGEN +
  bsp("100 €, 15 € pro Monat  →  Monate bis zum Ziel: 7", "60 €, 20 € pro Monat   →  Monate bis zum Ziel: 3"),
  c('''
    Console.Write("Ziel: ");
    int ziel = int.Parse(Console.ReadLine());
    Console.Write("Pro Monat: ");
    int rate = int.Parse(Console.ReadLine());
    int monate = 0;
    int gespart = 0;
    while (gespart < ziel)
    {
        gespart += rate;
        monate++;
    }
    Console.WriteLine($"Monate bis zum Ziel: {monate}");
  '''),
  "Auch ein angefangener Monat zählt: Fehlt am Ende noch ein Rest, brauchst du einen Monat mehr.",
  [t([100, 15], "Monate bis zum Ziel: 7"), t([60, 20], "Monate bis zum Ziel: 3"), t([10, 50], "Monate bis zum Ziel: 1"),
   t([1000, 1], "Monate bis zum Ziel: 1000"), t([99, 33], "Monate bis zum Ziel: 3"), t([250, 40], "Monate bis zum Ziel: 7")],
  falsch=[c('''
    int ziel = int.Parse(Console.ReadLine());
    int rate = int.Parse(Console.ReadLine());
    Console.WriteLine($"Monate bis zum Ziel: {ziel / rate}");
  ''')]),

a("fl19", "Stellen zählen", "Zahlen & Texte",
  "Das Programm liest eine ganze Zahl ein und gibt aus, wie viele Ziffern sie hat. Ein Minuszeichen ist keine Ziffer. " + FRAGE +
  bsp("2026  →  Stellen: 4", "-250  →  Stellen: 3", "0     →  Stellen: 1"),
  c('''
    Console.Write("Zahl: ");
    int zahl = Math.Abs(int.Parse(Console.ReadLine()));
    int stellen = 1;
    while (zahl >= 10)
    {
        zahl /= 10;
        stellen++;
    }
    Console.WriteLine($"Stellen: {stellen}");
  '''),
  "Überleg dir, was mit einer Zahl passiert, wenn du sie immer wieder durch 10 teilst. Und was machst du mit dem Vorzeichen?",
  [t([7], "Stellen: 1"), t([2026], "Stellen: 4"), t([-250], "Stellen: 3"), t([0], "Stellen: 1"), t([1000000], "Stellen: 7"), t([-5], "Stellen: 1")],
  falsch=[c('''
    string eingabe = Console.ReadLine();
    Console.WriteLine($"Stellen: {eingabe.Length}");
  ''')]),

a("fl20", "Spiegelzahl", "Zahlen",
  "Das Programm liest eine ganze Zahl (0 oder größer) ein und gibt ihre Ziffern in umgekehrter Reihenfolge als Zahl aus. Führende Nullen fallen dabei weg. " + FRAGE +
  bsp("1234  →  Gespiegelt: 4321", "1200  →  Gespiegelt: 21"),
  c('''
    Console.Write("Zahl: ");
    int zahl = int.Parse(Console.ReadLine());
    int gespiegelt = 0;
    while (zahl > 0)
    {
        gespiegelt = gespiegelt * 10 + zahl % 10;
        zahl /= 10;
    }
    Console.WriteLine($"Gespiegelt: {gespiegelt}");
  '''),
  "Die letzte Ziffer einer Zahl bekommst du mit dem Rest beim Teilen durch 10.",
  [t([1234], "Gespiegelt: 4321"), t([1200], "Gespiegelt: 21"), t([7], "Gespiegelt: 7"), t([90210], "Gespiegelt: 1209"), t([0], "Gespiegelt: 0"),
   t([1000001], "Gespiegelt: 1000001")],
  falsch=[c('''
    int zahl = int.Parse(Console.ReadLine());
    int gespiegelt = 0;
    while (zahl > 0)
    {
        gespiegelt += zahl % 10;
        zahl /= 10;
    }
    Console.WriteLine($"Gespiegelt: {gespiegelt}");
  ''')]),

a("fl21", "Bilderrahmen", "Schleifen",
  "Das Programm liest erst die Breite, dann die Höhe ein (beide mindestens 1) und zeichnet einen Rahmen aus `#`. Innen bleibt der Rahmen leer. " + NUR +
  bsp("5, 3  →  #####", "         #   #", "         #####"),
  c('''
    int breite = int.Parse(Console.ReadLine());
    int hoehe = int.Parse(Console.ReadLine());
    for (int zeile = 0; zeile < hoehe; zeile++)
    {
        if (zeile == 0 || zeile == hoehe - 1 || breite == 1)
            Console.WriteLine(new string('#', breite));
        else
            Console.WriteLine("#" + new string(' ', breite - 2) + "#");
    }
  '''),
  "Die erste und die letzte Zeile sind voll, alle anderen haben nur am Rand ein Zeichen.",
  [t(x, ref_rahmen(*x)) for x in [(5, 3), (2, 2), (4, 1), (1, 4), (6, 5)]], vergleich="exact",
  falsch=[c('''
    int breite = int.Parse(Console.ReadLine());
    int hoehe = int.Parse(Console.ReadLine());
    for (int zeile = 0; zeile < hoehe; zeile++)
        Console.WriteLine(new string('#', breite));
  ''')]),

a("fl22", "Quadrat-Differenz", "Schleifen & Rechnen",
  "Für eine Zahl n rechnet das Programm zweierlei aus: das Quadrat der Summe 1 + 2 + … + n und die Summe der Quadrate 1² + 2² + … + n². Danach gibt es den Unterschied aus. " + FRAGE +
  bsp("10  →  Quadrat der Summe: 3025", "        Summe der Quadrate: 385", "        Differenz: 2640"),
  c('''
    Console.Write("n: ");
    int n = int.Parse(Console.ReadLine());
    long summe = 0;
    long quadrate = 0;
    for (int i = 1; i <= n; i++)
    {
        summe += i;
        quadrate += (long)i * i;
    }
    Console.WriteLine($"Quadrat der Summe: {summe * summe}");
    Console.WriteLine($"Summe der Quadrate: {quadrate}");
    Console.WriteLine($"Differenz: {summe * summe - quadrate}");
  '''),
  "Sammle beide Summen gleichzeitig in zwei eigenen Variablen. Das Quadrieren der ersten Summe kommt erst ganz am Ende.",
  [t([n], ref_quad(n)) for n in (10, 1, 5, 100)],
  falsch=[c('''
    int n = int.Parse(Console.ReadLine());
    long summe = 0, quadrate = 0;
    for (int i = 1; i <= n; i++) { summe += i * i; quadrate += i * i; }
    Console.WriteLine($"Quadrat der Summe: {summe}");
    Console.WriteLine($"Summe der Quadrate: {quadrate}");
    Console.WriteLine($"Differenz: {summe - quadrate}");
  ''')]),

a("fl23", "DNA-Vergleich", "Texte",
  "Zwei DNA-Stränge aus den Buchstaben A, C, G und T werden nacheinander eingegeben. Das Programm zählt, an wie vielen Stellen sich die beiden unterscheiden. "
  "Sind sie verschieden lang, ist kein Vergleich möglich. " + FRAGEN +
  bsp("GGACG und GGTCA  →  Unterschiede: 2", "AGT und AGTC     →  Die Stränge sind unterschiedlich lang."),
  c('''
    string a = Console.ReadLine().Trim();
    string b = Console.ReadLine().Trim();
    if (a.Length != b.Length)
    {
        Console.WriteLine("Die Stränge sind unterschiedlich lang.");
    }
    else
    {
        int unterschiede = 0;
        for (int i = 0; i < a.Length; i++)
        {
            if (a[i] != b[i])
                unterschiede++;
        }
        Console.WriteLine($"Unterschiede: {unterschiede}");
    }
  '''),
  "Vergleiche die beiden Texte Buchstabe für Buchstabe an derselben Position.",
  [t(x, ref_dna(*x)) for x in [("GGACG", "GGTCA"), ("AGT", "AGTC"), ("A", "A"), ("GAGCCTACTAACGGGAT", "CATCGTAATGACGGCCT"), ("ACGT", "TGCA")]],
  falsch=[c('''
    string a = Console.ReadLine();
    string b = Console.ReadLine();
    int unterschiede = 0;
    for (int i = 0; i < Math.Min(a.Length, b.Length); i++)
        if (a[i] != b[i]) unterschiede++;
    Console.WriteLine($"Unterschiede: {unterschiede}");
  ''')]),

a("fl24", "Wecker stellen", "Rechnen & Texte",
  "Das Programm liest eine Uhrzeit im Format `HH:MM` und danach eine Anzahl Minuten ein. Es gibt aus, wie spät es nach dieser Zeit ist, wieder im Format `HH:MM`. "
  "Über Mitternacht geht es einfach am nächsten Tag weiter. " + FRAGEN +
  bsp("08:00 und 90  →  Neue Uhrzeit: 09:30", "23:50 und 25  →  Neue Uhrzeit: 00:15"),
  c('''
    Console.Write("Uhrzeit: ");
    string[] teile = Console.ReadLine().Split(':');
    Console.Write("Minuten: ");
    int dazu = int.Parse(Console.ReadLine());
    int minuten = int.Parse(teile[0]) * 60 + int.Parse(teile[1]) + dazu;
    minuten %= 24 * 60;
    Console.WriteLine($"Neue Uhrzeit: {minuten / 60:D2}:{minuten % 60:D2}");
  '''),
  "Rechne alles in Minuten seit Mitternacht um. Ein Tag hat 1440 Minuten, was darüber hinausgeht, fängt wieder bei null an.",
  [t(x, ref_wecker(*x)) for x in [("08:00", 90), ("23:50", 25), ("12:34", 0), ("10:00", 1440), ("22:15", 200), ("06:45", 3000)]],
  falsch=[c('''
    string[] teile = Console.ReadLine().Split(':');
    int dazu = int.Parse(Console.ReadLine());
    int minuten = int.Parse(teile[0]) * 60 + int.Parse(teile[1]) + dazu;
    Console.WriteLine($"Neue Uhrzeit: {minuten / 60:D2}:{minuten % 60:D2}");
  ''')]),

a("fl25", "Schnapszahl", "Texte & Entscheidungen",
  "Eine Schnapszahl hat mindestens zwei Stellen, und alle Ziffern sind gleich. Das Programm liest eine natürliche Zahl ein und sagt, ob es eine ist. " + FRAGE +
  bsp("777   →  Schnapszahl: ja", "7     →  Schnapszahl: nein", "1211  →  Schnapszahl: nein"),
  c('''
    Console.Write("Zahl: ");
    string zahl = Console.ReadLine().Trim();
    bool gleich = zahl.Length >= 2;
    foreach (char ziffer in zahl)
    {
        if (ziffer != zahl[0])
            gleich = false;
    }
    Console.WriteLine(gleich ? "Schnapszahl: ja" : "Schnapszahl: nein");
  '''),
  "Vergleiche jede Ziffer mit der ersten. Und denk an die Mindestlänge.",
  [t([777], "Schnapszahl: ja"), t([11], "Schnapszahl: ja"), t([7], "Schnapszahl: nein"), t([1211], "Schnapszahl: nein"),
   t([99999], "Schnapszahl: ja"), t([10], "Schnapszahl: nein")],
  falsch=[c('''
    string zahl = Console.ReadLine().Trim();
    bool gleich = true;
    foreach (char ziffer in zahl) if (ziffer != zahl[0]) gleich = false;
    Console.WriteLine(gleich ? "Schnapszahl: ja" : "Schnapszahl: nein");
  '''), c('''
    string zahl = Console.ReadLine().Trim();
    Console.WriteLine(zahl.Length >= 2 && zahl[0] == zahl[zahl.Length - 1] ? "Schnapszahl: ja" : "Schnapszahl: nein");
  ''')]),

a("fl26", "Balkendiagramm", "Schleifen",
  "Das Programm liest Zahlen von 1 bis 20 ein, bis eine leere Zeile kommt. Für jede Zahl zeichnet es eine Zeile mit der Zahl und einem Balken aus genau so vielen Sternen. " + NUR +
  bsp("3, 5, 1  →  3 | ***", "            5 | *****", "            1 | *"),
  c('''
    while (true)
    {
        string zeile = Console.ReadLine();
        if (string.IsNullOrWhiteSpace(zeile))
            break;
        int n = int.Parse(zeile);
        Console.WriteLine($"{n} | {new string('*', n)}");
    }
  '''),
  "Lies so lange weiter, bis die Zeile leer ist. Jede Zahl wird sofort zu einer Ausgabezeile.",
  [t([3, 5, 1, ""], "3 | ***\n5 | *****\n1 | *"), t([10, ""], "10 | **********"), t([2, 2, 20, ""], "2 | **\n2 | **\n20 | ********************")],
  vergleich="exact",
  falsch=[c('''
    while (true)
    {
        string zeile = Console.ReadLine();
        if (string.IsNullOrWhiteSpace(zeile)) break;
        int n = int.Parse(zeile);
        Console.WriteLine($"{n} | {new string('*', n + 1)}");
    }
  ''')]),
]

# ============================================================== MITTEL (neu)
mittel_neu = [
a("fm13", "Wechselgeld", "Rechnen & Schleifen",
  "An der Kasse liest das Programm den Preis und den gegebenen Betrag ein (in Euro, mit Komma). Es gibt das Rückgeld aus und zerlegt es in möglichst wenige Scheine und Münzen "
  "(50 €, 20 €, 10 €, 5 €, 2 €, 1 €, 50 Cent, 20 Cent, 10 Cent, 5 Cent, 2 Cent, 1 Cent), vom größten zum kleinsten. Reicht das Geld nicht, sagt es das. " + FRAGEN +
  bsp("10,70 und 20  →  Rückgeld: 9,30 €", "                 1 × 5 €", "                 2 × 2 €", "                 1 × 20 Cent", "                 1 × 10 Cent"),
  c('''
    Console.Write("Preis: ");
    decimal preis = decimal.Parse(Console.ReadLine());
    Console.Write("Gegeben: ");
    decimal gegeben = decimal.Parse(Console.ReadLine());
    if (gegeben < preis)
    {
        Console.WriteLine("Das Geld reicht nicht.");
        return;
    }
    Console.WriteLine($"Rückgeld: {gegeben - preis:F2} €");
    int rest = (int)((gegeben - preis) * 100);
    int[] werte = { 5000, 2000, 1000, 500, 200, 100, 50, 20, 10, 5, 2, 1 };
    foreach (int wert in werte)
    {
        int anzahl = rest / wert;
        if (anzahl > 0)
        {
            string name = wert >= 100 ? $"{wert / 100} €" : $"{wert} Cent";
            Console.WriteLine($"{anzahl} × {name}");
            rest %= wert;
        }
    }
  '''),
  "Rechne das Rückgeld in ganze Cent um, dann rechnet es sich ohne Rundungsfehler. Nimm von jedem Wert so viele Stücke, wie hineinpassen, und mach mit dem Rest weiter.",
  [t(["10,70", "20"], ref_wechsel("10,70", "20")), t(["3,99", "5"], ref_wechsel("3,99", "5")), t(["12", "12"], ref_wechsel("12", "12")),
   t(["50", "20"], ref_wechsel("50", "20")), t(["0,01", "100"], ref_wechsel("0,01", "100"))],
  falsch=[c('''
    decimal preis = decimal.Parse(Console.ReadLine());
    decimal gegeben = decimal.Parse(Console.ReadLine());
    if (gegeben < preis) { Console.WriteLine("Das Geld reicht nicht."); return; }
    Console.WriteLine($"Rückgeld: {gegeben - preis:F2} €");
    int rest = (int)((gegeben - preis) * 100);
    int[] werte = { 5000, 2000, 1000, 500, 200, 100, 50, 20, 10, 5, 2, 1 };
    foreach (int wert in werte)
        while (rest >= wert)
        {
            Console.WriteLine("1 × " + (wert >= 100 ? $"{wert / 100} €" : $"{wert} Cent"));
            rest -= wert;
        }
  ''')]),

a("fm14", "Zahlenpyramide", "Schleifen",
  "Das Programm liest eine Höhe von 1 bis 9 ein und baut eine Zahlenpyramide. In jeder Zeile zählen die Ziffern bis zur Zeilennummer hinauf und wieder hinunter, "
  "ohne Leerzeichen dazwischen. Die Pyramide steht mittig, die unterste Zeile beginnt ganz links. " + NUR +
  bsp("4  →     1", "        121", "       12321", "      1234321"),
  c('''
    int hoehe = int.Parse(Console.ReadLine());
    for (int zeile = 1; zeile <= hoehe; zeile++)
    {
        string text = new string(' ', hoehe - zeile);
        for (int i = 1; i <= zeile; i++)
            text += i;
        for (int i = zeile - 1; i >= 1; i--)
            text += i;
        Console.WriteLine(text);
    }
  '''),
  "Jede Zeile besteht aus drei Teilen: Leerzeichen davor, ein Teil, der hinaufzählt, und einer, der wieder hinunterzählt.",
  [t([h], ref_zahlenpyramide(h)) for h in (4, 1, 6, 9)], vergleich="exact",
  falsch=[c('''
    int hoehe = int.Parse(Console.ReadLine());
    for (int zeile = 1; zeile <= hoehe; zeile++)
    {
        string text = new string(' ', hoehe - zeile);
        for (int i = 1; i <= zeile; i++) text += i;
        Console.WriteLine(text);
    }
  ''')]),

a("fm15", "Pangramm", "Texte",
  "Ein Pangramm ist ein Satz, in dem jeder Buchstabe von A bis Z mindestens einmal vorkommt. Groß- und Kleinschreibung spielt keine Rolle, Umlaute und ß werden nicht gebraucht. "
  "Das Programm liest einen Satz ein und sagt, ob er ein Pangramm ist." +
  bsp("Franz jagt im komplett verwahrlosten Taxi quer durch Bayern  →  Pangramm: ja", "Hallo Welt  →  Pangramm: nein"),
  c('''
    string satz = Console.ReadLine().ToLower();
    bool alle = true;
    for (char buchstabe = 'a'; buchstabe <= 'z'; buchstabe++)
    {
        if (!satz.Contains(buchstabe))
            alle = false;
    }
    Console.WriteLine(alle ? "Pangramm: ja" : "Pangramm: nein");
  '''),
  "Geh das Alphabet Buchstabe für Buchstabe durch und schau, ob jeder im Satz vorkommt. Vorher alles in eine Schreibweise bringen.",
  [t([s], ref_pangramm(s)) for s in ["Franz jagt im komplett verwahrlosten Taxi quer durch Bayern", "Hallo Welt",
   "The quick brown fox jumps over the lazy dog", "Zwölf Boxkämpfer jagen Viktor quer über den großen Sylter Deich",
   "abcdefghijklmnopqrstuvwxy", "Jörg fährt 12 Kilometer mit dem Quad, Zoë läuft barfuß!"]],
  falsch=[c('''
    string satz = Console.ReadLine();
    bool alle = true;
    for (char buchstabe = 'a'; buchstabe <= 'z'; buchstabe++)
        if (!satz.Contains(buchstabe)) alle = false;
    Console.WriteLine(alle ? "Pangramm: ja" : "Pangramm: nein");
  '''), c('''
    string satz = Console.ReadLine().ToLower();
    Console.WriteLine(satz.Distinct().Count() >= 26 ? "Pangramm: ja" : "Pangramm: nein");
  ''')]),

a("fm16", "Isogramm", "Texte",
  "In einem Isogramm kommt kein Buchstabe doppelt vor. Groß- und Kleinschreibung zählt dabei gleich, Leerzeichen und Bindestriche werden nicht mitgezählt. "
  "Das Programm liest ein Wort oder eine Wortgruppe ein und sagt, ob es ein Isogramm ist." +
  bsp("Zwickel       →  Isogramm: ja", "Alpha         →  Isogramm: nein", "six-year-old  →  Isogramm: ja"),
  c('''
    string text = Console.ReadLine().ToLower();
    List<char> gesehen = new List<char>();
    bool isogramm = true;
    foreach (char zeichen in text)
    {
        if (!char.IsLetter(zeichen))
            continue;
        if (gesehen.Contains(zeichen))
            isogramm = false;
        gesehen.Add(zeichen);
    }
    Console.WriteLine(isogramm ? "Isogramm: ja" : "Isogramm: nein");
  '''),
  "Merk dir jeden Buchstaben, den du schon gesehen hast. Taucht einer ein zweites Mal auf, ist die Sache klar.",
  [t([s], ref_isogramm(s)) for s in ["Zwickel", "Alpha", "six-year-old", "Hallo", "Blitz-Quark", "Ein Tag", "Dermatoglyphics", "Anna"]],
  falsch=[c('''
    string text = Console.ReadLine();
    Console.WriteLine(text.Distinct().Count() == text.Length ? "Isogramm: ja" : "Isogramm: nein");
  '''), c('''
    string text = Console.ReadLine().ToLower();
    Console.WriteLine(text.Distinct().Count() == text.Length ? "Isogramm: ja" : "Isogramm: nein");
  ''')]),

a("fm17", "Armstrong-Zahl", "Zahlen",
  "Eine Armstrong-Zahl ist gleich der Summe ihrer Ziffern, wobei jede Ziffer hoch der Anzahl der Stellen genommen wird. Beispiel: 153 = 1³ + 5³ + 3³. "
  "Das Programm liest eine natürliche Zahl ein und sagt, ob sie eine Armstrong-Zahl ist." +
  bsp("153   →  Armstrong-Zahl: ja", "154   →  Armstrong-Zahl: nein", "9474  →  Armstrong-Zahl: ja"),
  c('''
    string text = Console.ReadLine().Trim();
    int zahl = int.Parse(text);
    long summe = 0;
    foreach (char ziffer in text)
    {
        summe += (long)Math.Pow(ziffer - '0', text.Length);
    }
    Console.WriteLine(summe == zahl ? "Armstrong-Zahl: ja" : "Armstrong-Zahl: nein");
  '''),
  "Du brauchst zwei Dinge: die einzelnen Ziffern und wie viele es sind. Beides bekommst du bequem, wenn du die Zahl als Text betrachtest.",
  [t([n], ref_armstrong(n)) for n in (153, 154, 9, 10, 9474, 9475, 370, 0)],
  falsch=[c('''
    string text = Console.ReadLine().Trim();
    int zahl = int.Parse(text);
    int summe = 0;
    foreach (char ziffer in text) summe += (ziffer - '0') * (ziffer - '0') * (ziffer - '0');
    Console.WriteLine(summe == zahl ? "Armstrong-Zahl: ja" : "Armstrong-Zahl: nein");
  ''')]),

a("fm18", "Vollkommene Zahlen", "Zahlen & Schleifen",
  "Addiert man alle Teiler einer Zahl außer der Zahl selbst, ist das Ergebnis gleich der Zahl (vollkommen), größer (abundant) oder kleiner (defizient). "
  "Das Programm liest eine Zahl ab 1 ein und ordnet sie ein. Beispiel: Die Teiler von 6 sind 1, 2 und 3, zusammen 6." +
  bsp("6   →  Einordnung: vollkommen", "12  →  Einordnung: abundant", "8   →  Einordnung: defizient"),
  c('''
    int zahl = int.Parse(Console.ReadLine());
    int summe = 0;
    for (int teiler = 1; teiler < zahl; teiler++)
    {
        if (zahl % teiler == 0)
            summe += teiler;
    }
    if (summe == zahl)
        Console.WriteLine("Einordnung: vollkommen");
    else if (summe > zahl)
        Console.WriteLine("Einordnung: abundant");
    else
        Console.WriteLine("Einordnung: defizient");
  '''),
  "Probier alle möglichen Teiler unterhalb der Zahl durch. Ob einer passt, verrät der Rest beim Teilen.",
  [t([n], ref_vollkommen(n)) for n in (6, 12, 8, 28, 1, 13, 496, 945)],
  falsch=[c('''
    int zahl = int.Parse(Console.ReadLine());
    int summe = 0;
    for (int teiler = 1; teiler <= zahl; teiler++) if (zahl % teiler == 0) summe += teiler;
    if (summe == zahl) Console.WriteLine("Einordnung: vollkommen");
    else if (summe > zahl) Console.WriteLine("Einordnung: abundant");
    else Console.WriteLine("Einordnung: defizient");
  ''')]),

a("fm19", "Scrabble-Punkte", "Texte",
  "Beim Scrabble bringt jeder Buchstabe Punkte. Das Programm liest ein Wort ein und gibt die Summe aus. Groß- und Kleinschreibung zählt gleich. Die Punkte (deutsche Ausgabe):" +
  bsp("1 Punkt:    E N S I R T U A D", "2 Punkte:   H G L O", "3 Punkte:   M B W Z", "4 Punkte:   C F K P", "6 Punkte:   Ä J Ü V",
      "8 Punkte:   Ö X", "10 Punkte:  Q Y", "", "Hallo  →  Punkte: 9"),
  c('''
    string wort = Console.ReadLine().Trim();
    int punkte = 0;
    foreach (char zeichen in wort.ToUpper())
    {
        punkte += Wert(zeichen);
    }
    Console.WriteLine($"Punkte: {punkte}");

    static int Wert(char b)
    {
        if ("ENSIRTUAD".Contains(b)) return 1;
        if ("HGLO".Contains(b)) return 2;
        if ("MBWZ".Contains(b)) return 3;
        if ("CFKP".Contains(b)) return 4;
        if ("ÄJÜV".Contains(b)) return 6;
        if ("ÖX".Contains(b)) return 8;
        if ("QY".Contains(b)) return 10;
        return 0;
    }
  '''),
  "Bring das Wort zuerst in eine einheitliche Schreibweise. Dann brauchst du für jeden Buchstaben nur noch seinen Wert aus der Tabelle.",
  [t([w], ref_scrabble(w)) for w in ["Hallo", "Quiz", "Käse", "xylophon", "Öl", "Programmieren"]],
  falsch=[c('''
    string wort = Console.ReadLine().Trim();
    int punkte = 0;
    foreach (char b in wort)
    {
        if ("ENSIRTUAD".Contains(b)) punkte += 1;
        else if ("HGLO".Contains(b)) punkte += 2;
        else if ("MBWZ".Contains(b)) punkte += 3;
        else if ("CFKP".Contains(b)) punkte += 4;
        else if ("ÄJÜV".Contains(b)) punkte += 6;
        else if ("ÖX".Contains(b)) punkte += 8;
        else if ("QY".Contains(b)) punkte += 10;
    }
    Console.WriteLine($"Punkte: {punkte}");
  ''')]),

a("fm20", "Mürrischer Teenager", "Texte & Entscheidungen",
  "Lea ist 15 und antwortet auf alles mit einem von fünf Sätzen. Das Programm liest, was man zu ihr sagt, und gibt ihre Antwort aus:\n\n"
  "- Nichts gesagt (leer oder nur Leerzeichen): „Na gut, dann eben nicht.“\n"
  "- Eine Frage, komplett in Großbuchstaben gebrüllt: „Chill mal, ich denk ja schon nach!“\n"
  "- Sonst etwas Gebrülltes, also mit Buchstaben, die alle groß sind: „Hey, nicht so laut!“\n"
  "- Eine normale Frage, erkennbar am Fragezeichen am Ende: „Klar.“\n"
  "- Alles andere: „Ist mir egal.“" +
  bsp("Wie geht's?            →  Klar.", "RÄUM DEIN ZIMMER AUF!  →  Hey, nicht so laut!", "1, 2, 3                →  Ist mir egal."),
  c('''
    string satz = (Console.ReadLine() ?? "").Trim();
    bool frage = satz.EndsWith("?");
    bool hatBuchstaben = false;
    foreach (char z in satz)
        if (char.IsLetter(z)) hatBuchstaben = true;
    bool laut = hatBuchstaben && satz == satz.ToUpper();

    if (satz == "")
        Console.WriteLine("Na gut, dann eben nicht.");
    else if (laut && frage)
        Console.WriteLine("Chill mal, ich denk ja schon nach!");
    else if (laut)
        Console.WriteLine("Hey, nicht so laut!");
    else if (frage)
        Console.WriteLine("Klar.");
    else
        Console.WriteLine("Ist mir egal.");
  '''),
  "Bestimme zuerst ein paar Eigenschaften des Satzes (leer? Frage? gebrüllt?) und entscheide dann in der richtigen Reihenfolge. Ein Satz ganz ohne Buchstaben kann nicht gebrüllt sein.",
  [t([s], ref_teen(s)) for s in ["Wie geht's?", "RÄUM DEIN ZIMMER AUF!", "WARUM?", "", "   ", "Okay.", "1, 2, 3?", "1, 2, 3", "Hast du Zeit?   ", "OK"]],
  falsch=[c('''
    string satz = (Console.ReadLine() ?? "").Trim();
    bool frage = satz.EndsWith("?");
    bool laut = satz == satz.ToUpper();
    if (satz == "") Console.WriteLine("Na gut, dann eben nicht.");
    else if (laut && frage) Console.WriteLine("Chill mal, ich denk ja schon nach!");
    else if (laut) Console.WriteLine("Hey, nicht so laut!");
    else if (frage) Console.WriteLine("Klar.");
    else Console.WriteLine("Ist mir egal.");
  ''')]),

a("fm21", "ggT und kgV", "Zahlen & Schleifen",
  "Das Programm liest zwei positive ganze Zahlen ein und gibt ihren größten gemeinsamen Teiler (ggT) und ihr kleinstes gemeinsames Vielfaches (kgV) aus. " + FRAGEN +
  bsp("12 und 18  →  ggT: 6", "              kgV: 36"),
  c('''
    int a = int.Parse(Console.ReadLine());
    int b = int.Parse(Console.ReadLine());
    int x = a, y = b;
    while (y != 0)
    {
        int rest = x % y;
        x = y;
        y = rest;
    }
    long kgv = (long)a / x * b;
    Console.WriteLine($"ggT: {x}");
    Console.WriteLine($"kgV: {kgv}");
  '''),
  "Für den ggT gibt es ein sehr altes, schnelles Verfahren von Euklid. Ist der ggT bekannt, folgt das kgV mit einer einzigen Rechnung.",
  [t(x, ref_ggt(*x)) for x in [(12, 18), (7, 13), (20, 5), (100000, 75000), (1, 1), (36, 48)]],
  falsch=[c('''
    int a = int.Parse(Console.ReadLine());
    int b = int.Parse(Console.ReadLine());
    int x = a, y = b;
    while (y != 0) { int r = x % y; x = y; y = r; }
    Console.WriteLine($"ggT: {x}");
    Console.WriteLine($"kgV: {(long)a * b}");
  ''')]),
]

mittel_neu += [
a("fm22", "Tabelle drehen", "Arrays & Texte",
  "Das Programm liest Zeilen mit Zahlen ein, die durch Leerzeichen getrennt sind, bis eine leere Zeile kommt. Alle Zeilen sind gleich lang. "
  "Danach gibt es die Tabelle gedreht aus: Aus jeder Spalte wird eine Zeile, die Zahlen wieder durch ein Leerzeichen getrennt. " + NUR +
  bsp("1 2 3", "4 5 6", "", "→  1 4", "   2 5", "   3 6"),
  c('''
    List<string[]> zeilen = new List<string[]>();
    while (true)
    {
        string zeile = Console.ReadLine();
        if (string.IsNullOrWhiteSpace(zeile))
            break;
        zeilen.Add(zeile.Split(' ', StringSplitOptions.RemoveEmptyEntries));
    }
    for (int spalte = 0; spalte < zeilen[0].Length; spalte++)
    {
        List<string> neu = new List<string>();
        foreach (string[] z in zeilen)
            neu.Add(z[spalte]);
        Console.WriteLine(string.Join(" ", neu));
    }
  '''),
  "Speichere erst alle Zeilen, zerlegt in ihre einzelnen Zahlen. Danach gehst du Spalte für Spalte durch und sammelst aus jeder Zeile den passenden Eintrag.",
  [t(["1 2 3", "4 5 6", ""], ref_drehen(["1 2 3", "4 5 6"])), t(["1 2", "3 4", "5 6", ""], ref_drehen(["1 2", "3 4", "5 6"])),
   t(["7", ""], "7"), t(["10 20 30 40", ""], ref_drehen(["10 20 30 40"]))], vergleich="exact",
  falsch=[c('''
    while (true)
    {
        string zeile = Console.ReadLine();
        if (string.IsNullOrWhiteSpace(zeile)) break;
        Console.WriteLine(zeile);
    }
  ''')]),

a("fm23", "Römische Zahlen", "Zahlen & Texte",
  "Das Programm liest eine Zahl von 1 bis 3999 ein und schreibt sie als römische Zahl. Es gelten die üblichen Kurzformen wie IV für 4, IX für 9, XL für 40, XC für 90, CD für 400 und CM für 900." +
  bsp("1994  →  Römisch: MCMXCIV", "2026  →  Römisch: MMXXVI"),
  c('''
    int zahl = int.Parse(Console.ReadLine());
    int[] werte = { 1000, 900, 500, 400, 100, 90, 50, 40, 10, 9, 5, 4, 1 };
    string[] zeichen = { "M", "CM", "D", "CD", "C", "XC", "L", "XL", "X", "IX", "V", "IV", "I" };
    string roemisch = "";
    for (int i = 0; i < werte.Length; i++)
    {
        while (zahl >= werte[i])
        {
            roemisch += zeichen[i];
            zahl -= werte[i];
        }
    }
    Console.WriteLine($"Römisch: {roemisch}");
  '''),
  "Wenn du die Kurzformen wie eigene Zeichen behandelst, reicht es, immer das größte passende Zeichen zu nehmen, bis nichts mehr übrig ist.",
  [t([n], f"Römisch: {roem(n)}") for n in (1994, 2026, 3999, 4, 40, 444, 3)],
  falsch=[c('''
    int zahl = int.Parse(Console.ReadLine());
    int[] werte = { 1000, 500, 100, 50, 10, 5, 1 };
    string[] zeichen = { "M", "D", "C", "L", "X", "V", "I" };
    string roemisch = "";
    for (int i = 0; i < werte.Length; i++)
        while (zahl >= werte[i]) { roemisch += zeichen[i]; zahl -= werte[i]; }
    Console.WriteLine($"Römisch: {roemisch}");
  ''')]),

a("fm24", "Ziffernwurzel", "Zahlen & Schleifen",
  "Addiert man die Ziffern einer Zahl, dann die Ziffern des Ergebnisses und so weiter, bleibt irgendwann eine einzige Ziffer übrig: die Ziffernwurzel. "
  "Das Programm liest eine natürliche Zahl ein und gibt sie aus." +
  bsp("38    →  Ziffernwurzel: 2     (3 + 8 = 11, 1 + 1 = 2)", "9875  →  Ziffernwurzel: 2"),
  c('''
    string zahl = Console.ReadLine().Trim();
    while (zahl.Length > 1)
    {
        int summe = 0;
        foreach (char ziffer in zahl)
            summe += ziffer - '0';
        zahl = summe.ToString();
    }
    Console.WriteLine($"Ziffernwurzel: {zahl}");
  '''),
  "Wiederhole das Addieren der Ziffern, solange das Ergebnis noch mehr als eine Stelle hat.",
  [t([n], ref_wurzel(n)) for n in (38, 9875, 0, 7, 123456789, 1000000, 199)],
  falsch=[c('''
    string zahl = Console.ReadLine().Trim();
    int summe = 0;
    foreach (char ziffer in zahl) summe += ziffer - '0';
    Console.WriteLine($"Ziffernwurzel: {summe}");
  ''')]),

a("fm25", "Längste Serie", "Listen & Schleifen",
  "Das Programm liest ganze Zahlen ein, bis eine leere Zeile kommt. Danach gibt es aus, welche Zahl am häufigsten direkt hintereinander vorkam und wie oft. "
  "Gibt es mehrere gleich lange Serien, gewinnt die erste." +
  bsp("1 7 7 7 2 2  →  Längste Serie: 3 × 7", "2 2 5 2 2    →  Längste Serie: 2 × 2"),
  c('''
    int laengste = 0, wert = 0, lauf = 0, vorige = 0;
    bool erste = true;
    while (true)
    {
        string zeile = Console.ReadLine();
        if (string.IsNullOrWhiteSpace(zeile))
            break;
        int zahl = int.Parse(zeile);
        lauf = !erste && zahl == vorige ? lauf + 1 : 1;
        if (lauf > laengste)
        {
            laengste = lauf;
            wert = zahl;
        }
        vorige = zahl;
        erste = false;
    }
    Console.WriteLine($"Längste Serie: {laengste} × {wert}");
  '''),
  "Merk dir die vorige Zahl und wie lang die aktuelle Serie gerade ist. Nur wenn eine Serie die bisher beste übertrifft, wird sie die neue Bestmarke.",
  [t(z + [""], ref_serie(z)) for z in [[1, 7, 7, 7, 2, 2], [2, 2, 5, 2, 2], [5], [4, 4, 1, 1], [3, 1, 1, 1, 1, 3, 3, 3], [-1, -1, 0]]],
  falsch=[c('''
    List<int> zahlen = new List<int>();
    while (true)
    {
        string zeile = Console.ReadLine();
        if (string.IsNullOrWhiteSpace(zeile)) break;
        zahlen.Add(int.Parse(zeile));
    }
    int besteAnzahl = 0, wert = 0;
    foreach (int z in zahlen)
    {
        int anzahl = zahlen.Count(x => x == z);
        if (anzahl > besteAnzahl) { besteAnzahl = anzahl; wert = z; }
    }
    Console.WriteLine($"Längste Serie: {besteAnzahl} × {wert}");
  ''')]),

a("fm26", "Satz rückwärts", "Texte",
  "Das Programm liest einen Satz ein und gibt die Wörter in umgekehrter Reihenfolge aus. Die Wörter selbst bleiben, wie sie sind. Mehrere Leerzeichen hintereinander zählen wie eines." +
  bsp("Ich lerne heute C#  →  C# heute lerne Ich"),
  c('''
    string[] woerter = Console.ReadLine().Split(' ', StringSplitOptions.RemoveEmptyEntries);
    Array.Reverse(woerter);
    Console.WriteLine(string.Join(" ", woerter));
  '''),
  "Zerleg den Satz in einzelne Wörter, dreh deren Reihenfolge um und füg sie wieder zusammen.",
  [t(["Ich lerne heute C#"], "C# heute lerne Ich"), t(["Hallo"], "Hallo"), t(["eins  zwei   drei"], "drei zwei eins"),
   t(["Morgen ist auch noch ein Tag"], "Tag ein noch auch ist Morgen")],
  falsch=[c('''
    char[] zeichen = Console.ReadLine().ToCharArray();
    Array.Reverse(zeichen);
    Console.WriteLine(new string(zeichen));
  ''')]),

a("fm27", "Abkürzungen", "Texte",
  "Das Programm liest einen Begriff aus mehreren Wörtern ein und bildet die Abkürzung aus den Anfangsbuchstaben, immer groß geschrieben. Wörter werden durch Leerzeichen oder Bindestriche getrennt." +
  bsp("Portable Network Graphics  →  Abkürzung: PNG", "Rot-Grün-Blau              →  Abkürzung: RGB"),
  c('''
    string[] woerter = Console.ReadLine().Split(new[] { ' ', '-' }, StringSplitOptions.RemoveEmptyEntries);
    string abkuerzung = "";
    foreach (string wort in woerter)
        abkuerzung += char.ToUpper(wort[0]);
    Console.WriteLine($"Abkürzung: {abkuerzung}");
  '''),
  "Beim Zerlegen kannst du mehr als ein Trennzeichen angeben.",
  [t(["Portable Network Graphics"], "Abkürzung: PNG"), t(["Rot-Grün-Blau"], "Abkürzung: RGB"), t(["Hyper Text Markup Language"], "Abkürzung: HTML"),
   t(["Kraftfahrzeug-Haftpflicht-Versicherung"], "Abkürzung: KHV"), t(["frequently asked questions"], "Abkürzung: FAQ")],
  falsch=[c('''
    string[] woerter = Console.ReadLine().Split(' ', StringSplitOptions.RemoveEmptyEntries);
    string abkuerzung = "";
    foreach (string wort in woerter) abkuerzung += char.ToUpper(wort[0]);
    Console.WriteLine($"Abkürzung: {abkuerzung}");
  '''), c('''
    string[] woerter = Console.ReadLine().Split(new[] { ' ', '-' }, StringSplitOptions.RemoveEmptyEntries);
    string abkuerzung = "";
    foreach (string wort in woerter) abkuerzung += wort[0];
    Console.WriteLine($"Abkürzung: {abkuerzung}");
  ''')]),

a("fm28", "Fairer Durchschnitt", "Listen & Rechnen",
  "Bei einem Wettbewerb vergeben Juroren ganze Punktzahlen. Damit niemand das Ergebnis verzerrt, fällt die höchste und die niedrigste Wertung weg (jeweils nur eine). "
  "Das Programm liest mindestens drei Wertungen ein, bis eine leere Zeile kommt, und gibt den Durchschnitt der übrigen mit einer Nachkommastelle aus." +
  bsp("7 9 8 10 6  →  Wertung: 8,0", "6 9 7 8     →  Wertung: 7,5"),
  c('''
    List<int> punkte = new List<int>();
    while (true)
    {
        string zeile = Console.ReadLine();
        if (string.IsNullOrWhiteSpace(zeile))
            break;
        punkte.Add(int.Parse(zeile));
    }
    punkte.Sort();
    punkte.RemoveAt(punkte.Count - 1);
    punkte.RemoveAt(0);
    double schnitt = (double)punkte.Sum() / punkte.Count;
    Console.WriteLine($"Wertung: {schnitt:F1}");
  '''),
  "Sammle alle Wertungen zuerst. Sortiert liegen die beiden Ausreißer ganz vorn und ganz hinten.",
  [t(z + [""], ref_fair(z)) for z in [[7, 9, 8, 10, 6], [6, 9, 7, 8], [5, 5, 5], [1, 2, 3, 4, 100], [3, 8, 4], [10, 10, 1, 1, 7]]],
  falsch=[c('''
    List<int> punkte = new List<int>();
    while (true)
    {
        string zeile = Console.ReadLine();
        if (string.IsNullOrWhiteSpace(zeile)) break;
        punkte.Add(int.Parse(zeile));
    }
    Console.WriteLine($"Wertung: {punkte.Average():F1}");
  ''')]),

a("fm29", "Reis auf dem Schachbrett", "Zahlen & Schleifen",
  "Der Legende nach wünschte sich der Erfinder des Schachspiels ein Reiskorn auf dem ersten Feld, zwei auf dem zweiten, vier auf dem dritten und so weiter, auf jedem Feld doppelt so viele. "
  "Das Programm liest eine Feldnummer von 1 bis 64 ein und gibt aus, wie viele Körner auf diesem Feld liegen und wie viele es bis dahin insgesamt sind." +
  bsp("10  →  Auf Feld 10: 512 Körner", "        Insgesamt: 1023 Körner"),
  c('''
    int feld = int.Parse(Console.ReadLine());
    ulong koerner = 1;
    ulong gesamt = 0;
    for (int i = 1; i <= feld; i++)
    {
        gesamt += koerner;
        if (i < feld)
            koerner *= 2;
    }
    Console.WriteLine($"Auf Feld {feld}: {koerner} Körner");
    Console.WriteLine($"Insgesamt: {gesamt} Körner");
  '''),
  "Teste ruhig mit Feld 64. Die Zahlen werden riesig, und nicht jeder Zahlentyp hält das aus.",
  [t([n], ref_reis(n)) for n in (1, 10, 32, 64)],
  falsch=[c('''
    int feld = int.Parse(Console.ReadLine());
    long koerner = 1, gesamt = 0;
    for (int i = 1; i <= feld; i++) { gesamt += koerner; if (i < feld) koerner *= 2; }
    Console.WriteLine($"Auf Feld {feld}: {koerner} Körner");
    Console.WriteLine($"Insgesamt: {gesamt} Körner");
  ''')]),

a("fm30", "Löffelsprache", "Texte",
  "In der Löffelsprache folgt auf jeden Vokal (a, e, i, o, u, ä, ö, ü) die Silbe „lew“ und noch einmal derselbe Vokal, klein geschrieben. Alle anderen Zeichen bleiben, wie sie sind. "
  "Das Programm liest einen Text ein und übersetzt ihn." +
  bsp("Hallo  →  Halewallolewo", "Eis    →  Eleweilewis"),
  c('''
    string text = Console.ReadLine();
    string vokale = "aeiouäöüAEIOUÄÖÜ";
    string ergebnis = "";
    foreach (char zeichen in text)
    {
        ergebnis += zeichen;
        if (vokale.Contains(zeichen))
            ergebnis += "lew" + char.ToLower(zeichen);
    }
    Console.WriteLine(ergebnis);
  '''),
  "Bau das Ergebnis Zeichen für Zeichen neu auf. Vergiss die großen Vokale am Wortanfang nicht.",
  [t([s], ref_loeffel(s)) for s in ["Hallo", "Eis", "Guten Morgen", "Übermut", "C# rockt!"]],
  falsch=[c('''
    string text = Console.ReadLine();
    string ergebnis = "";
    foreach (char zeichen in text)
    {
        ergebnis += zeichen;
        if ("aeiou".Contains(zeichen)) ergebnis += "lew" + zeichen;
    }
    Console.WriteLine(ergebnis);
  ''')]),

a("fm31", "Tag im Jahr", "Rechnen & Entscheidungen",
  "Das Programm liest ein Datum im Format `TT.MM.JJJJ` ein und gibt aus, der wievielte Tag des Jahres es ist und wie viele Tage das Jahr hat. "
  "Ein Schaltjahr ist durch 4 teilbar, aber nicht durch 100, es sei denn, es ist durch 400 teilbar." +
  bsp("29.02.2024  →  Tag 60 von 366", "01.03.2100  →  Tag 60 von 365"),
  c('''
    string[] teile = Console.ReadLine().Split('.');
    int tag = int.Parse(teile[0]);
    int monat = int.Parse(teile[1]);
    int jahr = int.Parse(teile[2]);
    bool schaltjahr = (jahr % 4 == 0 && jahr % 100 != 0) || jahr % 400 == 0;
    int[] tageImMonat = { 31, schaltjahr ? 29 : 28, 31, 30, 31, 30, 31, 31, 30, 31, 30, 31 };
    int nummer = tag;
    for (int m = 0; m < monat - 1; m++)
        nummer += tageImMonat[m];
    Console.WriteLine($"Tag {nummer} von {(schaltjahr ? 366 : 365)}");
  '''),
  "Zähl die Tage aller vollen Monate vor dem Datum zusammen und addiere dann den Tag selbst. Nur der Februar hängt vom Jahr ab.",
  [t([d], ref_tag(d)) for d in ["29.02.2024", "01.03.2100", "01.01.2025", "31.12.2023", "31.12.2024", "15.08.2000", "01.03.1900"]],
  falsch=[c('''
    string[] teile = Console.ReadLine().Split('.');
    int tag = int.Parse(teile[0]), monat = int.Parse(teile[1]), jahr = int.Parse(teile[2]);
    bool schaltjahr = jahr % 4 == 0;
    int[] tageImMonat = { 31, schaltjahr ? 29 : 28, 31, 30, 31, 30, 31, 31, 30, 31, 30, 31 };
    int nummer = tag;
    for (int m = 0; m < monat - 1; m++) nummer += tageImMonat[m];
    Console.WriteLine($"Tag {nummer} von {(schaltjahr ? 366 : 365)}");
  ''')]),
]

# ============================================================== SCHWER (neu)
schwer_neu = [
a("fs13", "ISBN-10 prüfen", "Texte & Rechnen",
  "Eine ISBN-10 besteht aus zehn Zeichen, Bindestriche dazwischen zählen nicht. Die ersten neun sind Ziffern, das letzte ist eine Ziffer oder `X` (steht für 10). "
  "Gültig ist sie, wenn die Summe aus erste Ziffer × 10 + zweite × 9 + … + letzte × 1 durch 11 teilbar ist. Das Programm liest eine ISBN ein und prüft sie." +
  bsp("3-598-21508-8  →  ISBN in Ordnung", "3-598-21508-9  →  ISBN fehlerhaft", "3-598-21507-X  →  ISBN in Ordnung"),
  c('''
    string isbn = Console.ReadLine().Trim().Replace("-", "");
    bool gueltig = isbn.Length == 10;
    int summe = 0;
    for (int i = 0; gueltig && i < 10; i++)
    {
        char z = isbn[i];
        int wert;
        if (z >= '0' && z <= '9')
            wert = z - '0';
        else if ((z == 'X' || z == 'x') && i == 9)
            wert = 10;
        else
        {
            gueltig = false;
            break;
        }
        summe += wert * (10 - i);
    }
    Console.WriteLine(gueltig && summe % 11 == 0 ? "ISBN in Ordnung" : "ISBN fehlerhaft");
  '''),
  "Entferne zuerst die Bindestriche. Dann prüfst du Länge und Zeichen, bevor du die gewichtete Summe bildest. Das X ist nur an der letzten Stelle erlaubt.",
  [t([s], ref_isbn(s)) for s in ["3-598-21508-8", "3-598-21508-9", "3-598-21507-X", "3-598-2X507-9", "359821507X", "3-598-21507", "3-598-21507-XX", "0-306-40615-2"]],
  falsch=[c('''
    string isbn = Console.ReadLine().Trim().Replace("-", "");
    bool gueltig = isbn.Length == 10;
    int summe = 0;
    for (int i = 0; gueltig && i < 10; i++)
    {
        if (!char.IsDigit(isbn[i])) { gueltig = false; break; }
        summe += (isbn[i] - '0') * (10 - i);
    }
    Console.WriteLine(gueltig && summe % 11 == 0 ? "ISBN in Ordnung" : "ISBN fehlerhaft");
  '''), c('''
    string isbn = Console.ReadLine().Trim().Replace("-", "");
    int summe = 0;
    for (int i = 0; i < isbn.Length; i++)
    {
        int wert = isbn[i] == 'X' ? 10 : isbn[i] - '0';
        summe += wert * (10 - i);
    }
    Console.WriteLine(summe % 11 == 0 ? "ISBN in Ordnung" : "ISBN fehlerhaft");
  ''')]),

a("fs14", "Zahl in Worten", "Texte & Zahlen",
  "Das Programm liest eine Zahl von 0 bis 999 ein und schreibt sie so aus, wie man sie auf einen Scheck schreiben würde: klein und in einem Wort. "
  "Hunderter beginnen immer mit der Anzahl, also „einhundert“, nicht „hundert“." +
  bsp("0    →  null", "21   →  einundzwanzig", "101  →  einhunderteins", "316  →  dreihundertsechzehn", "999  →  neunhundertneunundneunzig"),
  c('''
    string[] einer = { "null", "eins", "zwei", "drei", "vier", "fünf", "sechs", "sieben", "acht", "neun", "zehn",
                       "elf", "zwölf", "dreizehn", "vierzehn", "fünfzehn", "sechzehn", "siebzehn", "achtzehn", "neunzehn" };
    string[] zehner = { "", "", "zwanzig", "dreißig", "vierzig", "fünfzig", "sechzig", "siebzig", "achtzig", "neunzig" };

    int zahl = int.Parse(Console.ReadLine());
    if (zahl == 0)
    {
        Console.WriteLine("null");
        return;
    }
    string text = "";
    int hunderter = zahl / 100;
    int rest = zahl % 100;
    if (hunderter > 0)
        text += (hunderter == 1 ? "ein" : einer[hunderter]) + "hundert";
    if (rest > 0 && rest < 20)
        text += einer[rest];
    else if (rest >= 20)
    {
        int e = rest % 10;
        if (e > 0)
            text += (e == 1 ? "ein" : einer[e]) + "und";
        text += zehner[rest / 10];
    }
    Console.WriteLine(text);
  '''),
  "Die Zahlen bis 19 sind unregelmäßig, die legst du am besten als Tabelle an. Ab 20 kommt im Deutschen der Einer zuerst und dann der Zehner. Achte auf die Sonderfälle mit eins.",
  [t([n], worte(n)) for n in (0, 7, 12, 17, 21, 30, 61, 100, 101, 270, 316, 999)],
  falsch=[c('''
    string[] einer = { "null", "eins", "zwei", "drei", "vier", "fünf", "sechs", "sieben", "acht", "neun", "zehn",
                       "elf", "zwölf", "dreizehn", "vierzehn", "fünfzehn", "sechzehn", "siebzehn", "achtzehn", "neunzehn" };
    string[] zehner = { "", "", "zwanzig", "dreißig", "vierzig", "fünfzig", "sechzig", "siebzig", "achtzig", "neunzig" };
    int zahl = int.Parse(Console.ReadLine());
    string text = "";
    if (zahl >= 100) text += einer[zahl / 100] + "hundert";
    int rest = zahl % 100;
    if (rest > 0 && rest < 20) text += einer[rest];
    else if (rest >= 20) text += zehner[rest / 10] + (rest % 10 > 0 ? "und" + einer[rest % 10] : "");
    Console.WriteLine(zahl == 0 ? "null" : text);
  ''')]),

a("fs15", "Römische Zahlen lesen", "Texte & Zahlen",
  "Das Programm liest eine römische Zahl ein (groß oder klein geschrieben) und gibt ihren Wert aus. Steht ein kleineres Zeichen vor einem größeren, wird es abgezogen, sonst addiert. "
  "Kommen andere Zeichen als I, V, X, L, C, D und M vor, ist es keine römische Zahl." +
  bsp("MCMXCIV  →  Wert: 1994", "iv       →  Wert: 4", "ABC      →  Keine römische Zahl."),
  c('''
    string text = Console.ReadLine().Trim().ToUpper();
    bool gueltig = text.Length > 0;
    foreach (char z in text)
        if (Wert(z) == 0) gueltig = false;
    if (!gueltig)
    {
        Console.WriteLine("Keine römische Zahl.");
        return;
    }
    int summe = 0;
    for (int i = 0; i < text.Length; i++)
    {
        int w = Wert(text[i]);
        if (i + 1 < text.Length && w < Wert(text[i + 1]))
            summe -= w;
        else
            summe += w;
    }
    Console.WriteLine($"Wert: {summe}");

    static int Wert(char z) => z switch
    {
        'I' => 1, 'V' => 5, 'X' => 10, 'L' => 50, 'C' => 100, 'D' => 500, 'M' => 1000, _ => 0
    };
  '''),
  "Schau bei jedem Zeichen auch auf das nächste. Ob addiert oder abgezogen wird, hängt nur von diesem Vergleich ab.",
  [t([s], ref_roem_lesen(s)) for s in ["MCMXCIV", "iv", "ABC", "MMXXVI", "XLII", "MMMCMXCIX", "cdxliv"]],
  falsch=[c('''
    string text = Console.ReadLine().Trim().ToUpper();
    int summe = 0;
    foreach (char z in text)
        summe += z switch { 'I' => 1, 'V' => 5, 'X' => 10, 'L' => 50, 'C' => 100, 'D' => 500, 'M' => 1000, _ => 0 };
    Console.WriteLine(summe == 0 ? "Keine römische Zahl." : $"Wert: {summe}");
  ''')]),

a("fs16", "Minensucher", "Arrays & Schleifen",
  "Das Programm liest ein Spielfeld Zeile für Zeile ein, bis eine leere Zeile kommt. `*` ist eine Mine, `-` ein freies Feld, alle Zeilen sind gleich lang. "
  "Danach gibt es das Feld wieder aus. Jedes freie Feld zeigt jetzt, wie viele Minen um es herum liegen (auch schräg). Felder ohne Nachbarminen bleiben `-`. " + NUR +
  bsp("-*--      1*1-", "----  →   1221", "--*-      -1*1", "----      -111"),
  c('''
    List<string> feld = new List<string>();
    while (true)
    {
        string zeile = Console.ReadLine();
        if (string.IsNullOrWhiteSpace(zeile))
            break;
        feld.Add(zeile.Trim());
    }
    for (int r = 0; r < feld.Count; r++)
    {
        string ausgabe = "";
        for (int s = 0; s < feld[r].Length; s++)
        {
            if (feld[r][s] == '*')
            {
                ausgabe += '*';
                continue;
            }
            int minen = 0;
            for (int dr = -1; dr <= 1; dr++)
                for (int ds = -1; ds <= 1; ds++)
                {
                    int nr = r + dr, ns = s + ds;
                    if (nr >= 0 && nr < feld.Count && ns >= 0 && ns < feld[r].Length && feld[nr][ns] == '*')
                        minen++;
                }
            ausgabe += minen == 0 ? "-" : minen.ToString();
        }
        Console.WriteLine(ausgabe);
    }
  '''),
  "Jedes Feld hat bis zu acht Nachbarn. Prüfe für jeden Nachbarn, ob er überhaupt noch im Spielfeld liegt.",
  [t(feld(m) + [""], ref_minen(feld(m))) for m in MINEN], vergleich="exact",
  falsch=[c('''
    List<string> feld = new List<string>();
    while (true)
    {
        string zeile = Console.ReadLine();
        if (string.IsNullOrWhiteSpace(zeile)) break;
        feld.Add(zeile.Trim());
    }
    for (int r = 0; r < feld.Count; r++)
    {
        string ausgabe = "";
        for (int s = 0; s < feld[r].Length; s++)
        {
            if (feld[r][s] == '*') { ausgabe += '*'; continue; }
            int minen = 0;
            if (r > 0 && feld[r - 1][s] == '*') minen++;
            if (r < feld.Count - 1 && feld[r + 1][s] == '*') minen++;
            if (s > 0 && feld[r][s - 1] == '*') minen++;
            if (s < feld[r].Length - 1 && feld[r][s + 1] == '*') minen++;
            ausgabe += minen == 0 ? "-" : minen.ToString();
        }
        Console.WriteLine(ausgabe);
    }
  ''')]),

a("fs17", "Zahlenschnecke", "Arrays & Schleifen",
  "Das Programm liest eine Zahl n von 1 bis 9 ein und füllt ein Quadrat aus n × n Feldern mit den Zahlen 1 bis n², spiralförmig im Uhrzeigersinn von links oben nach innen. "
  "Jede Zahl wird rechtsbündig in drei Zeichen Breite ausgegeben. " + NUR +
  bsp("4  →    1  2  3  4", "        12 13 14  5", "        11 16 15  6", "        10  9  8  7"),
  c('''
    int n = int.Parse(Console.ReadLine());
    int[,] feld = new int[n, n];
    int zeile = 0, spalte = 0, dz = 0, ds = 1;
    for (int zahl = 1; zahl <= n * n; zahl++)
    {
        feld[zeile, spalte] = zahl;
        int nz = zeile + dz, ns = spalte + ds;
        if (nz < 0 || nz >= n || ns < 0 || ns >= n || feld[nz, ns] != 0)
        {
            (dz, ds) = (ds, -dz);
            nz = zeile + dz;
            ns = spalte + ds;
        }
        zeile = nz;
        spalte = ns;
    }
    for (int z = 0; z < n; z++)
    {
        string text = "";
        for (int s = 0; s < n; s++)
            text += feld[z, s].ToString().PadLeft(3);
        Console.WriteLine(text);
    }
  '''),
  "Lauf wie eine Spielfigur durch das Feld: geradeaus, bis du an den Rand oder auf ein schon belegtes Feld stößt, dann rechts abbiegen.",
  [t([n], ref_schnecke(n)) for n in (1, 3, 4, 5)], vergleich="exact",
  falsch=[c('''
    int n = int.Parse(Console.ReadLine());
    for (int z = 0; z < n; z++)
    {
        string text = "";
        for (int s = 0; s < n; s++) text += (z * n + s + 1).ToString().PadLeft(3);
        Console.WriteLine(text);
    }
  ''')]),

a("fs18", "Bowling-Punkte", "Arrays & Schleifen",
  "Ein Bowling-Spiel hat 10 Frames mit je bis zu zwei Würfen auf 10 Pins. Ein Strike (alle 10 im ersten Wurf) zählt 10 plus die Pins der nächsten zwei Würfe. "
  "Ein Spare (alle 10 mit zwei Würfen) zählt 10 plus die Pins des nächsten Wurfs. Sonst zählen einfach die Pins. Nach einem Strike oder Spare im 10. Frame gibt es die nötigen Bonuswürfe. "
  "Das Programm liest alle Würfe eines vollständigen Spiels in einer Zeile ein (durch Leerzeichen getrennt) und gibt die Punktzahl aus." +
  bsp("10 10 10 10 10 10 10 10 10 10 10 10  →  Punkte: 300", "9 0 9 0 9 0 9 0 9 0 9 0 9 0 9 0 9 0 9 0  →  Punkte: 90"),
  c('''
    string[] teile = Console.ReadLine().Split(' ', StringSplitOptions.RemoveEmptyEntries);
    int[] w = new int[teile.Length];
    for (int i = 0; i < teile.Length; i++)
        w[i] = int.Parse(teile[i]);
    int punkte = 0, wurf = 0;
    for (int frame = 0; frame < 10; frame++)
    {
        if (w[wurf] == 10)
        {
            punkte += 10 + w[wurf + 1] + w[wurf + 2];
            wurf += 1;
        }
        else if (w[wurf] + w[wurf + 1] == 10)
        {
            punkte += 10 + w[wurf + 2];
            wurf += 2;
        }
        else
        {
            punkte += w[wurf] + w[wurf + 1];
            wurf += 2;
        }
    }
    Console.WriteLine($"Punkte: {punkte}");
  '''),
  "Geh Frame für Frame vor und merk dir, bei welchem Wurf der Frame beginnt. Ein Strike-Frame verbraucht nur einen Wurf, die Boni liest du einfach voraus.",
  [t([s], ref_bowling(s)) for s in ["10 10 10 10 10 10 10 10 10 10 10 10", " ".join(["9 0"] * 10), " ".join(["0"] * 20), " ".join(["5 5"] * 10 + ["5"]),
   "10 7 3 9 0 10 0 8 8 2 0 6 10 10 10 8 1", "3 4 6 4 10 2 3 0 0 10 10 10 9 1 7 2"]],
  falsch=[c('''
    string[] teile = Console.ReadLine().Split(' ', StringSplitOptions.RemoveEmptyEntries);
    int punkte = 0;
    foreach (string t in teile) punkte += int.Parse(t);
    Console.WriteLine($"Punkte: {punkte}");
  ''')]),
]

schwer_neu += [
a("fs19", "Mastermind", "Texte & Schleifen",
  "Beim Mastermind gibt es einen geheimen Code aus vier Farben (R, G, B, Y, O, P), Farben dürfen sich wiederholen. Das Programm liest zuerst den Code und dann einen Rateversuch ein "
  "und bewertet ihn: Schwarz zählt die richtigen Farben an der richtigen Stelle. Weiß zählt die richtigen Farben an der falschen Stelle, wobei jedes Zeichen im Code nur einmal zählen darf." +
  bsp("RGBY und RGBY  →  Schwarz: 4, Weiß: 0", "RRBB und RBRB  →  Schwarz: 2, Weiß: 2", "RRRG und RGGG  →  Schwarz: 2, Weiß: 0"),
  c('''
    string code = Console.ReadLine().Trim().ToUpper();
    string tipp = Console.ReadLine().Trim().ToUpper();
    int schwarz = 0;
    List<char> restCode = new List<char>();
    List<char> restTipp = new List<char>();
    for (int i = 0; i < 4; i++)
    {
        if (code[i] == tipp[i])
            schwarz++;
        else
        {
            restCode.Add(code[i]);
            restTipp.Add(tipp[i]);
        }
    }
    int weiss = 0;
    foreach (char farbe in restTipp)
    {
        if (restCode.Remove(farbe))
            weiss++;
    }
    Console.WriteLine($"Schwarz: {schwarz}, Weiß: {weiss}");
  '''),
  "Zähl zuerst die Volltreffer und leg sie beiseite. Für Weiß darfst du jede übrige Code-Farbe nur einmal verbrauchen.",
  [t(x, ref_mm(*x)) for x in [("RGBY", "RGBY"), ("RGBY", "YBGR"), ("RRBB", "RBRB"), ("RGBY", "OOOO"), ("RRRG", "RGGG"), ("RRGB", "GRRY"), ("PPOO", "OPPP")]],
  falsch=[c('''
    string code = Console.ReadLine().Trim().ToUpper();
    string tipp = Console.ReadLine().Trim().ToUpper();
    int schwarz = 0, weiss = 0;
    for (int i = 0; i < 4; i++)
    {
        if (code[i] == tipp[i]) schwarz++;
        else if (code.Contains(tipp[i])) weiss++;
    }
    Console.WriteLine($"Schwarz: {schwarz}, Weiß: {weiss}");
  ''')]),

a("fs20", "Punkt vor Strich", "Texte & Rechnen",
  "Das Programm liest eine Rechnung mit ganzen Zahlen und den Zeichen +, -, * und / ein. Zwischen allen Teilen steht ein Leerzeichen, Klammern kommen nicht vor. "
  "Es gilt Punkt vor Strich, sonst wird von links nach rechts gerechnet. Geteilt wird ganzzahlig, der Rest fällt weg." +
  bsp("3 + 4 * 2      →  Ergebnis: 11", "10 - 2 - 3     →  Ergebnis: 5", "7 / 2 + 7 / 2  →  Ergebnis: 6"),
  c('''
    string[] teile = Console.ReadLine().Split(' ', StringSplitOptions.RemoveEmptyEntries);
    int ergebnis = 0;
    int term = int.Parse(teile[0]);
    int vorzeichen = 1;
    for (int i = 1; i < teile.Length; i += 2)
    {
        string op = teile[i];
        int zahl = int.Parse(teile[i + 1]);
        if (op == "*")
            term *= zahl;
        else if (op == "/")
            term /= zahl;
        else
        {
            ergebnis += vorzeichen * term;
            vorzeichen = op == "+" ? 1 : -1;
            term = zahl;
        }
    }
    ergebnis += vorzeichen * term;
    Console.WriteLine($"Ergebnis: {ergebnis}");
  '''),
  "Rechne Mal und Geteilt sofort in einen laufenden Teilwert hinein. Erst wenn ein Plus oder Minus kommt, ist dieser Teil fertig und wird verrechnet.",
  [t([s], ref_rechnen(s)) for s in ["3 + 4 * 2", "10 - 2 - 3", "7 / 2 + 7 / 2", "8 / 2 * 3", "7", "2 * 3 + 4 * 5 - 6 / 2", "1 - 2 * 3"]],
  falsch=[c('''
    string[] teile = Console.ReadLine().Split(' ', StringSplitOptions.RemoveEmptyEntries);
    int ergebnis = int.Parse(teile[0]);
    for (int i = 1; i < teile.Length; i += 2)
    {
        int zahl = int.Parse(teile[i + 1]);
        if (teile[i] == "+") ergebnis += zahl;
        else if (teile[i] == "-") ergebnis -= zahl;
        else if (teile[i] == "*") ergebnis *= zahl;
        else ergebnis /= zahl;
    }
    Console.WriteLine($"Ergebnis: {ergebnis}");
  ''')]),

a("fs21", "Spiel des Lebens", "Arrays & Schleifen",
  "Das Programm liest ein Feld Zeile für Zeile ein, bis eine leere Zeile kommt: `#` ist eine lebende Zelle, `-` eine tote. Es gibt die nächste Generation aus. "
  "Eine lebende Zelle mit zwei oder drei lebenden Nachbarn (auch schräg) bleibt am Leben, sonst stirbt sie. Eine tote Zelle mit genau drei lebenden Nachbarn wird lebendig. "
  "Außerhalb des Feldes ist alles tot. " + NUR +
  bsp("-----      -----", "--#--      -----", "--#--  →   -###-", "--#--      -----", "-----      -----"),
  c('''
    List<string> feld = new List<string>();
    while (true)
    {
        string zeile = Console.ReadLine();
        if (string.IsNullOrWhiteSpace(zeile))
            break;
        feld.Add(zeile.Trim());
    }
    for (int r = 0; r < feld.Count; r++)
    {
        string neu = "";
        for (int s = 0; s < feld[r].Length; s++)
        {
            int nachbarn = 0;
            for (int dr = -1; dr <= 1; dr++)
                for (int ds = -1; ds <= 1; ds++)
                {
                    if (dr == 0 && ds == 0) continue;
                    int nr = r + dr, ns = s + ds;
                    if (nr >= 0 && nr < feld.Count && ns >= 0 && ns < feld[r].Length && feld[nr][ns] == '#')
                        nachbarn++;
                }
            bool lebt = feld[r][s] == '#';
            neu += (lebt && (nachbarn == 2 || nachbarn == 3)) || (!lebt && nachbarn == 3) ? '#' : '-';
        }
        Console.WriteLine(neu);
    }
  '''),
  "Alle Zellen wechseln gleichzeitig. Berechne die neue Generation deshalb komplett aus der alten, ohne die alte unterwegs zu verändern.",
  [t(feld(g) + [""], ref_leben(feld(g))) for g in LEBEN], vergleich="exact",
  falsch=[c('''
    List<char[]> feld = new List<char[]>();
    while (true)
    {
        string zeile = Console.ReadLine();
        if (string.IsNullOrWhiteSpace(zeile)) break;
        feld.Add(zeile.Trim().ToCharArray());
    }
    for (int r = 0; r < feld.Count; r++)
    {
        for (int s = 0; s < feld[r].Length; s++)
        {
            int n = 0;
            for (int dr = -1; dr <= 1; dr++)
                for (int ds = -1; ds <= 1; ds++)
                {
                    if (dr == 0 && ds == 0) continue;
                    int nr = r + dr, ns = s + ds;
                    if (nr >= 0 && nr < feld.Count && ns >= 0 && ns < feld[r].Length && feld[nr][ns] == '#') n++;
                }
            bool lebt = feld[r][s] == '#';
            feld[r][s] = (lebt && (n == 2 || n == 3)) || (!lebt && n == 3) ? '#' : '-';
        }
        Console.WriteLine(new string(feld[r]));
    }
  ''')]),

a("fs22", "Buchstaben-Diamant", "Schleifen & Texte",
  "Das Programm liest einen Großbuchstaben ein und zeichnet einen Diamanten: oben und unten ein A, in der Mitte der eingegebene Buchstabe ganz links und ganz rechts. "
  "Dazwischen stehen Leerzeichen, am Zeilenende keine. " + NUR +
  bsp("C  →    A", "       B B", "      C   C", "       B B", "        A"),
  c('''
    char ende = char.ToUpper(Console.ReadLine().Trim()[0]);
    int n = ende - 'A';
    for (int k = -n; k <= n; k++)
    {
        int i = n - Math.Abs(k);
        char b = (char)('A' + i);
        string zeile = new string(' ', n - i) + b;
        if (i > 0)
            zeile += new string(' ', 2 * i - 1) + b;
        Console.WriteLine(zeile);
    }
  '''),
  "Die obere Hälfte und die untere sind Spiegelbilder. Für jede Zeile hängen die Leerzeichen außen und innen nur davon ab, wie weit der Buchstabe von A entfernt ist.",
  [t([ch], ref_diamant(ch)) for ch in "ACE"], vergleich="exact",
  falsch=[c('''
    char ende = char.ToUpper(Console.ReadLine().Trim()[0]);
    int n = ende - 'A';
    for (int i = 0; i <= n; i++)
    {
        char b = (char)('A' + i);
        string zeile = new string(' ', n - i) + b;
        if (i > 0) zeile += new string(' ', 2 * i - 1) + b;
        Console.WriteLine(zeile);
    }
  ''')]),

a("fs23", "Sudoku-Prüfer", "Arrays & Schleifen",
  "Das Programm liest ein ausgefülltes Sudoku ein: neun Zeilen mit je neun Ziffern ohne Leerzeichen. Es prüft, ob in jeder Zeile, jeder Spalte und jedem der neun 3×3-Blöcke "
  "die Ziffern 1 bis 9 genau einmal vorkommen." +
  bsp("(gültiges Sudoku)    →  Alles korrekt.", "(ein Fehler darin)   →  Fehler gefunden."),
  c('''
    string[] feld = new string[9];
    for (int i = 0; i < 9; i++)
        feld[i] = Console.ReadLine().Trim();

    bool ok = true;
    for (int i = 0; i < 9; i++)
    {
        string zeile = "", spalte = "", block = "";
        for (int j = 0; j < 9; j++)
        {
            zeile += feld[i][j];
            spalte += feld[j][i];
            block += feld[i / 3 * 3 + j / 3][i % 3 * 3 + j % 3];
        }
        if (!Vollstaendig(zeile) || !Vollstaendig(spalte) || !Vollstaendig(block))
            ok = false;
    }
    Console.WriteLine(ok ? "Alles korrekt." : "Fehler gefunden.");

    static bool Vollstaendig(string neun)
    {
        for (char z = '1'; z <= '9'; z++)
            if (!neun.Contains(z)) return false;
        return true;
    }
  '''),
  "Für jede der 27 Gruppen (9 Zeilen, 9 Spalten, 9 Blöcke) reicht dieselbe Prüfung. Überleg dir, wie du aus einer Blocknummer und einer Position im Block Zeile und Spalte berechnest.",
  [t(g, ref_sudoku(g)) for g in (SUDOKU_OK, SUDOKU_SPALTE, SUDOKU_BLOCK, SUDOKU_DOPPELT)],
  falsch=[c('''
    string[] feld = new string[9];
    for (int i = 0; i < 9; i++) feld[i] = Console.ReadLine().Trim();
    bool ok = true;
    for (int i = 0; i < 9; i++)
    {
        string zeile = "", spalte = "";
        for (int j = 0; j < 9; j++) { zeile += feld[i][j]; spalte += feld[j][i]; }
        for (char z = '1'; z <= '9'; z++)
            if (!zeile.Contains(z) || !spalte.Contains(z)) ok = false;
    }
    Console.WriteLine(ok ? "Alles korrekt." : "Fehler gefunden.");
  '''), c('''
    string[] feld = new string[9];
    for (int i = 0; i < 9; i++) feld[i] = Console.ReadLine().Trim();
    bool ok = true;
    foreach (string zeile in feld)
        for (char z = '1'; z <= '9'; z++)
            if (!zeile.Contains(z)) ok = false;
    Console.WriteLine(ok ? "Alles korrekt." : "Fehler gefunden.");
  ''')]),

a("fs24", "Textstatistik", "Texte & Listen",
  "Das Programm liest Textzeilen ein, bis eine leere Zeile kommt. Dann gibt es aus: die Anzahl der Zeilen, der Wörter (durch Leerzeichen getrennt) und der Buchstaben "
  "sowie das längste Wort ohne Satzzeichen am Anfang oder Ende. Bei Gleichstand zählt das erste." +
  bsp("Ich lerne C# mit Freude.", "Programmieren macht Spaß!", "", "→  Zeilen: 2", "   Wörter: 8", "   Buchstaben: 38", "   Längstes Wort: Programmieren"),
  c('''
    int zeilen = 0, woerter = 0, buchstaben = 0;
    string laengstes = "";
    while (true)
    {
        string zeile = Console.ReadLine();
        if (string.IsNullOrWhiteSpace(zeile))
            break;
        zeilen++;
        foreach (char z in zeile)
            if (char.IsLetter(z)) buchstaben++;
        foreach (string wort in zeile.Split(' ', StringSplitOptions.RemoveEmptyEntries))
        {
            woerter++;
            string kern = wort.Trim('.', ',', ';', ':', '!', '?', '#', '"', '(', ')', '-');
            if (kern.Length > laengstes.Length)
                laengstes = kern;
        }
    }
    Console.WriteLine($"Zeilen: {zeilen}");
    Console.WriteLine($"Wörter: {woerter}");
    Console.WriteLine($"Buchstaben: {buchstaben}");
    Console.WriteLine($"Längstes Wort: {laengstes}");
  '''),
  "Zähl alles in einem einzigen Durchgang mit. Für das längste Wort schneidest du die Satzzeichen an beiden Enden ab, bevor du vergleichst.",
  [t(z + [""], ref_text(z)) for z in [["Ich lerne C# mit Freude.", "Programmieren macht Spaß!"], ["Hallo"], ["Eins, zwei, drei!", "Vier fünf sechs", "Ende."]]],
  falsch=[c('''
    int zeilen = 0, woerter = 0, buchstaben = 0;
    string laengstes = "";
    while (true)
    {
        string zeile = Console.ReadLine();
        if (string.IsNullOrWhiteSpace(zeile)) break;
        zeilen++;
        buchstaben += zeile.Length;
        foreach (string wort in zeile.Split(' ', StringSplitOptions.RemoveEmptyEntries))
        {
            woerter++;
            if (wort.Length > laengstes.Length) laengstes = wort;
        }
    }
    Console.WriteLine($"Zeilen: {zeilen}");
    Console.WriteLine($"Wörter: {woerter}");
    Console.WriteLine($"Buchstaben: {buchstaben}");
    Console.WriteLine($"Längstes Wort: {laengstes}");
  ''')]),

a("fs25", "Kaprekar-Konstante", "Zahlen & Schleifen",
  "Nimm eine vierstellige Zahl, deren Ziffern nicht alle gleich sind. Sortiere ihre Ziffern absteigend und aufsteigend (mit führenden Nullen auf vier Stellen) und zieh die kleinere Zahl von der größeren ab. "
  "Mit dem Ergebnis geht es genauso weiter, bis 6174 herauskommt. Das Programm gibt jeden Schritt aus und am Ende die Anzahl der Schritte." +
  bsp("3524  →  5432 - 2345 = 3087", "         8730 - 0378 = 8352", "         8532 - 2358 = 6174", "         Schritte: 3"),
  c('''
    int zahl = int.Parse(Console.ReadLine());
    int schritte = 0;
    do
    {
        char[] ziffern = zahl.ToString("D4").ToCharArray();
        Array.Sort(ziffern);
        string auf = new string(ziffern);
        Array.Reverse(ziffern);
        string ab = new string(ziffern);
        zahl = int.Parse(ab) - int.Parse(auf);
        schritte++;
        Console.WriteLine($"{ab} - {auf} = {zahl:D4}");
    } while (zahl != 6174);
    Console.WriteLine($"Schritte: {schritte}");
  '''),
  "Arbeite mit den Ziffern als Text, dann lassen sie sich leicht sortieren. Führende Nullen musst du vorher selbst ergänzen. Auch wer mit 6174 startet, macht einen Schritt.",
  [t([n], ref_kaprekar(n)) for n in (3524, 6174, 2111, 9831)],
  falsch=[c('''
    int zahl = int.Parse(Console.ReadLine());
    int schritte = 0;
    while (zahl != 6174)
    {
        char[] ziffern = zahl.ToString().ToCharArray();
        Array.Sort(ziffern);
        string auf = new string(ziffern);
        Array.Reverse(ziffern);
        string ab = new string(ziffern);
        zahl = int.Parse(ab) - int.Parse(auf);
        schritte++;
        Console.WriteLine($"{ab} - {auf} = {zahl}");
    }
    Console.WriteLine($"Schritte: {schritte}");
  ''')]),
]
