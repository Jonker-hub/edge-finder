"""Aufruf: python3 -m edgefinder <befehl>

  run        Gehirn 0: Eingang + Überraschung; Gehirne mit Lebenslauf: ein Stück Leben (launchd, alle 15 Min.)
  leben      nur ein Stück Leben für ein Gehirn (--gehirn test-1-runde-1, -n Artikel)
  gehirne    Stand aller Gehirne
  messbuch   Vergleich der Gehirne/Gehirntypen (Takte, Treffer, Gegenprüfen, Datentest)
  backfill   einmalig Geschichte laden (Pegel 30 Tage, SMARD 12 Wochen)
  status     Datenbestand und letzte Meldungen
  events     letzte Ereignisse aus dem Log
"""
from __future__ import annotations

import argparse
import json
import sys
import time
from pathlib import Path
from datetime import datetime

from . import __version__
from .config import DB_PATH, EVENT_DIR
from .events import EventLog
from .stations.eingang import Eingang
from .stations.ueberraschung import Ueberraschung
from .stations.eingang_leben import EingangLeben
from .stations.ueberraschung_text import UeberraschungText
from .stations.gedaechtnis import Gedaechtnis
from .stations.arbeitsraum import Arbeitsraum
from .stations.gegenpruefen import Gegenpruefen
from .stations.datentest import Datentest
from . import gehirne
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
    finally:
        store.close()
    if not backfill:
        # Jedes Gehirn mit Lebenslauf liest in einem eigenen Prozess, alle gleichzeitig
        import subprocess
        procs = [(g, subprocess.Popen([sys.executable, "-m", "edgefinder", "leben", "--gehirn", g.id],
                                             cwd=str(Path(__file__).resolve().parents[1])))
                 for g in gehirne.alle() if g.charakter]
        for g, p in procs:
            if p.wait() != 0:
                print(f"{g.name}: Prozess endete mit Code {p.returncode}")
        try:  # erst nach den Gehirnen, damit ein hängendes Claude Code nichts aufhält
            from . import llm
            st = llm.status_pruefen()
            if st:
                print(f"Sprachmodell: {st}")
        except Exception as ex:
            print(f"Sprachmodell-Prüfung: {type(ex).__name__}: {ex}")
        try:
            from . import messbuch
            messbuch.alle()
        except Exception as ex:
            print(f"Messbuch: {type(ex).__name__}: {ex}")
    return 0


def cmd_leben(gid: str, n: int | None) -> int:
    import fcntl
    g = gehirne.hole(gid)
    g.db.parent.mkdir(parents=True, exist_ok=True)
    lock = open(g.db.parent / "leben.lock", "w")
    try:
        fcntl.flock(lock, fcntl.LOCK_EX | fcntl.LOCK_NB)
    except BlockingIOError:
        print(f"{g.name}: liest gerade schon (anderer Lauf), übersprungen")
        return 0
    if gehirne.anlegen(g):
        print(f"{g.name}: neu angelegt als Kopie von {g.charakter['start_von']}")
    store, log = Store(g.db), EventLog(g.events)
    try:
        s = EingangLeben(store, log, g.charakter).run(n)
        z = s["zustand"]
        print(f"{g.name}: {len(s['gelesen'])} Artikel gelesen · {z['phase']} · Alter {z['alter']:.1f}" + (f" · Fehler: {s['fehler'][0]}" if s["fehler"] else ""))
        for e in s["gelesen"]:
            print(f"  {e['alter']:.1f} J · {e['welt']} · {e['titel']} ({e['weg']})")
        u = UeberraschungText(store, log).run()
        print(f"{g.name} · Überraschung: {u['geprueft']} Erlebnisse geprüft, {len(u['markiert'])} markiert")
        for nr, art, wert, titel in u["markiert"][-5:]:
            print(f"  [{art}] {titel} ({wert})")
        gd = Gedaechtnis(store, log)
        st = gd.run()
        print(f"{g.name} · Gedächtnis: {st['stuecke']} Stücke, {st['begriffe']} Begriffe · am hellsten: "
              + ", ".join(t for t, _ in st["leuchtend"][:3]))
        # Ringlinie rückwärts: erst Datentest, dann Gegenprüfen, dann neue Takte (jede Station hat ihren Budget-Topf)
        for r in Datentest(store, log, g.charakter).run():
            if r.get("status") != "ok":
                print(f"{g.name} · Datentest: {r['status']}")
                continue
            print(f"{g.name} · Datentest: {r['anker']} × {r['partner']}: {r['vermutung']} → {r['ergebnis']}"
                  + (f" ({r['bricht']})" if r["bricht"] else ""))
        for r in Gegenpruefen(store, log, g.charakter).run():
            if r.get("status") != "ok":
                print(f"{g.name} · Gegenprüfen: {r['status']}")
                continue
            print(f"{g.name} · Gegenprüfen: {'Fangpaar ' if r['fang'] else ''}{r['anker']} × {r['partner']} → {r['urteil']}"
                  f" (Richter {r['richter']}, p {r['p']})" + (f", Abbruch: {r['abbruch']}" if r["abbruch"] else ""))
        for r in Arbeitsraum(store, log, g.charakter, gedaechtnis=gd).run():
            if r.get("anker"):
                print(f"{g.name} · Takt: {r['anker']} ({r['welt_a']}) × {r['partner']} ({r['welt_b']}) über {r['wie']}"
                      f" → {r.get('urteil', r['status'])}" + (f": {r['verbindung']}" if r.get("verbindung") else ""))
        return 0
    finally:
        store.close()
        lock.close()


def cmd_gehirne() -> int:
    for g in gehirne.alle():
        if not g.db.exists():
            print(f"{g.id} · {g.name}: noch nicht gestartet")
            continue
        st = Store(g.db)
        try:
            if g.charakter:
                z = st.recall("eingang", "leben", {})
                print(f"{g.id} · {g.name}: {st.erlebnis_stats()} · Phase {z.get('phase', 0) + 1}/{len(g.charakter['phasen'])}")
                for r in st.erlebnisse(8):
                    print(f"  #{r[0]} {r[1]:.1f} J · {r[3]} · {r[4]} ({r[5]}{', von ' + r[6] if r[6] else ''})")
            else:
                c = st.count_points()
                print(f"{g.id} · {g.name}: {sum(c.values())} Werte in {len(c)} Reihen")
        finally:
            st.close()
    return 0


def cmd_messbuch() -> int:
    from . import messbuch
    print(messbuch.tabelle(messbuch.alle()))
    return 0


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
    lb = sub.add_parser("leben")
    lb.add_argument("--gehirn", default="test-1-runde-1")
    lb.add_argument("-n", type=int, default=None)
    sub.add_parser("gehirne")
    sub.add_parser("messbuch")
    e = sub.add_parser("events")
    e.add_argument("-n", type=int, default=30)
    a = p.parse_args(argv)
    if a.cmd == "run":
        return cmd_run(False, a.quellen)
    if a.cmd == "backfill":
        return cmd_run(True, a.quellen)
    if a.cmd == "status":
        return cmd_status()
    if a.cmd == "leben":
        return cmd_leben(a.gehirn, a.n)
    if a.cmd == "gehirne":
        return cmd_gehirne()
    if a.cmd == "messbuch":
        return cmd_messbuch()
    return cmd_events(a.n)


if __name__ == "__main__":
    sys.exit(main())
