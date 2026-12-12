"""Mehrere Gehirne nebeneinander. Jedes hat eigenen Ordner, eigene Datenbank, eigenes Ereignis-Log.

gehirn-0 „Vorbereitung“: der bisherige Stand seit 30.11. (Pegel, Strom, CS2-Kisten), Daten in data/.
test-1-runde-1: startet mit leerem Gedächtnis und lernt über einen künstlichen Lebenslauf.

Gehirntypen (docs/08, v0.28): Charakter-Dateien mit „basis“ übernehmen den Lebenslauf eines anderen Charakters und
ändern nur einzelne Werte (tief zusammengeführt). Mit „start_von“ beginnt das Gehirn als Kopie des Gedächtnisses
eines anderen Gehirns (gleicher Startpunkt für einen fairen Vergleich); Gedanken und Prüfungen beginnen leer.
"""
from __future__ import annotations

import json
import sqlite3
import time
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


def _mischen(basis: dict, neu: dict) -> dict:
    out = dict(basis)
    for k, v in neu.items():
        out[k] = _mischen(out[k], v) if isinstance(v, dict) and isinstance(out.get(k), dict) else v
    return out


def _laden() -> dict[str, dict]:
    roh = {}
    for p in sorted(CHAR_DIR.glob("*.json")):
        c = json.loads(p.read_text(encoding="utf-8"))
        roh[c["id"]] = c
    fertig = {}
    for cid, c in roh.items():
        if c.get("basis"):
            b = {k: v for k, v in roh[c["basis"]].items() if k not in ("id", "name", "vorbild", "hinweis")}
            c = _mischen(b, c)
        fertig[cid] = c
    return fertig


def alle() -> list[Gehirn]:
    out = [Gehirn("gehirn-0", "Vorbereitung", config.DB_PATH, config.EVENT_DIR)]
    for cid, c in _laden().items():
        ordner = config.DATA_DIR / "gehirne" / cid
        out.append(Gehirn(cid, c["name"], ordner / "gehirn.db", ordner / "events", c))
    return out


def hole(gid: str) -> Gehirn:
    for g in alle():
        if g.id == gid:
            return g
    raise KeyError(f"Unbekanntes Gehirn: {gid}")


def anlegen(g: Gehirn) -> bool:
    """Gehirn mit „start_von“ beim ersten Lauf als Kopie des Startgehirns anlegen. True, wenn neu angelegt."""
    quelle = (g.charakter or {}).get("start_von")
    if not quelle or g.db.exists():
        return False
    src = hole(quelle).db
    if not src.exists():
        return False
    g.db.parent.mkdir(parents=True, exist_ok=True)
    tmp = g.db.with_suffix(".neu")
    a, b = sqlite3.connect(str(src)), sqlite3.connect(str(tmp))
    try:
        a.backup(b)  # sicher, auch wenn das Startgehirn gerade schreibt
        for t in ("gedanken", "pruefungen", "datentests"):
            b.execute(f"DROP TABLE IF EXISTS {t}")
        b.execute("DELETE FROM station_memory WHERE station IN ('arbeitsraum','gegenpruefen','datentest')")
        b.execute("INSERT OR REPLACE INTO station_memory(station,key,value,updated) VALUES('gehirn','geboren',?,?)",
                  (json.dumps({"ts": int(time.time()), "von": quelle}), int(time.time())))
        b.commit()
    finally:
        a.close()
        b.close()
    tmp.rename(g.db)
    return True
