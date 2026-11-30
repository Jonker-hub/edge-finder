"""Station Eingang (Thalamus-Analog): holt Rohdaten, normalisiert, speichert, meldet weiter."""
from __future__ import annotations

import time

from ..events import EventLog
from ..net import FetchError
from ..sources import pegelonline, smard, steam
from ..store import Store

NAME = "eingang"


class Eingang:
    def __init__(self, store: Store, log: EventLog):
        self.store, self.log = store, log

    def _save(self, sd, pts) -> int:
        self.store.upsert_series(sd.id, sd.source, sd.name, sd.unit, {**sd.meta, "seasonal": sd.seasonal})
        return self.store.add_points(sd.id, pts)

    def run(self, backfill: bool = False, sources: tuple[str, ...] = ("pegelonline", "smard", "steam")) -> dict:
        stats = {"neu": {}, "fehler": {}}
        jobs = []
        if "pegelonline" in sources:
            jobs += [((sd,), load) for sd, _u, load in pegelonline.fetch(days=30 if backfill else 2)]
        if "smard" in sources:
            jobs += [((sd,), load) for sd, _u, load in smard.fetch(weeks=12 if backfill else 1)]
        if "steam" in sources:
            jobs += [(sds, load) for sds, _u, load in steam.fetch()]

        for sds, load in jobs:
            key = sds[0].id
            try:
                res = load()
            except FetchError as e:
                stats["fehler"][key] = str(e)[:200]
                errs = self.store.recall(NAME, f"fehler:{key}", 0) + 1
                self.store.remember(NAME, f"fehler:{key}", errs)
                self.log.emit(NAME, NAME, "fehler", f"Abruf fehlgeschlagen: {key}", daten={"fehler": str(e)[:200], "anzahl": errs})
                continue
            if isinstance(res, dict) and res.get("leer"):
                stats["fehler"][key] = "Antwort ohne Daten (success=false)"
                self.log.emit(NAME, NAME, "fehler", f"Keine Daten: {key}", daten={"grund": "success=false"})
                continue
            if isinstance(res, dict):  # Steam: Preis und Volumen
                parts = [(sds[0], res.get("price", [])), (sds[1], res.get("vol", []))]
            else:
                parts = [(sds[0], res)]
            for sd, pts in parts:
                n = self._save(sd, pts)
                stats["neu"][sd.id] = n
                self.store.remember(NAME, f"zuletzt:{sd.id}", int(time.time()))
                self.store.remember(NAME, f"fehler:{sd.id}", 0)
                if n:
                    last = pts[-1] if pts else None
                    self.log.emit(NAME, "ueberraschung", "rohdaten", f"{sd.name}: {n} neue Werte",
                                  daten={"reihe": sd.id, "neu": n, "letzter": last, "einheit": sd.unit})
        return stats
