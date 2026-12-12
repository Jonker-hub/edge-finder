"""Claude-Tagesbudget je Gehirn, aufgeteilt in Töpfe je Station (Arbeitsraum, Gegenprüfen, Datentest).

Je Topf gilt: bis jetzt erlaubt ist der Anteil des Tages, der schon vorbei ist, plus ein kleiner Spielraum
(gleichmäßig über den Tag verteilt). Meldet Claude Code ein Abo-Limit, pausieren alle Töpfe eine Stunde.
"""
from __future__ import annotations

import time

from ..store import Store

PAUSE = ("arbeitsraum", "pause_bis")  # gemeinsame Pause, Schlüssel wie bisher


def _heute(store: Store, topf: str) -> int:
    heute = time.strftime("%Y-%m-%d")
    b = store.recall(topf, "claude_heute", {"tag": heute, "n": 0})
    return b["n"] if b["tag"] == heute else 0


def ok(store: Store, topf: str, pro_tag: int, spielraum: int = 2) -> bool:
    if time.time() < store.recall(*PAUSE, 0):
        return False
    lt = time.localtime()
    anteil = (lt.tm_hour * 3600 + lt.tm_min * 60 + lt.tm_sec) / 86400
    return _heute(store, topf) < min(pro_tag, pro_tag * anteil + spielraum)


def zaehlen(store: Store, topf: str, n: int = 1) -> None:
    store.remember(topf, "claude_heute", {"tag": time.strftime("%Y-%m-%d"), "n": _heute(store, topf) + n})


def bei_fehler(store: Store, ex: Exception) -> None:
    if "Abo-Limit" in str(ex):
        store.remember(*PAUSE, time.time() + 3600)
