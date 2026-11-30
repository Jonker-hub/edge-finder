"""Station Überraschung (Salienz-Analog): Detektoren + Überraschungs-Priorisierer (research M7).

Liest neue Rohdaten, prüft auf Bruch, Entkopplung, neuen Vorlauf und gibt gemeldete
Anomalien mit Priorität an die Station Erinnerung weiter (die ab v0.9 existiert).
Ihr Gedächtnis: die Tabelle `anomalies` (was schon gemeldet wurde).
"""
from __future__ import annotations

import hashlib
import json
import time

from .. import config as C
from ..detectors import SCALE, detect_break, detect_decoupling, detect_new_lead, priority
from ..events import EventLog
from ..store import Store

NAME = "ueberraschung"
LOOKBACK = 90 * 24 * 3600


class Ueberraschung:
    def __init__(self, store: Store, log: EventLog):
        self.store, self.log = store, log

    def _seasonal(self, sid: str) -> str:
        r = self.store.db.execute("SELECT meta FROM series WHERE id=?", (sid,)).fetchone()
        return json.loads(r[0]).get("seasonal", "none") if r else "none"

    def _report(self, detector: str, series: str, score: float, details: dict, text: str) -> dict | None:
        now = int(time.time())
        recent = self.store.recent_anomalies(series, detector, now - 14 * 24 * 3600)
        last_ts, last_score = (recent[-1] if recent else (0, 0.0))
        # Abklingzeit: gleiche Meldung nicht wiederholen, außer sie wird deutlich stärker
        if now - last_ts < C.COOLDOWN_H * 3600 and abs(score) < 1.5 * abs(last_score):
            return None
        prio = priority(score, len(recent), SCALE.get(detector, 10.0))
        aid = hashlib.sha1(f"{detector}|{series}|{details.get('ts')}".encode()).hexdigest()[:12]
        self.store.add_anomaly(aid, now, detector, series, float(score), prio, details)
        return self.log.emit(NAME, "erinnerung", "anomalie", text,
                             daten={"anomalie": aid, "detektor": detector, "reihe": series,
                                    "wert": score, "prioritaet": prio, **details})

    def run(self, changed: list[str] | None = None) -> dict:
        now = int(time.time())
        ids = changed if changed is not None else self.store.series_ids()
        found, checked = [], 0

        for sid in ids:
            pts = self.store.points(sid, since=now - LOOKBACK)
            res = detect_break(pts, seasonal=self._seasonal(sid))
            checked += 1
            if res and abs(res["z"]) >= C.BREAK_Z:
                name = self.store.series_name(sid)
                richtung = "hoch" if res["z"] > 0 else "tief"
                ev = self._report("bruch", sid, res["z"], res,
                                  f"Bruch: {name} ungewöhnlich {richtung} ({res['art']}, z = {res['z']})")
                if ev:
                    found.append(ev)

        for a, b in C.PAIRS:
            if changed is not None and a not in changed and b not in changed:
                continue
            pa, pb = self.store.points(a, now - LOOKBACK), self.store.points(b, now - LOOKBACK)
            if not pa or not pb:
                continue
            na, nb = self.store.series_name(a), self.store.series_name(b)
            pair = f"{a} | {b}"
            d = detect_decoupling(pa, pb, min_long=C.DECOUPLE_MIN_LONG, drop=C.DECOUPLE_DROP)
            checked += 1
            if d and d["treffer"]:
                ev = self._report("entkopplung", pair, d["abstand"], {**d, "a": a, "b": b},
                                  f"Entkopplung: {na} und {nb} laufen auseinander (r {d['r_lang']} → {d['r_kurz']})")
                if ev:
                    found.append(ev)
            for x, y, nx, ny in ((pa, pb, na, nb), (pb, pa, nb, na)):
                lead = detect_new_lead(x, y, max_lag_h=C.LEAD_MAX_LAG_H,
                                       min_recent=C.LEAD_MIN_RECENT, max_long=C.LEAD_MAX_LONG)
                checked += 1
                if lead and lead["treffer"]:
                    ev = self._report("vorlauf", f"{nx} → {ny}", lead["r_kurz"] * 10, lead,
                                      f"Neuer Vorlauf: {nx} läuft {ny} um {lead['vorlauf_h']} h voraus "
                                      f"(r {lead['r_lang']} → {lead['r_kurz']})")
                    if ev:
                        found.append(ev)

        self.log.emit(NAME, NAME, "pruefung", f"{checked} Prüfungen, {len(found)} Meldungen",
                      daten={"pruefungen": checked, "meldungen": len(found)})
        return {"pruefungen": checked, "meldungen": found}
