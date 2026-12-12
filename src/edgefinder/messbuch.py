"""Messbuch (Bauplan v1.4, Pflicht): je Gehirn bzw. Gehirntyp, was aus seinen Gedanken wird.

Je Gehirn: Takte mit Claude-Urteil, Anteil Treffer/Ahnung, Neuheit (Weltenpaar zum ersten Mal), Duplikatquote
(gleiches Stückpaar schon einmal), Richter-Note im Gegenprüfen, Fangpaare, Datentest-Ergebnisse und die
Filterkaskade (Takte → Treffer+Ahnung → passt → bestanden). Ergebnis auch in data/messbuch.json für die Darstellung.
"""
from __future__ import annotations

import json
import sqlite3
import time

from . import config, gehirne


def _tabellen(db: sqlite3.Connection) -> set[str]:
    return {r[0] for r in db.execute("SELECT name FROM sqlite_master WHERE type='table'")}


def messen(pfad) -> dict:
    db = sqlite3.connect(f"file:{pfad}?mode=ro", uri=True)
    try:
        t = _tabellen(db)
        m = {"takte": 0, "treffer": 0, "ahnung": 0, "nichts": 0, "neuheit": None, "duplikate": None,
             "geprueft": 0, "passt": 0, "teilweise": 0, "passt_nicht": 0, "abbruch": 0, "richter_note": None,
             "fang": 0, "fang_angenommen": 0, "datentests": 0, "bestanden": 0, "durchgefallen": 0, "ohne_daten": 0}
        if "gedanken" in t:
            paare, stuecke, neu, dup = set(), set(), 0, 0
            for a, b, wa, wb, u in db.execute("SELECT anker, partner, welt_a, welt_b, urteil FROM gedanken ORDER BY nr"):
                m["takte"] += 1
                m[u] = m.get(u, 0) + 1
                w, s = frozenset((wa, wb)), frozenset((a, b))
                neu += w not in paare
                dup += s in stuecke
                paare.add(w)
                stuecke.add(s)
            if m["takte"]:
                m["neuheit"], m["duplikate"] = round(neu / m["takte"], 3), round(dup / m["takte"], 3)
        if "pruefungen" in t:
            noten = []
            for fang, u, p, ab in db.execute("SELECT fang, urteil, wahrscheinlichkeit, abbruch FROM pruefungen"):
                if fang:
                    m["fang"] += 1
                    m["fang_angenommen"] += u == "passt"
                    continue
                m["geprueft"] += 1
                m[u] = m.get(u, 0) + 1
                m["abbruch"] += bool(ab)
                if p is not None:
                    noten.append(p)
            if noten:
                m["richter_note"] = round(sum(noten) / len(noten), 3)
        if "datentests" in t:
            for (e,) in db.execute("SELECT ergebnis FROM datentests"):
                m["datentests"] += 1
                k = e if e in ("bestanden", "durchgefallen") else "ohne_daten"
                m[k] += 1
        r = db.execute("SELECT value FROM station_memory WHERE station='gehirn' AND key='geboren'").fetchone()
        m["geboren"] = json.loads(r[0]) if r else None
        m["kaskade"] = [m["takte"], m["treffer"] + m["ahnung"], m["passt"], m["bestanden"]]
        return m
    finally:
        db.close()


def alle() -> dict:
    out = {"zeit": time.strftime("%Y-%m-%d %H:%M"), "gehirne": {}}
    for g in gehirne.alle():
        if g.charakter and g.db.exists():
            out["gehirne"][g.id] = {"name": g.name, "typ": g.charakter.get("typ", ""), **messen(g.db)}
    (config.DATA_DIR / "messbuch.json").write_text(json.dumps(out, ensure_ascii=False, indent=1), encoding="utf-8")
    return out


def tabelle(d: dict) -> str:
    kopf = f"{'Gehirn':38} {'Takte':>5} {'Tr':>3} {'Ah':>3} {'Neu':>5} {'Dup':>5} {'Gepr':>4} {'passt':>5} {'Note':>5} {'Fang':>6} {'Test':>4} {'best':>4}  Kaskade"
    zeilen = [kopf]
    for gid, m in d["gehirne"].items():
        f = lambda x: "–" if x is None else f"{x:.2f}"  # noqa: E731
        zeilen.append(f"{m['name'][:38]:38} {m['takte']:>5} {m['treffer']:>3} {m['ahnung']:>3} {f(m['neuheit']):>5} "
                      f"{f(m['duplikate']):>5} {m['geprueft']:>4} {m['passt']:>5} {f(m['richter_note']):>5} "
                      f"{m['fang_angenommen']:>2}/{m['fang']:<3} {m['datentests']:>4} {m['bestanden']:>4}  "
                      + " → ".join(map(str, m["kaskade"])))
    return "\n".join(zeilen)
