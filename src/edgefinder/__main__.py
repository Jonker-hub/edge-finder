"""Aufruf: python3 -m edgefinder <befehl>

  run        Eingang holt neue Daten, Überraschung prüft (für launchd alle 15 Minuten)
  backfill   einmalig Geschichte laden (Pegel 30 Tage, SMARD 12 Wochen)
  status     Datenbestand und letzte Meldungen
  events     letzte Ereignisse aus dem Log
"""
from __future__ import annotations

import argparse
import json
import sys
import time
from datetime import datetime

from . import __version__
from .config import DB_PATH, EVENT_DIR
from .events import EventLog
from .stations.eingang import Eingang
from .stations.ueberraschung import Ueberraschung
from .store import Store


def _open():
    return Store(DB_PATH), EventLog(EVENT_DIR)


def cmd_run(backfill: bool, sources: list[str]) -> int:
    store, log = _open()
    t0 = time.time()
    try:
        s = Eingang(store, log).run(backfill=backfill, sources=tuple(sources))
        changed = [k for k, v in s["neu"].items() if v]
        u = Ueberraschung(store, log).run(changed=None if backfill else changed)
        print(f"Eingang: {sum(s['neu'].values())} neue Werte in {len(changed)} Reihen, {len(s['fehler'])} Fehler")
        for k, e in s["fehler"].items():
            print(f"  Fehler {k}: {e}")
        print(f"Überraschung: {u['pruefungen']} Prüfungen, {len(u['meldungen'])} Meldungen ({time.time() - t0:.0f} s)")
        for ev in u["meldungen"]:
            print(f"  [{ev['daten']['prioritaet']:.2f}] {ev['inhalt']}")
        return 0
    finally:
        store.close()


def cmd_status() -> int:
    store, _ = _open()
    try:
        counts = store.count_points()
        print(f"Edge-Finder {__version__} · Datenbank {DB_PATH}")
        for sid in store.series_ids():
            pts = store.points(sid)
            last = datetime.fromtimestamp(pts[-1][0]).strftime("%d.%m. %H:%M") if pts else "-"
            print(f"  {counts.get(sid, 0):6d} Werte · zuletzt {last} · {store.series_name(sid)}")
        print("Letzte Meldungen:")
        for ts, det, ser, score, prio, _d in store.last_anomalies(15):
            print(f"  {datetime.fromtimestamp(ts):%d.%m. %H:%M} [{prio:.2f}] {det}: {ser} ({score:+.2f})")
        return 0
    finally:
        store.close()


def cmd_events(n: int) -> int:
    for ev in EventLog(EVENT_DIR).read()[-n:]:
        print(json.dumps(ev, ensure_ascii=False))
    return 0


def main(argv=None) -> int:
    p = argparse.ArgumentParser(prog="edgefinder", description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = p.add_subparsers(dest="cmd", required=True)
    r = sub.add_parser("run")
    r.add_argument("--quellen", nargs="+", default=["pegelonline", "smard", "steam"])
    b = sub.add_parser("backfill")
    b.add_argument("--quellen", nargs="+", default=["pegelonline", "smard"])
    sub.add_parser("status")
    e = sub.add_parser("events")
    e.add_argument("-n", type=int, default=30)
    a = p.parse_args(argv)
    if a.cmd == "run":
        return cmd_run(False, a.quellen)
    if a.cmd == "backfill":
        return cmd_run(True, a.quellen)
    if a.cmd == "status":
        return cmd_status()
    return cmd_events(a.n)


if __name__ == "__main__":
    sys.exit(main())
