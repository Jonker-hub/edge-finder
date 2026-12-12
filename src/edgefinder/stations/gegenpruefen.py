"""Station Gegenprüfen (Bewerten Teil 1, noch ohne Daten). Bauplan docs/09, Abschnitt 5.

Jeder Treffer und jede Ahnung aus dem Arbeitsraum (Tabelle `gedanken`) geht hier durch die sieben Sicherungen:
1. Gegenthesen wie Peter Thiel: zu jedem Gedanken Gegenthesen aufstellen und abwägen, ob sie wirklich anschlagen;
   was teilweise anschlägt, wird Prüfpunkt für den Datentest.
2. Merkmal für Merkmal (Patentprüfung): jede behauptete Entsprechung einzeln, kein Gesamteindruck.
3. Gegenbeweise zuerst (Geheimdienst-Analyse nach Heuer): erst sammeln, was dagegen spricht.
4. Ankläger, Verteidiger, Richter (Gericht, Red Team): Ankläger und Verteidiger in einem Aufruf (Haiku),
   der Richter getrennt, blind (Weltnamen durch A/B ersetzt, Reihenfolge zufällig) und mit anderem Modell (Sonnet).
5. Fangpaare (Flughafen-Röntgen): ab und zu ein unsinniges Paar mit erfundener Verbindung; nimmt der Richter es an,
   wird das als Fangfehler gezählt.
6. Abbruchregel vorher (Pre-mortem): zentrales Merkmal ohne Gegenstück oder mehr als 2 Zusatzannahmen → verworfen,
   egal was der Richter sagt. Steht fest, bevor der Richter urteilt.
7. Nein ist normal: Ablehnungs- und Fangquote im Stationsgedächtnis; sagt der Richter fast immer Ja, Warnung im Log.

Urteil grob: passt → Datentest · teilweise → geparkt (Abstellgleis) · passt nicht → Irrtumsliste.
Claude-Aufrufe aus dem eigenen Topf im Tagesbudget des Gehirns (stations/budget.py).
"""
from __future__ import annotations

import json
import random
import time

from .. import llm
from ..events import EventLog
from ..store import Store
from . import budget

NAME = "gegenpruefen"
STANDARD = {"pro_lauf": 1, "claude_pro_tag": 60, "anklaeger": "haiku", "richter": "sonnet", "fang": 0.15,
            "max_zusatz": 2}

ANKLAGE = """Du prüfst einen Gedanken, den ein anderer Agent gefunden hat: eine angebliche Verbindung zwischen zwei
Absätzen aus verschiedenen Gebieten, aus der ein Informationsvorsprung folgen soll. Du bist zuerst Ankläger, dann
Verteidiger. Arbeite in dieser Reihenfolge:
1. Gegenbeweise zuerst: was spricht dagegen (aus den Absätzen und aus allgemeinem Wissen)?
2. Gegenthesen wie Peter Thiel: 2-4 Gegenthesen, die den Gedanken umwerfen würden; je These: schlägt sie an
   (ja / teilweise / nein) und warum. „teilweise“ heißt: mit Daten prüfbar.
3. Merkmal für Merkmal: jede behauptete Entsprechung einzeln; gibt es auf der anderen Seite ein echtes Gegenstück?
   Markiere, welche Merkmale zentral sind.
4. Zusatzannahmen: welche Annahmen braucht der Gedanke, die in keinem Absatz stehen?
5. Verteidigung: das stärkste ehrliche Argument dafür.
Lieber verwerfen als verbiegen. Antworte nur mit JSON:
{"gegenbeweise": ["..."],
 "gegenthesen": [{"these": "...", "schlaegt_an": "ja"|"teilweise"|"nein", "warum": "..."}],
 "merkmale": [{"merkmal": "...", "gegenstueck": "... oder leer", "zentral": true|false, "haelt": true|false}],
 "zusatzannahmen": ["..."],
 "verteidigung": "...",
 "pruefpunkte": ["was der Datentest messen müsste"]}"""

RICHTER = """Du bist Richter. Du kennst weder den Erzeuger noch die Herkunft. Du bekommst zwei Absätze (Gebiet A und B),
eine behauptete Verbindung, die Anklage und die Verteidigung. Entscheide nüchtern, ob die Verbindung trägt und einen
prüfbaren Informationsvorsprung ergibt. Nein ist die normale Antwort; erfundene oder oberflächliche Verbindungen
(nur gemeinsame Wörter, reine Metapher) passen nicht. Antworte nur mit JSON:
{"urteil": "passt"|"teilweise"|"passt_nicht", "wahrscheinlichkeit": <0..1, dass die Verbindung trägt>,
 "begruendung": "<ein bis zwei Sätze>"}"""

SCHEMA = """
        CREATE TABLE IF NOT EXISTS gedanken (
          nr INTEGER PRIMARY KEY AUTOINCREMENT, ts INTEGER NOT NULL, alter_j REAL NOT NULL,
          anker TEXT NOT NULL, partner TEXT NOT NULL, welt_a TEXT NOT NULL, welt_b TEXT NOT NULL, wie TEXT NOT NULL,
          absatz_a TEXT NOT NULL, absatz_b TEXT NOT NULL, urteil TEXT NOT NULL, antwort TEXT NOT NULL, modell TEXT);
        CREATE TABLE IF NOT EXISTS pruefungen (
          nr INTEGER PRIMARY KEY AUTOINCREMENT, ts INTEGER NOT NULL, gedanke INTEGER, fang INTEGER NOT NULL,
          urteil TEXT NOT NULL, richter TEXT NOT NULL, wahrscheinlichkeit REAL, abbruch TEXT,
          anklage TEXT NOT NULL, pruefpunkte TEXT NOT NULL);"""


class Gegenpruefen:
    def __init__(self, store: Store, log: EventLog | None, charakter: dict, rnd: random.Random | None = None):
        self.store, self.log = store, log
        self.cfg = {**STANDARD, **(charakter.get(NAME) or {})}
        self.rnd = rnd or random.Random()
        store.db.executescript(SCHEMA)

    # Auswahl: erst Treffer, dann Ahnungen, jeweils die neuesten; jeder Gedanke genau einmal
    def offen(self, n: int) -> list[tuple]:
        return list(self.store.db.execute(
            "SELECT nr, anker, partner, welt_a, welt_b, absatz_a, absatz_b, urteil, antwort FROM gedanken g "
            "WHERE urteil IN ('treffer','ahnung') AND NOT EXISTS (SELECT 1 FROM pruefungen p WHERE p.gedanke = g.nr) "
            "ORDER BY urteil = 'treffer' DESC, nr DESC LIMIT ?", (n,)))

    def _fang(self) -> tuple | None:
        """Fangpaar: zwei zufällige Absätze aus verschiedenen Welten mit erfundener Verbindung."""
        z = list(self.store.db.execute(
            "SELECT welt, titel, substr(text, 1, 900) FROM erlebnisse WHERE weg != 'gedanke' AND length(text) > 300 "
            "ORDER BY random() LIMIT 6"))
        for a in z:
            for b in z:
                if a[0] != b[0]:
                    behauptung = (f"Wenn bei „{a[1]}“ etwas knapp wird, steigt eine Woche später zuverlässig das "
                                  f"Interesse an „{b[1]}“; wer das beobachtet, weiß es früher.")
                    return (None, a[1], b[1], a[0], b[0], a[2], b[2], "fang", json.dumps({"verbindung": behauptung}))
        return None

    @staticmethod
    def abbruch(anklage: dict, max_zusatz: int) -> str | None:
        """Abbruchregel, festgelegt vor dem Urteil des Richters."""
        for m in anklage.get("merkmale") or []:
            if isinstance(m, dict) and m.get("zentral") and (not str(m.get("gegenstueck") or "").strip() or m.get("haelt") is False):
                return f"zentrales Merkmal ohne Gegenstück: {m.get('merkmal', '')}"[:200]
        zusatz = anklage.get("zusatzannahmen") or []
        if len(zusatz) > max_zusatz:
            return f"{len(zusatz)} Zusatzannahmen (mehr als {max_zusatz})"
        return None

    def _richter(self, g: tuple, anklage: dict | None) -> dict:
        nr, anker, partner, wa, wb, aa, ab, urteil, antwort = g
        ant = json.loads(antwort)
        A, B = (aa, ab) if self.rnd.random() < 0.5 else (ab, aa)  # Reihenfolge zufällig, Weltnamen weg
        txt = (f"Absatz A:\n{A}\n\nAbsatz B:\n{B}\n\nBehauptete Verbindung: {ant.get('verbindung', '')}\n"
               f"Übertragung: {ant.get('uebertragung', '')}\n\n")
        if anklage:
            txt += ("Anklage (Gegenbeweise, Gegenthesen):\n" + json.dumps(
                {k: anklage.get(k) for k in ("gegenbeweise", "gegenthesen", "zusatzannahmen")}, ensure_ascii=False)
                + f"\n\nVerteidigung: {anklage.get('verteidigung', '')}")
        for name in (wa, wb):  # Herkunft verbergen
            if name and len(name) > 3:
                txt = txt.replace(name, "Gebiet")
        r = llm.json_aus(llm.frage(RICHTER, txt, self.cfg["richter"], timeout=150, versuche=1))
        budget.zaehlen(self.store, NAME)
        u = str(r.get("urteil", "passt_nicht")).lower().replace(" ", "_")
        r["urteil"] = u if u in ("passt", "teilweise", "passt_nicht") else "passt_nicht"
        return r

    def pruefe(self, g: tuple) -> dict:
        nr, anker, partner, wa, wb, aa, ab, urteil, antwort = g
        fang = urteil == "fang"
        anklage, abbruch = {}, None
        if not fang:
            ant = json.loads(antwort)
            txt = (f"Absatz A ({wa}, {anker}):\n{aa}\n\nAbsatz B ({wb}, {partner}):\n{ab}\n\n"
                   f"Gedanke: {ant.get('verbindung', '')}\nEntsprechungen: {ant.get('entsprechungen', '')}\n"
                   f"Übertragung: {ant.get('uebertragung', '')}\nEinwand des Erzeugers: {ant.get('dagegen', '')}")
            anklage = llm.json_aus(llm.frage(ANKLAGE, txt, self.cfg["anklaeger"], timeout=150, versuche=1))
            budget.zaehlen(self.store, NAME)
            abbruch = self.abbruch(anklage, self.cfg["max_zusatz"])
        r = self._richter(g, anklage or None)
        ende = "passt_nicht" if abbruch else r["urteil"]
        punkte = [t.get("these", "") for t in anklage.get("gegenthesen") or []
                  if isinstance(t, dict) and t.get("schlaegt_an") == "teilweise"] + list(anklage.get("pruefpunkte") or [])
        self.store.db.execute(
            "INSERT INTO pruefungen(ts, gedanke, fang, urteil, richter, wahrscheinlichkeit, abbruch, anklage, pruefpunkte) "
            "VALUES(?,?,?,?,?,?,?,?,?)",
            (int(time.time()), nr, int(fang), ende, json.dumps(r, ensure_ascii=False), _zahl(r.get("wahrscheinlichkeit")),
             abbruch, json.dumps(anklage, ensure_ascii=False), json.dumps(punkte, ensure_ascii=False)))
        self.store.db.commit()
        self._quoten(fang, r["urteil"])
        nach = {"passt": "datentest", "teilweise": "abstellgleis", "passt_nicht": "irrtumsliste"}[ende]
        if self.log:
            art = "fangpaar" if fang else ende
            self.log.emit(NAME, nach, art, f"{'Fangpaar' if fang else 'Gedanke'} {anker} × {partner}: {ende}"
                          + (f" (Abbruch: {abbruch})" if abbruch else ""),
                          daten={"gedanke": nr, "urteil": ende, "richter": r, "abbruch": abbruch, "pruefpunkte": punkte})
        return {"gedanke": nr, "anker": anker, "partner": partner, "fang": fang, "urteil": ende,
                "richter": r.get("urteil"), "p": r.get("wahrscheinlichkeit"), "abbruch": abbruch,
                "begruendung": r.get("begruendung", ""), "thesen": len(anklage.get("gegenthesen") or [])}

    def _quoten(self, fang: bool, richter: str) -> None:
        q = self.store.recall(NAME, "quoten", {"echt": 0, "ja": 0, "fang": 0, "fang_ja": 0})
        k = "fang" if fang else "echt"
        q[k] += 1
        if richter == "passt":
            q["fang_ja" if fang else "ja"] += 1
        self.store.remember(NAME, "quoten", q)
        if self.log and q["echt"] >= 20 and q["ja"] / q["echt"] > 0.8:
            self.log.emit(NAME, NAME, "warnung", f"Richter sagt fast immer Ja ({q['ja']}/{q['echt']})", daten=q)

    def run(self, n: int | None = None) -> list[dict]:
        out = []
        for _ in range(n or self.cfg["pro_lauf"]):
            # Ein Fall braucht bis zu 2 Aufrufe
            if not budget.ok(self.store, NAME, self.cfg["claude_pro_tag"], 2):
                out.append({"status": "Tagesbudget für Claude verbraucht"})
                break
            g = self._fang() if self.rnd.random() < self.cfg["fang"] else None
            if g is None:
                liste = self.offen(1)
                if not liste:
                    break
                g = liste[0]
            try:
                out.append({**self.pruefe(g), "status": "ok"})
            except (llm.LLMError, json.JSONDecodeError, ValueError, KeyError) as ex:
                budget.bei_fehler(self.store, ex)
                out.append({"status": f"Claude nicht erreichbar: {str(ex)[:120]}", "gedanke": g[0]})
                break
        return out


def _zahl(x) -> float | None:
    try:
        return max(0.0, min(1.0, float(x)))
    except (TypeError, ValueError):
        return None
