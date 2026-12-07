#!/usr/bin/env python3
"""Führt alle Beispiele, Lektionsprogramme (```cs-run) und Musterlösungen wirklich aus.

Aufruf (nach build.py):  python3 pruefen.py
Ein ```cs-run-Block braucht danach einen ```ausgabe-Block, davor oder danach optional ```eingabe.
Braucht nur das .NET-10-SDK, keine NuGet-Pakete.
"""
import json, os, re, subprocess, sys, tempfile

HIER = os.path.dirname(os.path.abspath(__file__))
INHALTE = os.path.join(HIER, "..", "..", "src", "CSharpLernen.Engine", "Inhalte")


def bloecke(text):
    return [(m[1].strip(), m[2]) for m in re.finditer(r"^```([^\n]*)\n(.*?)^```[ \t]*$", text, re.M | re.S)]


def zeilen(text):
    z = [x.rstrip() for x in text.replace("\r\n", "\n").split("\n")]
    while z and not z[-1]:
        z.pop()
    return z


def sammeln():
    auftraege, soll = [], {}
    kurs = json.load(open(os.path.join(INHALTE, "Lektionen.json"), encoding="utf-8"))
    for l in kurs["lessons"]:
        auftraege.append({"id": f"{l['id']}:beispiel", "code": l["example"], "inputs": l["exampleInput"]})
        b = bloecke(l["explanation"])
        n = 0
        for i, (art, code) in enumerate(b):
            if art != "cs-run":
                continue
            n += 1
            ein, aus = [], None
            for art2, inhalt in b[i + 1:i + 3]:
                if art2 == "eingabe":
                    ein = zeilen(inhalt) or [""]
                elif art2 == "ausgabe":
                    aus = inhalt
                    break
                else:
                    break
            name = f"{l['id']}:text{n}"
            auftraege.append({"id": name, "code": code, "inputs": ein})
            if aus is None:
                raise SystemExit(f"{name}: kein ausgabe-Block")
            soll[name] = zeilen(aus)
        for a in l["exercises"]:
            for t, test in enumerate(a["tests"]):
                name = f"{a['id']}:test{t + 1}"
                auftraege.append({"id": name, "code": a["solution"], "inputs": test["input"]})
                soll[name] = (a["compare"], zeilen(test["expected"]))
    return auftraege, soll


def main():
    auftraege, soll = sammeln()
    subprocess.run(["dotnet", "build", "-c", "Release", "-v", "q", os.path.join(HIER, "pruefer")], check=True,
                   stdout=subprocess.DEVNULL)
    with tempfile.NamedTemporaryFile("w", suffix=".json", delete=False, encoding="utf-8") as f:
        json.dump(auftraege, f, ensure_ascii=False)
    r = subprocess.run(["dotnet", os.path.join(HIER, "pruefer", "bin", "Release", "net10.0", "pruefer.dll"), f.name],
                       capture_output=True, text=True, check=True)
    os.unlink(f.name)
    fehler = []
    for e in json.loads(r.stdout.strip().split("\n")[-1]):
        name, ist = e["id"], zeilen(e["ausgabe"])
        if not e["ok"]:
            fehler.append(f"{name}: {e['fehler']}")
            continue
        s = soll.get(name)
        if isinstance(s, list) and s != ist:
            fehler.append(f"{name}: Ausgabe passt nicht\n  soll {s}\n  ist  {ist}")
        elif isinstance(s, tuple):
            art, erwartet = s
            norm = lambda z: re.sub(r"\W+", "", " ".join(z)).lower()
            # Die genaue Bewertung macht die App (dotnet test); hier grob ohne Satzzeichen und Leerraum.
            if art == "exact" and norm(erwartet) not in norm(ist):
                fehler.append(f"{name}: Lösung liefert {ist}, erwartet {erwartet}")
    print(f"{len(auftraege)} Programme ausgeführt, {len(fehler)} Fehler")
    for x in fehler:
        print(x)
    sys.exit(1 if fehler else 0)


if __name__ == "__main__":
    main()
