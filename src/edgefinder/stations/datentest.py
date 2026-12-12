"""Station Datentest (Bewerten Teil 2). Bauplan docs/09, Abschnitt 5, und Grundsatz G8.

Erst die Vermutung, dann die Daten: Ein Gedanke, der das Gegenprüfen mit „passt“ bestanden hat, wird zuerst in eine
testbare Vermutung übersetzt („wenn A sich ändert, ändert sich B n Takte später in Richtung +/-“). Erst ganz am Ende
wählt der Übersetzer, welche freien Daten, welcher Takt (Stunde, Tag, Woche, Monat) und welcher Zeitversatz.
Freie Daten: Wikipedia-Seitenaufrufe zu jedem Artikel (sources/seitenaufrufe.py) und die gesammelten Reihen von
Gehirn 0 (Pegel, Strom, CS2-Kisten). Kein Schlüssel, kein Geld.

Der Prüfer ist streng, getrennt und kein Gehirntyp: reine Rechnung in stations/vorlauftest.py (Änderungen statt Stände,
eigene Vergangenheit abgezogen, Zufallsvergleich, versiegelter Teil einmal geöffnet).
Ergebnis: bestanden → Vorhersage festgeschrieben, Ereignis zum Lernen · durchgefallen / nicht prüfbar → Irrtumsliste
mit „wo bricht die Kette“. Noch offen: „Schon bekannt?“-Suche (Stufe 1) und das Abwarten echter Vorhersagen.
"""
from __future__ import annotations

import json
import random
import time

from .. import config, llm
from ..events import EventLog
from ..sources import seitenaufrufe
from ..store import Store
from . import budget, gegenpruefen, vorlauftest

NAME = "datentest"
STANDARD = {"pro_lauf": 1, "claude_pro_tag": 20, "modell": "sonnet"}

SYSTEM = """Du übersetzt einen geprüften Gedanken in eine einzige testbare Vermutung über einen zeitlichen Vorlauf.
Zuerst die Vermutung in Worten, erst danach wählst du Daten, Takt und Zeitversatz, und zwar nur aus diesen freien Daten:
- "wiki": Wikipedia-Seitenaufrufe pro Tag zu einem Artikel (Sprache de oder en, genauer Artikeltitel), ab 2023.
  Misst Aufmerksamkeit für ein Thema.
- "reihe": gesammelte Reihen (seit Ende Oktober 2026, stündlich): {reihen}
Takt: "stunde" (nur reihe), "tag", "woche" oder "monat". Versatz: um wie viele Takte die führende Größe vorausläuft (1-12).
Wenn sich der Gedanke damit nicht ehrlich prüfen lässt, sag das; nichts zurechtbiegen. Antworte nur mit JSON:
{"pruefbar": true|false, "vermutung": "<ein Satz>",
 "fuehrend": {"quelle": "wiki"|"reihe", "id": "<Artikeltitel oder Reihen-ID>", "sprache": "de"|"en"},
 "folgend": {"quelle": "wiki"|"reihe", "id": "...", "sprache": "de"|"en"},
 "richtung": "+"|"-", "takt": "stunde"|"tag"|"woche"|"monat", "versatz": <1..12>,
 "warum": "<warum diese Daten, dieser Takt, dieser Versatz>"}"""


class Datentest:
    def __init__(self, store: Store, log: EventLog | None, charakter: dict, rnd: random.Random | None = None):
        self.store, self.log = store, log
        self.cfg = {**STANDARD, **(charakter.get(NAME) or {})}
        self.rnd = rnd or random.Random()
        store.db.executescript(gegenpruefen.SCHEMA + """
        CREATE TABLE IF NOT EXISTS datentests (
          nr INTEGER PRIMARY KEY AUTOINCREMENT, ts INTEGER NOT NULL, pruefung INTEGER NOT NULL, gedanke INTEGER,
          vermutung TEXT NOT NULL, plan TEXT NOT NULL, ergebnis TEXT NOT NULL, werte TEXT NOT NULL,
          bricht TEXT, vorhersage TEXT);""")

    def offen(self) -> tuple | None:
        return self.store.db.execute(
            "SELECT p.nr, p.gedanke, g.anker, g.partner, g.antwort, p.pruefpunkte FROM pruefungen p "
            "JOIN gedanken g ON g.nr = p.gedanke WHERE p.urteil = 'passt' AND p.fang = 0 "
            "AND NOT EXISTS (SELECT 1 FROM datentests d WHERE d.pruefung = p.nr) ORDER BY p.nr LIMIT 1").fetchone()

    @staticmethod
    def reihen() -> dict[str, str]:
        from ..store import Store as S
        if not config.DB_PATH.exists():
            return {}
        s = S(config.DB_PATH)
        try:
            return {sid: s.series_name(sid) for sid in s.series_ids()}
        finally:
            s.close()

    def daten(self, seite: dict, takt: str) -> dict[int, float]:
        if seite.get("quelle") == "wiki":
            pts = seitenaufrufe.taeglich(str(seite["id"]), seite.get("sprache") or "de")
            return vorlauftest.buckets(pts, takt, summe=True)
        s = Store(config.DB_PATH)
        try:
            return vorlauftest.buckets(s.points(str(seite["id"])), takt, summe=False)
        finally:
            s.close()

    def plan(self, fall: tuple) -> dict:
        pnr, gnr, anker, partner, antwort, punkte = fall
        ant = json.loads(antwort)
        reihen = self.reihen()
        txt = (f"Gedanke ({anker} × {partner}): {ant.get('verbindung', '')}\nÜbertragung: {ant.get('uebertragung', '')}\n"
               f"Prüfpunkte aus dem Gegenprüfen: {json.loads(punkte)}")
        sysp = SYSTEM.replace("{reihen}", json.dumps(reihen, ensure_ascii=False))
        p = llm.json_aus(llm.frage(sysp, txt, self.cfg["modell"], timeout=150, versuche=1))
        budget.zaehlen(self.store, NAME)
        return p

    def teste(self, fall: tuple) -> dict:
        pnr, gnr, anker, partner, _, _ = fall
        p = self.plan(fall)
        werte, vorhersage = {}, None
        if not p.get("pruefbar") or not p.get("fuehrend") or not p.get("folgend"):
            erg, bricht = "nicht_pruefbar", p.get("warum") or "mit freien Daten nicht prüfbar"
        else:
            takt = p.get("takt") if p.get("takt") in vorlauftest.TAKT_S else "tag"
            if takt == "stunde" and "wiki" in (p["fuehrend"].get("quelle"), p["folgend"].get("quelle")):
                takt = "tag"
            lag = max(1, min(12, int(p.get("versatz") or 1)))
            richtung = -1 if str(p.get("richtung")).strip() == "-" else 1
            try:
                dx, dy = vorlauftest.aenderungen(self.daten(p["fuehrend"], takt), self.daten(p["folgend"], takt))
                werte = vorlauftest.pruefen(dx, dy, lag, richtung, self.rnd)
                erg, bricht = werte["ergebnis"], werte.get("bricht", "")
            except Exception as ex:  # Daten nicht holbar: Kette bricht bei den Daten
                erg, bricht = "keine_daten", f"{type(ex).__name__}: {str(ex)[:160]}"
            p["takt"], p["versatz"] = takt, lag
            if erg == "bestanden":
                vorhersage = (f"Ab {time.strftime('%d.%m.%Y')}: Ändert sich {p['fuehrend']['id']}, ändert sich "
                              f"{p['folgend']['id']} {lag} {takt}(e) später in Richtung {'+' if richtung > 0 else '-'}.")
        self.store.db.execute(
            "INSERT INTO datentests(ts, pruefung, gedanke, vermutung, plan, ergebnis, werte, bricht, vorhersage) "
            "VALUES(?,?,?,?,?,?,?,?,?)",
            (int(time.time()), pnr, gnr, p.get("vermutung", ""), json.dumps(p, ensure_ascii=False), erg,
             json.dumps(werte, ensure_ascii=False), bricht, vorhersage))
        self.store.db.commit()
        if self.log:
            nach = "lernen" if erg == "bestanden" else "irrtumsliste"
            self.log.emit(NAME, nach, erg, f"{anker} × {partner}: {p.get('vermutung', '')} → {erg}"
                          + (f" ({bricht})" if bricht else ""), daten={"plan": p, "werte": werte, "gedanke": gnr})
        return {"gedanke": gnr, "anker": anker, "partner": partner, "vermutung": p.get("vermutung", ""),
                "plan": {k: p.get(k) for k in ("fuehrend", "folgend", "takt", "versatz", "richtung")},
                "ergebnis": erg, "bricht": bricht, "werte": werte}

    def run(self, n: int | None = None) -> list[dict]:
        out = []
        for _ in range(n or self.cfg["pro_lauf"]):
            fall = self.offen()
            if not fall:
                break
            if not budget.ok(self.store, NAME, self.cfg["claude_pro_tag"], 1):
                out.append({"status": "Tagesbudget für Claude verbraucht"})
                break
            try:
                out.append({**self.teste(fall), "status": "ok"})
            except (llm.LLMError, json.JSONDecodeError, ValueError) as ex:
                budget.bei_fehler(self.store, ex)
                out.append({"status": f"Claude nicht erreichbar: {str(ex)[:120]}"})
                break
        return out
