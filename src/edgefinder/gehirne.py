"""Mehrere Gehirne nebeneinander. Jedes hat eigenen Ordner, eigene Datenbank, eigenes Ereignis-Log.

gehirn-0 „Vorbereitung“: der bisherige Stand seit 30.11. (Pegel, Strom, CS2-Kisten), Daten in data/.
test-1-runde-1: startet mit leerem Gedächtnis und lernt über einen künstlichen Lebenslauf.
"""
from __future__ import annotations

import json
from dataclasses import dataclass
from pathlib import Path

from . import config

CHAR_DIR = Path(__file__).resolve().parent / "charaktere"


@dataclass
class Gehirn:
    id: str
    name: str
    db: Path
    events: Path
    charakter: dict | None = None


def alle() -> list[Gehirn]:
    out = [Gehirn("gehirn-0", "Vorbereitung", config.DB_PATH, config.EVENT_DIR)]
    for p in sorted(CHAR_DIR.glob("*.json")):
        c = json.loads(p.read_text(encoding="utf-8"))
        ordner = config.DATA_DIR / "gehirne" / c["id"]
        out.append(Gehirn(c["id"], c["name"], ordner / "gehirn.db", ordner / "events", c))
    return out


def hole(gid: str) -> Gehirn:
    for g in alle():
        if g.id == gid:
            return g
    raise KeyError(f"Unbekanntes Gehirn: {gid}")
