"""Station Eingang für Gehirne mit Lebenslauf (ab Test 1 · Runde 1).

Das Gehirn startet leer und „wächst auf“: In jeder Lebensphase liest es Lexikonartikel auf
seiner Stufe (Kinderlexikon → Wikipedia). Interessen sind nur Startpunkte. Von dort streift
der Streuner über zufällige Links weiter, ab und zu springt er auf einen ganz zufälligen
Artikel. So kommt breites, unsortiertes Wissen herein, nicht gezielt eine Branche.

Vertiefung (Spezialinteressen): Manchmal bleibt das Gehirn an einem Thema hängen und gräbt sich
10–40 Artikel tief hinein (Tunnel): kein Neustart, kein Zufall, es folgt Links, die zum bisher im Tunnel
Gelesenen passen, und liest ausführlicher. Nach einem Tunnel bleibt das Thema als Spezialinteresse und
kommt in allen späteren Lebensphasen wieder. Themen, die zum zweiten Mal auftauchen, ziehen eher in einen Tunnel.

Jeder gelesene Artikel wird ein Erlebnis (Rohfund: Quelle, Welt, Zeit, Inhalt) und geht
über das Ereignis-Log weiter ans Gedächtnis.
"""
from __future__ import annotations

import random
import time

from ..events import EventLog
from ..net import FetchError
from ..sources import lexikon, vielfalt
from ..store import Store
from .ueberraschung_text import begriffe

TIEFER = {"kind": "schueler", "schueler": "schueler", "jugend": "student", "student": "erwachsen", "erwachsen": "erwachsen"}
VERTIEFUNG = {"chance": 0.04, "chance_wiederkehr": 0.15, "laenge": [10, 40]}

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

    def _interesse(self, p: dict, z: dict | None = None) -> str:
        items = list(p["interessen"].items()) + [(k, 1 + v) for k, v in ((z or {}).get("spezial") or {}).items()]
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
            z["aktuell"], z["welt"], z["tunnel"] = None, None, None
        r = self.rnd.random()
        von = z.get("aktuell")
        tun = z.get("tunnel")
        if tun:
            stufe = TIEFER[stufe]
            if not von or not z.get("links"):
                titel, welt, weg = tun["thema"], tun["thema"], "vertiefung"
            else:
                wort = set(tun["begriffe"])
                passend = [l for l in z["links"] if l in wort or any(x in wort for x in l.split())]
                titel, welt, weg = self.rnd.choice(passend or z["links"]), tun["thema"], "vertiefung"
        elif r < self.c["zufall"]:
            titel, welt, weg = lexikon.zufall(quelle), "zufall", "zufall"
        elif not von or r < self.c["zufall"] + self.c["neustart"] or not z.get("links"):
            welt = self._interesse(p, z)
            titel, weg = self._seed(quelle, welt), "interesse"
        else:
            titel, welt, weg = self.rnd.choice(z["links"]), z["welt"], "link"
        if not titel:
            return None
        art = self._andere_quelle(stufe, titel)
        if not art:
            art = lexikon.lesen(stufe, titel)
        if not art:  # Begriff aus einer anderen Quelle: im Lexikon suchen
            t2 = lexikon.suche(quelle, titel)
            art = lexikon.lesen(stufe, t2) if t2 else None
        if not art:
            z["aktuell"], z["links"] = None, []
            return None
        e = {"ts": int(time.time()), "alter": self._alter(z), "phase": p["name"], "stufe": stufe,
             "quelle": art["quelle"], "welt": welt, "titel": art["titel"], "text": art["text"],
             "weg": weg, "von": von if weg in ("link", "vertiefung") else None,
             "links": art.get("alle_links") or art["links"], "kategorien": art.get("kategorien", [])}
        schon = self.store.db.execute("SELECT COUNT(*) FROM erlebnisse WHERE titel = ?", (art["titel"],)).fetchone()[0]
        e["nr"] = self.store.add_erlebnis(e)
        z.update({"aktuell": art["titel"], "links": art["links"][:300], "welt": welt, "quelle": quelle})
        z["gelesen"] += 1
        self._vertiefung(z, art, e, schon)
        if z["gelesen"] >= p["artikel"] and z["phase"] < len(self.c["phasen"]) - 1:
            z["phase"] += 1
            z["gelesen"] = 0
            self.log.emit(NAME, "gedaechtnis", "lebensphase", f"Neue Lebensphase: {self._phase(z)['name']}",
                          daten={"phase": self._phase(z)["name"], "alter": self._phase(z)["alter"][0]})
        wie = {"interesse": f"aus Interesse an {welt}", "link": f"über einen Link aus „{von}“", "zufall": "zufällig",
               "vertiefung": f"vertieft {welt}"}[weg]
        self.log.emit(NAME, "gedaechtnis", "erlebnis", f"Alter {e['alter']:.1f}: liest „{art['titel']}“ ({wie})",
                      daten={"nr": e["nr"], "titel": art["titel"], "welt": welt, "weg": weg, "von": e["von"],
                             "alter": e["alter"], "phase": p["name"], "quelle": art["quelle"], "zeichen": len(art["text"])})
        return e

    def _andere_quelle(self, stufe: str, begriff: str) -> dict | None:
        """Manchmal statt Lexikon: Lehrbuch, Forschung, Fachforum, Meinungen (Mix je Lesestufe)."""
        fq = vielfalt.waehle(stufe, self.rnd, self.c.get("quellenmix"))
        if not fq:
            return None
        st = self.store.recall(NAME, "quellen", {})
        q = st.setdefault(fq, {"ok": 0, "leer": 0, "fehler": 0})
        try:
            art = vielfalt.QUELLEN[fq](begriff, self.rnd)
            q["ok" if art else "leer"] += 1
        except Exception as ex:  # eine Quelle darf das Lesen nie aufhalten
            q["fehler"] += 1
            q["zuletzt"] = f"{type(ex).__name__}: {str(ex)[-160:]}"
            art = None
        self.store.remember(NAME, "quellen", st)
        return art

    def _vertiefung(self, z: dict, art: dict, e: dict, schon: int) -> None:
        v = {**VERTIEFUNG, **self.c.get("vertiefung", {})}
        tun = z.get("tunnel")
        if tun:
            tun["rest"] -= 1
            tun["begriffe"] = sorted(set(tun["begriffe"]) | begriffe(art["text"]))[:400]
            if tun["rest"] <= 0:
                sp = z.setdefault("spezial", {})
                sp[tun["thema"]] = sp.get(tun["thema"], 0) + 1
                self.log.emit(NAME, "gedaechtnis", "vertiefung_ende", f"Spezialinteresse bleibt: {tun['thema']}",
                              daten={"thema": tun["thema"], "artikel": tun["laenge"], "alter": e["alter"]})
                z["tunnel"] = None
            return
        chance = v["chance"] + (v["chance_wiederkehr"] if schon else 0)
        if self.rnd.random() < chance:
            n = self.rnd.randint(*v["laenge"])
            z["tunnel"] = {"thema": art["titel"], "rest": n, "laenge": n, "begriffe": sorted(begriffe(art["text"]))[:400]}
            self.log.emit(NAME, "gedaechtnis", "vertiefung_start",
                          f"Alter {e['alter']:.1f}: bleibt an „{art['titel']}“ hängen und gräbt sich {n} Artikel tief hinein",
                          daten={"thema": art["titel"], "laenge": n, "wiederkehr": bool(schon)})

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
