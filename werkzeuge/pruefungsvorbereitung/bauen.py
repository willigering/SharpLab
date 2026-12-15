#!/usr/bin/env python3
"""Baut src/CSharpLernen.Engine/Inhalte/Pruefungsvorbereitung.json aus den Teilen teil1.py bis teil6.py.

Aufruf: python3 werkzeuge/pruefungsvorbereitung/bauen.py
"""
import json
import pathlib
import sys

hier = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(hier))

import basis  # noqa: E402
import teil1, teil2, teil3, teil4, teil5, teil6  # noqa: E402,F401

ziel = hier.parent.parent / "src" / "CSharpLernen.Engine" / "Inhalte" / "Pruefungsvorbereitung.json"
ziel.write_text(json.dumps({"levels": basis.BLOECKE}, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
anzahl = sum(len(b["exercises"]) for b in basis.BLOECKE)
print(f"{anzahl} Aufgaben in {len(basis.BLOECKE)} Themenblöcken -> {ziel}")
