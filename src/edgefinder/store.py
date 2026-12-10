"""SQLite-Speicher für Zeitreihen und das Gedächtnis der Stationen."""
from __future__ import annotations

import json
import sqlite3
import time
from pathlib import Path
from typing import Iterable

SCHEMA = """
CREATE TABLE IF NOT EXISTS series (
  id TEXT PRIMARY KEY, source TEXT NOT NULL, name TEXT NOT NULL, unit TEXT, meta TEXT
);
CREATE TABLE IF NOT EXISTS points (
  series_id TEXT NOT NULL, ts INTEGER NOT NULL, value REAL NOT NULL,
  PRIMARY KEY (series_id, ts)
);
CREATE TABLE IF NOT EXISTS station_memory (
  station TEXT NOT NULL, key TEXT NOT NULL, value TEXT NOT NULL, updated INTEGER NOT NULL,
  PRIMARY KEY (station, key)
);
CREATE TABLE IF NOT EXISTS anomalies (
  id TEXT PRIMARY KEY, ts INTEGER NOT NULL, detector TEXT NOT NULL, series TEXT NOT NULL,
  score REAL NOT NULL, priority REAL NOT NULL, details TEXT NOT NULL
);
CREATE INDEX IF NOT EXISTS idx_anom_series ON anomalies(series, detector, ts);
CREATE TABLE IF NOT EXISTS erlebnisse (
  nr INTEGER PRIMARY KEY AUTOINCREMENT, ts INTEGER NOT NULL, alter_j REAL NOT NULL, phase TEXT NOT NULL,
  stufe TEXT NOT NULL, quelle TEXT NOT NULL, welt TEXT NOT NULL, titel TEXT NOT NULL, text TEXT NOT NULL,
  weg TEXT NOT NULL, von TEXT, links TEXT NOT NULL
);
CREATE INDEX IF NOT EXISTS idx_erl_titel ON erlebnisse(titel);
"""


class Store:
    def __init__(self, path: Path):
        path.parent.mkdir(parents=True, exist_ok=True)
        self.db = sqlite3.connect(str(path))
        self.db.executescript(SCHEMA)
        cols = {r[1] for r in self.db.execute("PRAGMA table_info(erlebnisse)")}
        if "kategorien" not in cols:
            self.db.execute("ALTER TABLE erlebnisse ADD COLUMN kategorien TEXT NOT NULL DEFAULT '[]'")

    def close(self) -> None:
        self.db.commit()
        self.db.close()

    # Reihen
    def upsert_series(self, sid: str, source: str, name: str, unit: str = "", meta: dict | None = None) -> None:
        self.db.execute(
            "INSERT INTO series(id,source,name,unit,meta) VALUES(?,?,?,?,?) "
            "ON CONFLICT(id) DO UPDATE SET name=excluded.name, unit=excluded.unit, meta=excluded.meta",
            (sid, source, name, unit, json.dumps(meta or {}, ensure_ascii=False)),
        )

    def add_points(self, sid: str, points: Iterable[tuple[int, float]]) -> int:
        cur = self.db.executemany(
            "INSERT OR IGNORE INTO points(series_id,ts,value) VALUES(?,?,?)",
            [(sid, int(t), float(v)) for t, v in points],
        )
        self.db.commit()
        return cur.rowcount if cur.rowcount is not None else 0

    def points(self, sid: str, since: int | None = None) -> list[tuple[int, float]]:
        q, a = "SELECT ts,value FROM points WHERE series_id=?", [sid]
        if since is not None:
            q += " AND ts>=?"
            a.append(int(since))
        return [(int(t), float(v)) for t, v in self.db.execute(q + " ORDER BY ts", a)]

    def series_ids(self) -> list[str]:
        return [r[0] for r in self.db.execute("SELECT id FROM series ORDER BY id")]

    def series_name(self, sid: str) -> str:
        r = self.db.execute("SELECT name FROM series WHERE id=?", (sid,)).fetchone()
        return r[0] if r else sid

    def count_points(self) -> dict[str, int]:
        return {s: n for s, n in self.db.execute("SELECT series_id, COUNT(*) FROM points GROUP BY series_id")}

    # Gedächtnis je Station
    def remember(self, station: str, key: str, value) -> None:
        self.db.execute(
            "INSERT INTO station_memory(station,key,value,updated) VALUES(?,?,?,?) "
            "ON CONFLICT(station,key) DO UPDATE SET value=excluded.value, updated=excluded.updated",
            (station, key, json.dumps(value, ensure_ascii=False), int(time.time())),
        )
        self.db.commit()

    def recall(self, station: str, key: str, default=None):
        r = self.db.execute("SELECT value FROM station_memory WHERE station=? AND key=?", (station, key)).fetchone()
        return json.loads(r[0]) if r else default

    # Anomalien (gehören der Station Überraschung)
    def add_anomaly(self, aid: str, ts: int, detector: str, series: str, score: float, priority: float, details: dict) -> None:
        self.db.execute(
            "INSERT OR REPLACE INTO anomalies(id,ts,detector,series,score,priority,details) VALUES(?,?,?,?,?,?,?)",
            (aid, ts, detector, series, score, priority, json.dumps(details, ensure_ascii=False)),
        )
        self.db.commit()

    def recent_anomalies(self, series: str, detector: str, since: int) -> list[tuple[int, float]]:
        return list(self.db.execute(
            "SELECT ts, score FROM anomalies WHERE series=? AND detector=? AND ts>=? ORDER BY ts",
            (series, detector, since),
        ))

    def last_anomalies(self, limit: int = 20) -> list[tuple]:
        return list(self.db.execute(
            "SELECT ts, detector, series, score, priority, details FROM anomalies ORDER BY ts DESC LIMIT ?", (limit,)
        ))

    # Erlebnisse (Rohfunde aus Texten, Gehirne ab Test 1)
    def add_erlebnis(self, e: dict) -> int:
        cur = self.db.execute(
            "INSERT INTO erlebnisse(ts,alter_j,phase,stufe,quelle,welt,titel,text,weg,von,links,kategorien) VALUES(?,?,?,?,?,?,?,?,?,?,?,?)",
            (int(e["ts"]), float(e["alter"]), e["phase"], e["stufe"], e["quelle"], e["welt"], e["titel"], e["text"],
             e["weg"], e.get("von"), json.dumps(e.get("links", []), ensure_ascii=False),
             json.dumps(e.get("kategorien", []), ensure_ascii=False)),
        )
        self.db.commit()
        return int(cur.lastrowid)

    def erlebnisse(self, limit: int = 20) -> list[tuple]:
        return list(self.db.execute(
            "SELECT nr, alter_j, phase, welt, titel, weg, von, length(text) FROM erlebnisse ORDER BY nr DESC LIMIT ?", (limit,)
        ))

    def erlebnis_stats(self) -> dict:
        n, welten, titel = self.db.execute("SELECT COUNT(*), COUNT(DISTINCT welt), COUNT(DISTINCT titel) FROM erlebnisse").fetchone()
        return {"erlebnisse": n, "welten": welten, "verschiedene_titel": titel}
