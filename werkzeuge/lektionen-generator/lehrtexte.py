"""Letzter Schritt von build.py: ausführliche Lektionstexte, Reihenfolge und Aufgabentexte ohne Pfeilschreibweise.

- erklaerungen/lNN.md ersetzt die Erklärung einer Lektion. Kopfzeilen davor: "titel:", "intro:", "note:".
- REIHENFOLGE legt den Lernpfad fest. Die IDs bleiben, damit gespeicherte Lernstände passen.
- Beispiele "Eingabe → Ausgabe" fliegen aus den Aufgabentexten: Die App zeigt darunter die echten Testdaten.
"""
import os, re
import gen

ORDNER = os.path.join(os.path.dirname(os.path.abspath(__file__)), "erklaerungen")

REIHENFOLGE = ["l01", "l02", "l03", "l04", "l05", "l06", "l28", "l07",
               "l08", "l09", "l10", "l11", "l12", "l19", "l13", "l14", "l15",
               "l16", "l17", "l18", "l20", "l21", "l22", "l23", "l24", "l25", "l26", "l27"]
STUFE = {"l19": 2}


def ohne_pfeile(text):
    text = re.sub(r"\n*^```[^\n]*\n(?:(?!^```).)*?→.*?^```[ \t]*$", "", text, flags=re.M | re.S)
    return text.strip()


def als_ausgabe(text):
    """Blöcke ohne Sprachangabe in Aufgabentexten sind Programmausgabe, kein Quelltext."""
    offen, zeilen = False, []
    for z in text.split("\n"):
        if z.startswith("```"):
            if not offen and z.strip() == "```":
                z = "```ausgabe"
            offen = not offen
        zeilen.append(z)
    return "\n".join(zeilen)


def korrekturen(lektionen):
    a = next(a for a in lektionen["l19"]["exercises"] if a["id"] == "l19a8")
    a["task"] += "\n\nGab es keine einzige gültige Zahl, erscheint statt des Durchschnitts `Keine gültige Zahl eingegeben.`"
    alt = 'Console.WriteLine($"Durchschnitt: {(double)summe / anzahl:F2}");\n'
    assert alt in a["solution"]
    a["solution"] = a["solution"].replace(alt, 'if (anzahl > 0)\n{\n    ' + alt
        + '}\nelse\n{\n    Console.WriteLine("Keine gültige Zahl eingegeben.");\n}\n')
    a["tests"] = a["tests"] + [{"input": ["abc", "fertig"], "expected": "Ungültig: abc\nKeine gültige Zahl eingegeben."}]
    assert a["hint"].endswith("brauchst du beide.")
    a["hint"] = a["hint"][:-1] + ", und ohne eine einzige gültige Zahl darf nicht geteilt werden."
    # Beispiele, die früher als Pfeilschreibweise im Text standen und die Ausgabeform zeigen.
    for lid, aid in (("l20", "l20a2"), ("l20", "l20a3"), ("l26", "l26a2"), ("l26", "l26a3")):
        p = next(a for a in lektionen[lid]["exercises"] if a["id"] == aid)
        marke = {"l20a2": "Umfang: 31,42", "l20a3": "Anzahl Pizzen: 4"}.get(aid, "Versuche: ")
        t = next(t for t in p["tests"] if marke in t["expected"])
        eingaben = ", ".join(f"`{x}`" for x in t["input"])
        p["task"] += f"\n\nBeispiel mit den Eingaben {eingaben}:\n\n```ausgabe\n{t['expected']}\n```"
    q = next(q for q in lektionen["l10"]["quiz"] if q["question"] == "Womit endet jeder case-Block?")
    q["question"] = "Womit beendest du normalerweise einen case-Zweig, der Befehle enthält?"
    q["explanation"] = ("Meist mit break. Auch ein anderer Sprung wie return beendet den Zweig. Nur ein case ohne eigene Befehle "
                        "darf direkt in den nächsten führen.")


def anwenden():
    lektionen = {l["id"]: l for l in gen.LESSONS}
    assert set(lektionen) == set(REIHENFOLGE), sorted(set(lektionen) ^ set(REIHENFOLGE))
    for lid, l in lektionen.items():
        datei = os.path.join(ORDNER, lid + ".md")
        if os.path.exists(datei):
            kopf, trenner, text = ("\n" + open(datei, encoding="utf-8").read()).partition("\n---\n")
            if not trenner:
                kopf, text = "", kopf
            for zeile in kopf.strip().splitlines():
                schluessel, _, wert = zeile.partition(":")
                feld = {"titel": "title", "intro": "intro", "note": "note"}[schluessel.strip()]
                l[feld] = wert.strip()
            l["explanation"] = text.strip()
        l["stage"] = STUFE.get(lid, l["stage"])
        for a in l["exercises"]:
            a["task"] = als_ausgabe(ohne_pfeile(a["task"]))
    korrekturen(lektionen)
    gen.LESSONS[:] = [lektionen[i] for i in REIHENFOLGE]
