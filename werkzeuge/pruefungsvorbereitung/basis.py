"""Gemeinsame Bausteine für die Aufgaben der Prüfungsvorbereitung (C#Lab).

Jede Aufgabe hat ein verstecktes Prüfprogramm ("check"). Es läuft im Methodenrumpf von __Pruefung.Pruefen()
und nutzt die Werkzeuge aus src/CSharpLernen.Engine/Pruefprogramm.cs (K, Eig, Feld, Ktor, M, Neu, Ruf, Lies, Gleich …).
Musterlösungen ("solution") und typische Fehllösungen ("wrong") stehen nur im JSON; die Tests prüfen, dass jede
Musterlösung besteht und weder Startcode noch Fehllösung durchkommen.
"""

BLOECKE = []

START = """// Hier oben kannst du deine Klassen ausprobieren.
// Die Prüfung beachtet diesen Teil nicht.
Console.WriteLine("Bereit zum Testen.");

// Schreib deine Klassen unter diese Zeile.
"""


def block(bid, titel, beschreibung):
    BLOECKE.append({"id": bid, "title": titel, "description": beschreibung, "exercises": []})


def aufgabe(aid, titel, thema, text, loesung, pruef, falsch, tipp, start=START):
    BLOECKE[-1]["exercises"].append({
        "id": aid,
        "title": titel,
        "topic": thema,
        "task": text.strip("\n"),
        "starter": start.lstrip("\n"),
        "solution": loesung.lstrip("\n"),
        "hint": tipp.strip(),
        "compare": "exact",
        "tests": [],
        "requirements": [],
        "check": pruef.strip("\n"),
        "wrong": [f.lstrip("\n") for f in falsch],
    })


def uml(name, attribute=(), methoden=(), stereotyp=None, legende=True):
    """UML-Klassendiagramm als Textkasten (Monospace-Block in der App)."""
    kopf = [f"«{stereotyp}»", name] if stereotyp else [name]
    breite = max(len(z) for z in list(kopf) + list(attribute) + list(methoden)) + 2
    zeilen = ["┌" + "─" * breite + "┐"]
    zeilen += ["│ " + z.ljust(breite - 1) + "│" for z in kopf]
    zeilen.append("├" + "─" * breite + "┤")
    zeilen += ["│ " + z.ljust(breite - 1) + "│" for z in (attribute or [""])]
    zeilen.append("├" + "─" * breite + "┤")
    zeilen += ["│ " + z.ljust(breite - 1) + "│" for z in (methoden or [""])]
    zeilen.append("└" + "─" * breite + "┘")
    if legende:
        zeilen.append("+ öffentlich   - privat   # geschützt")
    return "```text\n" + "\n".join(zeilen) + "\n```"


def code(text):
    """Codeblock in der Aufgabe (z. B. Pseudocode oder ein vorhandener Konstruktorkopf)."""
    return "```csharp\n" + text.strip("\n") + "\n```"
