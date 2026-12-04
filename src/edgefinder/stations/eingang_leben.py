"""Station Eingang für Gehirne mit Lebenslauf (ab Test 1 · Runde 1).

Das Gehirn startet leer und „wächst auf“: In jeder Lebensphase liest es Lexikonartikel auf
seiner Stufe (Kinderlexikon → Wikipedia). Interessen sind nur Startpunkte. Von dort streift
der Streuner über zufällige Links weiter, ab und zu springt er auf einen ganz zufälligen
Artikel. So kommt breites, unsortiertes Wissen herein, nicht gezielt eine Branche.

Jeder gelesene Artikel wird ein Erlebnis (Rohfund: Quelle, Welt, Zeit, Inhalt) und geht
über das Ereignis-Log weiter ans Gedächtnis.
"""
from __future__ import annotations

import random
import time

from ..events import EventLog
from ..net import FetchError
from ..sources import lexikon
from ..store import Store

NAME = "eingang"


class EingangLeben:
    def __init__(self, store: Store, log: EventLog, charakter: dict, rnd: random.Random | None = None):
        self.store, self.log, self.c = store, log, charakter
        self.rnd = rnd or random.Random()
        self.pause = charakter.get("pause_s", 0.5)

    # Zustand liegt im Stationsgedächtnis, damit jeder Lauf dort weitermacht
    def _zustand(self) -> dict:
        return self.store.recall(NAME, "leben", {"phase": 0, "gelesen": 0, "aktuell": None, "welt": None, "quelle": None})

    def _phase(self, z: dict) -> dict:
        ph = self.c["phasen"]
        return ph[min(z["phase"], len(ph) - 1)]

    def _alter(self, z: dict) -> float:
        p = self._phase(z)
        a, b = p["alter"]
        if z["phase"] >= len(self.c["phasen"]):
            return float(b)
        return round(a + (b - a) * min(1.0, z["gelesen"] / p["artikel"]), 2)

    def _interesse(self, p: dict) -> str:
        items = list(p["interessen"].items())
        r = self.rnd.random() * sum(w for _, w in items)
        for k, w in items:
            r -= w
            if r <= 0:
                return k
        return items[-1][0]

    def _seed(self, quelle: str, begriff: str) -> str | None:
        key = f"seed:{quelle}:{begriff}"
        t = self.store.recall(NAME, key)
        if t is None:
            t = lexikon.suche(quelle, begriff) or ""
            self.store.remember(NAME, key, t)
        return t or None

    def schritt(self, z: dict) -> dict | None:
        p = self._phase(z)
        stufe = p["stufe"]
        quelle = lexikon.STUFEN[stufe]["quelle"]
        if z.get("quelle") != quelle:  # neues Lexikon: der alte Faden reißt ab
            z["aktuell"], z["welt"] = None, None
        r = self.rnd.random()
        von = z.get("aktuell")
        if r < self.c["zufall"]:
            titel, welt, weg = lexikon.zufall(quelle), "zufall", "zufall"
        elif not von or r < self.c["zufall"] + self.c["neustart"] or not z.get("links"):
            welt = self._interesse(p)
            titel, weg = self._seed(quelle, welt), "interesse"
        else:
            titel, welt, weg = self.rnd.choice(z["links"]), z["welt"], "link"
        if not titel:
            return None
        art = lexikon.lesen(stufe, titel)
        if not art:
            z["aktuell"], z["links"] = None, []
            return None
        e = {"ts": int(time.time()), "alter": self._alter(z), "phase": p["name"], "stufe": stufe,
             "quelle": art["quelle"], "welt": welt, "titel": art["titel"], "text": art["text"],
             "weg": weg, "von": von if weg == "link" else None, "links": art["links"]}
        e["nr"] = self.store.add_erlebnis(e)
        z.update({"aktuell": art["titel"], "links": art["links"][:300], "welt": welt, "quelle": quelle})
        z["gelesen"] += 1
        if z["gelesen"] >= p["artikel"] and z["phase"] < len(self.c["phasen"]) - 1:
            z["phase"] += 1
            z["gelesen"] = 0
            self.log.emit(NAME, "gedaechtnis", "lebensphase", f"Neue Lebensphase: {self._phase(z)['name']}",
                          daten={"phase": self._phase(z)["name"], "alter": self._phase(z)["alter"][0]})
        wie = {"interesse": f"aus Interesse an {welt}", "link": f"über einen Link aus „{von}“", "zufall": "zufällig"}[weg]
        self.log.emit(NAME, "gedaechtnis", "erlebnis", f"Alter {e['alter']:.1f}: liest „{art['titel']}“ ({wie})",
                      daten={"nr": e["nr"], "titel": art["titel"], "welt": welt, "weg": weg, "von": e["von"],
                             "alter": e["alter"], "phase": p["name"], "quelle": art["quelle"], "zeichen": len(art["text"])})
        return e

    def run(self, n: int | None = None) -> dict:
        z = self._zustand()
        letzte = len(self.c["phasen"]) - 1
        erwachsen = z["phase"] >= letzte and z["gelesen"] >= self.c["phasen"][letzte]["artikel"]
        n = n or (self.c.get("lesen_pro_lauf", 6) if erwachsen else self.c.get("lesen_pro_lauf_aufwachsen", self.c.get("lesen_pro_lauf", 6)))
        stats = {"gelesen": [], "fehler": []}
        reihe = 0  # Fehler hintereinander
        for _ in range(n):
            try:
                e = self.schritt(z)
                reihe = 0
                if e:
                    stats["gelesen"].append(e)
                if self.pause:
                    time.sleep(self.pause)  # höflich zum Lexikon
            except FetchError as ex:
                stats["fehler"].append(str(ex)[:200])
                self.log.emit(NAME, NAME, "fehler", "Lexikon nicht erreichbar", daten={"fehler": str(ex)[-200:]})
                z["aktuell"], z["links"] = None, []  # Faden neu anfangen
                reihe += 1
                if reihe >= 3:
                    break
            finally:
                self.store.remember(NAME, "leben", z)
        stats["zustand"] = {"phase": self._phase(z)["name"], "alter": self._alter(z), "gelesen_in_phase": z["gelesen"]}
        return stats
