"""Station Arbeitsraum mit Takt (v1): hier treffen sich Gedanken.

Ein Takt:
1. Anker ziehen: geordneter Zufall über das Gedächtnis. Was hell leuchtet, kommt eher dran; Markiertes zählt
   doppelt; was schon oft Anker war, leuchtet schwächer (Gewöhnung).
2. Absatz wählen: Gedanken treffen sich als Aussagen, nicht als ganze Artikel. Aus dem Anker wird der Absatz
   genommen, der die seltensten Begriffe trägt.
3. Partner holen (aus anderen Welten): 2 über gemeinsame Begriffe (Teil weckt Ganzes), 1 aus einer anderen
   Interessenswelt des eigenen Lebens (Biografie), 1 reiner Zufall.
4. Ein Paar auswählen (gewichteter Zufall) und Claude frei vergleichen lassen: Gibt es eine echte Verbindung,
   was entspricht sich, was folgt daraus für die andere Welt, was spricht dagegen? Keine festen Steckbriefe.
5. Ergebnis: Treffer → weiter zum Gegenprüfen; Ahnung → Abstellgleis; nichts → vergessen.
   Treffer und Ahnungen werden selbst wieder Stücke im Gedächtnis (Weg „gedanke“).
Claude wird nur einmal je Takt gefragt, höchstens `claude_pro_tag` Mal am Tag, gleichmäßig über den Tag verteilt.
Meldet Claude Code ein Abo-Limit, pausiert der Arbeitsraum eine Stunde.

Welten nach Inhalt (v2): Zwei Stücke gelten als dieselbe Welt, wenn sie dasselbe Welt-Etikett tragen, einander
verlinken, viele gemeinsame Links haben (Jaccard ≥ 0,1), mindestens zwei seltene Links teilen (z. B. dieselben
kleinen Orte) oder eine Wikipedia-Kategorie teilen. Nur Paare, die
nach all dem fremd sind, kommen in den Vergleich.
"""
from __future__ import annotations

import json
import math
import random
import re
import time

from .. import llm
from ..events import EventLog
from ..store import Store
from .gedaechtnis import Gedaechtnis
from .ueberraschung_text import begriffe

NAME = "arbeitsraum"
STANDARD = {"takte_pro_lauf": 2, "claude_pro_tag": 200, "modell": "haiku", "temperatur": 0.5}

SYSTEM = """Du bist der Arbeitsraum eines künstlichen Gehirns. Du bekommst zwei Absätze aus völlig verschiedenen
Wissensgebieten. Prüfe ehrlich, ob es zwischen ihnen eine echte, nicht offensichtliche Verbindung gibt, die man
nutzen könnte, um in einem der Gebiete etwas früher oder besser zu wissen als andere (ein Informationsvorsprung).
Vergleiche frei, ohne vorgegebenes Raster. Erzwinge nichts: „nichts“ ist die häufigste richtige Antwort.
Antworte nur mit JSON:
{"urteil": "treffer" | "ahnung" | "nichts",
 "verbindung": "<ein Satz: was die beiden verbindet, oder warum nicht>",
 "entsprechungen": ["<was in A entspricht was in B>", "..."],
 "uebertragung": "<was folgt daraus für das andere Gebiet, konkret>",
 "dagegen": "<stärkster Einwand>",
 "pruefbar": "<mit welchen Daten man es prüfen könnte, oder leer>"}"""


def absaetze(text: str, min_len: int = 160) -> list[str]:
    teile = [t.strip() for t in re.split(r"\n+", text) if t.strip() and not t.strip().startswith("==")]
    gross = [t for t in teile if len(t) >= min_len]
    return gross or ([text.strip()[:1500]] if text.strip() else [])


class Arbeitsraum:
    def __init__(self, store: Store, log: EventLog | None, charakter: dict, rnd: random.Random | None = None,
                 gedaechtnis: Gedaechtnis | None = None):
        self.store, self.log = store, log
        self.cfg = {**STANDARD, **(charakter.get("arbeitsraum") or {})}
        self.c = charakter
        self.rnd = rnd or random.Random()
        self.g = gedaechtnis or Gedaechtnis(store, rnd=self.rnd)
        store.db.executescript("""
        CREATE TABLE IF NOT EXISTS gedanken (
          nr INTEGER PRIMARY KEY AUTOINCREMENT, ts INTEGER NOT NULL, alter_j REAL NOT NULL,
          anker TEXT NOT NULL, partner TEXT NOT NULL, welt_a TEXT NOT NULL, welt_b TEXT NOT NULL, wie TEXT NOT NULL,
          absatz_a TEXT NOT NULL, absatz_b TEXT NOT NULL, urteil TEXT NOT NULL, antwort TEXT NOT NULL, modell TEXT);""")
        self.texte, self.links, self.kat = {}, {}, {}
        for titel, text, links, kat in store.db.execute("SELECT titel, text, links, kategorien FROM erlebnisse ORDER BY nr"):
            self.texte[titel] = text  # neuester Text je Titel
            try:
                self.links.setdefault(titel, set()).update(json.loads(links or "[]"))
                self.kat.setdefault(titel, set()).update(json.loads(kat or "[]"))
            except json.JSONDecodeError:
                pass
        from collections import Counter
        self.link_df = Counter(l for ls in self.links.values() for l in ls)
        self.selten = max(3, int(0.002 * len(self.links)))

    # 1. Anker
    def anker(self) -> str | None:
        benutzt = self.store.recall(NAME, "benutzt", {})
        kand = list(self.g.stuecke.items())
        if not kand:
            return None
        T = self.cfg["temperatur"]
        w = []
        for t, st in kand:
            B = self.g._B(st["spuren"])
            if st["markiert"]:
                B += math.log(2)
            B -= 0.5 * benutzt.get(t, 0)
            w.append(B / T)
        m = max(w)
        p = [math.exp(x - m) for x in w]
        r = self.rnd.random() * sum(p)
        for (t, _), x in zip(kand, p):
            r -= x
            if r <= 0:
                return t
        return kand[-1][0]

    def _absatz(self, titel: str, hinweise: set[str] | None = None) -> tuple[str, set[str]]:
        best, bset, bscore = "", set(), -1.0
        for a in absaetze(self.texte.get(titel, "")):
            B = begriffe(a) & set(self.g.begriffe)
            if hinweise:
                s = len(B & hinweise) + self.rnd.random() * 0.1
            else:
                s = sum(1.0 / len(self.g.begriffe[b]["stuecke"]) for b in B) + self.rnd.random() * 0.1
            if s > bscore:
                best, bset, bscore = a, B, s
        return best[:1500], bset

    def nah(self, a: str, b: str) -> bool:
        """Gleiche Welt nach Inhalt: verlinken sich, teilen viele Links oder eine Kategorie."""
        la, lb = self.links.get(a, set()), self.links.get(b, set())
        if b in la or a in lb:
            return True
        gemeinsam = la & lb
        if la and lb and len(gemeinsam) / len(la | lb) >= 0.1:
            return True
        if sum(1 for l in gemeinsam if self.link_df[l] <= self.selten) >= 2:  # teilen seltene, spezielle Links
            return True
        return bool(self.kat.get(a, set()) & self.kat.get(b, set()))

    def _anders(self, titel: str, welten: set[str], anker: str | None = None) -> bool:
        if titel not in self.g.stuecke or (self.g.stuecke[titel]["welten"] & welten):
            return False
        return not (anker and self.nah(anker, titel))

    # 3. Partner
    def partner(self, anker: str, B: set[str]) -> list[dict]:
        welten = self.g.stuecke[anker]["welten"]
        selten = sorted(B, key=lambda b: len(self.g.begriffe[b]["stuecke"]))
        hinweise = [b for b in selten if len(self.g.begriffe[b]["stuecke"]) > 1][:8]
        out = []
        for r in self.g.abruf(hinweise, k=15, ausser={anker}):
            if self._anders(r["titel"], welten, anker) and len(out) < 2:
                out.append({"titel": r["titel"], "wie": "begriff", "ueber": r["ueber"], "score": max(0.1, r["score"] + 5)})
        fremde = [t for t in self.g.stuecke if self._anders(t, welten, anker)]
        if fremde:
            # Biografie: eine andere Welt des eigenen Lebens, darin das hellste Stück
            alle_welten = sorted({w for st in self.g.stuecke.values() for w in st["welten"]} - welten)
            if alle_welten:
                bw = self.rnd.choice(alle_welten)
                in_w = [t for t in fremde if bw in self.g.stuecke[t]["welten"]]
                if in_w:
                    t = max(in_w, key=lambda x: self.g._B(self.g.stuecke[x]["spuren"]) + self.g.rauschen())
                    out.append({"titel": t, "wie": "biografie", "ueber": [bw], "score": 1.0})
            out.append({"titel": self.rnd.choice(fremde), "wie": "zufall", "ueber": [], "score": 1.0})
        return out

    def _budget_ok(self) -> bool:
        """Tagesbudget gleichmäßig verteilt: bis jetzt erlaubt ist der Anteil des Tages, der schon vorbei ist."""
        if time.time() < self.store.recall(NAME, "pause_bis", 0):
            return False
        heute = time.strftime("%Y-%m-%d")
        b = self.store.recall(NAME, "claude_heute", {"tag": heute, "n": 0})
        n = b["n"] if b["tag"] == heute else 0
        lt = time.localtime()
        anteil = (lt.tm_hour * 3600 + lt.tm_min * 60 + lt.tm_sec) / 86400
        return n < min(self.cfg["claude_pro_tag"], self.cfg["claude_pro_tag"] * anteil + self.cfg["takte_pro_lauf"])

    def _budget_zaehlen(self) -> None:
        heute = time.strftime("%Y-%m-%d")
        b = self.store.recall(NAME, "claude_heute", {"tag": heute, "n": 0})
        b = {"tag": heute, "n": (b["n"] if b["tag"] == heute else 0) + 1}
        self.store.remember(NAME, "claude_heute", b)

    def takt(self) -> dict:
        a = self.anker()
        if not a:
            return {"status": "leer"}
        ben = self.store.recall(NAME, "benutzt", {})
        ben[a] = ben.get(a, 0) + 1
        self.store.remember(NAME, "benutzt", ben)
        abs_a, B = self._absatz(a)
        plaetze = self.partner(a, B)
        if not plaetze:
            return {"status": "keine Partner", "anker": a}
        r = self.rnd.random() * sum(p["score"] for p in plaetze)
        wahl = plaetze[-1]
        for p in plaetze:
            r -= p["score"]
            if r <= 0:
                wahl = p
                break
        abs_b, _ = self._absatz(wahl["titel"], B)
        welt_a = sorted(self.g.stuecke[a]["welten"])[0]
        welt_b = sorted(self.g.stuecke[wahl["titel"]]["welten"])[0]
        erg = {"anker": a, "partner": wahl["titel"], "wie": wahl["wie"], "ueber": wahl["ueber"],
               "welt_a": welt_a, "welt_b": welt_b, "plaetze": [p["titel"] for p in plaetze]}
        if self.log:
            self.log.emit(NAME, NAME, "takt", f"Anker „{a}“ ({welt_a}) trifft „{wahl['titel']}“ ({welt_b}) über {wahl['wie']}",
                          daten=erg)
        if not self._budget_ok():
            return {**erg, "status": "Tagesbudget für Claude verbraucht"}
        try:
            txt = llm.frage(SYSTEM, f"Absatz A (Gebiet: {welt_a}, Thema: {a}):\n{abs_a}\n\n"
                                    f"Absatz B (Gebiet: {welt_b}, Thema: {wahl['titel']}):\n{abs_b}",
                            self.cfg["modell"], timeout=120, versuche=1)
            self._budget_zaehlen()
            ant = llm.json_aus(txt)
        except (llm.LLMError, json.JSONDecodeError, ValueError) as ex:
            if "Abo-Limit" in str(ex):
                self.store.remember(NAME, "pause_bis", time.time() + 3600)
            return {**erg, "status": f"Claude nicht erreichbar: {str(ex)[:120]}"}
        urteil = str(ant.get("urteil", "nichts")).lower()
        if urteil not in ("treffer", "ahnung", "nichts"):
            urteil = "nichts"
        db = self.store.db
        db.execute("INSERT INTO gedanken(ts, alter_j, anker, partner, welt_a, welt_b, wie, absatz_a, absatz_b, urteil, antwort, modell) "
                   "VALUES(?,?,?,?,?,?,?,?,?,?,?,?)",
                   (int(time.time()), self.g.jetzt, a, wahl["titel"], welt_a, welt_b, wahl["wie"], abs_a, abs_b, urteil,
                    json.dumps(ant, ensure_ascii=False), self.cfg["modell"]))
        db.commit()
        if urteil in ("treffer", "ahnung"):
            text = f"{ant.get('verbindung', '')}\n{ant.get('uebertragung', '')}\nDagegen: {ant.get('dagegen', '')}"
            self.store.add_erlebnis({"ts": int(time.time()), "alter": self.g.jetzt, "phase": "Gedanke", "stufe": "gedanke",
                                     "quelle": "arbeitsraum", "welt": "Gedanke", "titel": f"Gedanke: {a} × {wahl['titel']}",
                                     "text": text, "weg": "gedanke", "von": a, "links": []})
            if self.log:
                nach = "gegenpruefen" if urteil == "treffer" else "abstellgleis"
                self.log.emit(NAME, nach, urteil, f"{welt_a} × {welt_b}: {ant.get('verbindung', '')}",
                              daten={**erg, "antwort": ant})
        return {**erg, "status": "ok", "urteil": urteil, "verbindung": ant.get("verbindung", "")}

    def run(self, takte: int | None = None) -> list[dict]:
        return [self.takt() for _ in range(takte or self.cfg["takte_pro_lauf"])]
