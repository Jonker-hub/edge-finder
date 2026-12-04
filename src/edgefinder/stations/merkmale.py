"""Gedächtnis v2: Merkmale je Stück, damit Partner auch ohne gleiche Wörter zusammenfinden.

Ein Sprachmodell (Standard Haiku 5.5) beschreibt jedes Stück abstrakt, ohne Fachwörter der eigenen Welt:
- form:        wie sich etwas über die Zeit verändert (Verlauf), z. B. „Sprung, dann langsam fallend“
- rolle:       welche Rolle Dinge darin spielen, z. B. Vorrat, Engpass, knappes Gut, Vermittler, Signal
- akteure:     wer handelt wie, z. B. „Sammler horten“, „Händler gleichen Preisunterschiede aus“
- zeit:        Zeitmuster, z. B. saisonal, abends, verzögert nach Ereignis
- zweck:       wozu es da ist (getrennt vom Mechanismus, Runde 3 P2)
- mechanismus: ein Satz, wie es funktioniert, ohne Wörter der eigenen Welt
Die vorgeschlagenen Wörter sind Beispiele, keine feste Liste.
"""
from __future__ import annotations

import json
import time

from .. import llm
from ..events import EventLog
from ..store import Store

NAME = "gedaechtnis"

SYSTEM = """Du beschreibst einen Lexikonartikel so abstrakt, dass man ihn mit Dingen aus völlig anderen Bereichen
vergleichen kann. Benutze KEINE Fachwörter aus dem Bereich des Artikels, sondern allgemeine Wörter.
Antworte nur mit JSON in dieser Form:
{"form": "<wie sich etwas über die Zeit verändert, kurz; 'keine' wenn nichts>",
 "rolle": ["<abstrakte Rollen, 1-4 Stück, z. B. Vorrat, Engpass, knappes Gut, Vermittler, Signal, Puffer, Filter, Tauschmittel>"],
 "akteure": ["<wer handelt wie, 0-3 Stück, z. B. 'Sammler horten', 'Händler gleichen Preisunterschiede aus'>"],
 "zeit": ["<Zeitmuster, 0-3 Stück, z. B. saisonal, täglich, verzögert nach Ereignis, einmalig>"],
 "zweck": "<wozu es da ist, ein kurzer Satz>",
 "mechanismus": "<wie es funktioniert, ein Satz, ohne Wörter aus dem Bereich des Artikels>"}
Die Beispiele sind Vorschläge, keine feste Liste. Kurz und konkret, deutsch."""


class Merkmale:
    def __init__(self, store: Store, log: EventLog | None = None, modell: str = llm.HAIKU):
        self.store, self.log, self.modell = store, log, modell
        store.db.executescript("""
        CREATE TABLE IF NOT EXISTS merkmale (
          titel TEXT PRIMARY KEY, form TEXT, rolle TEXT, akteure TEXT, zeit TEXT, zweck TEXT, mechanismus TEXT,
          modell TEXT, ts INTEGER);""")

    def offen(self) -> list[tuple[str, str]]:
        return list(self.store.db.execute(
            "SELECT e.titel, e.text FROM erlebnisse e LEFT JOIN merkmale m ON m.titel = e.titel "
            "WHERE m.titel IS NULL GROUP BY e.titel ORDER BY MIN(e.nr)"))

    def run(self, limit: int = 150) -> dict:
        if not llm.schluessel():
            return {"erledigt": 0, "fehler": ["kein API-Schlüssel"], "offen": len(self.offen())}
        stats = {"erledigt": 0, "fehler": [], "tokens_in": 0, "tokens_out": 0}
        reihe = 0
        for titel, text in self.offen()[:limit]:
            try:
                txt, use = llm.frage(SYSTEM, f"Titel: {titel}\n\n{text[:6000]}", self.modell)
                m = llm.json_aus(txt)
                reihe = 0
            except (llm.LLMError, json.JSONDecodeError) as ex:
                stats["fehler"].append(f"{titel}: {str(ex)[:150]}")
                reihe += 1
                if reihe >= 3:
                    break
                continue
            self.store.db.execute(
                "INSERT OR REPLACE INTO merkmale(titel, form, rolle, akteure, zeit, zweck, mechanismus, modell, ts) "
                "VALUES(?,?,?,?,?,?,?,?,?)",
                (titel, str(m.get("form", ""))[:200], json.dumps(m.get("rolle", []), ensure_ascii=False),
                 json.dumps(m.get("akteure", []), ensure_ascii=False), json.dumps(m.get("zeit", []), ensure_ascii=False),
                 str(m.get("zweck", ""))[:300], str(m.get("mechanismus", ""))[:400], self.modell, int(time.time())))
            self.store.db.commit()
            stats["erledigt"] += 1
            stats["tokens_in"] += use.get("input_tokens", 0)
            stats["tokens_out"] += use.get("output_tokens", 0)
        stats["offen"] = len(self.offen())
        if self.log and stats["erledigt"]:
            self.log.emit(NAME, NAME, "merkmale", f"{stats['erledigt']} Stücke mit Merkmalen beschrieben, {stats['offen']} offen",
                          daten={k: v for k, v in stats.items() if k != "fehler"})
        if self.log and stats["fehler"]:
            self.log.emit(NAME, NAME, "fehler", "Merkmale: Sprachmodell-Fehler", daten={"fehler": stats["fehler"][:3]})
        return stats
