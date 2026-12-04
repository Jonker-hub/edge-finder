"""Station Gedächtnis (Vorbild Hippocampus), v1 für Gehirne mit Lebenslauf.

Was hier liegt:
- Stücke: jede gelesene Sache (Artikeltitel) ist ein Stück. Jedes Lesen legt eine Spur mit dem Lebensalter an.
  Was die Überraschung markiert hat, zählt wie 3 Spuren (Startwert).
- Begriffe: jedes Stück hängt an seinen Begriffen (Begriffsnetz). Jedes Vorkommen eines Begriffs ist eine Spur.

Wie stark etwas gerade „leuchtet“ (Aktivierung nach ACT-R):
    B = ln( Σ  Δt^-d )      Δt = Tage seit der Spur (Lebensalter), d = 0,5
Frisches leuchtet stark und verblasst schnell, ein Rest bleibt lange. Oft Erlebtes leuchtet stärker.

Abruf (Teil weckt Ganzes): Hinweis-Begriffe verteilen Aktivierung auf alle Stücke, die sie enthalten.
Ein Begriff, der an vielen Stücken hängt, verteilt sich dünn (Fächer-Effekt):
    Score = B(Stück) + Σ_Hinweise  (S − ln Fächer)  + Rauschen (logistisch, s = 0,25)

Merkmale (Form, Rolle, Akteure, Zeit) kommen in v2 mit einem Sprachmodell dazu.
"""
from __future__ import annotations

import math
import random
from collections import defaultdict

from ..events import EventLog
from ..store import Store
from .ueberraschung_text import KLEIN, begriffe, namen

NAME = "gedaechtnis"
TAG = 365.0


class Gedaechtnis:
    def __init__(self, store: Store, log: EventLog | None = None, d: float = 0.5, s: float = 0.25,
                 extra_spuren: int = 2, S: float = 2.0, rnd: random.Random | None = None):
        self.store, self.log = store, log
        self.d, self.s, self.extra, self.S = d, s, extra_spuren, S
        self.rnd = rnd or random.Random()
        self._laden()

    def _laden(self) -> None:
        db = self.store.db
        rows = list(db.execute("SELECT nr, alter_j, welt, titel, text FROM erlebnisse ORDER BY nr"))
        klein = set()
        for r in rows:
            klein.update(KLEIN.findall(r[4]))
        klein |= {w.lower() for w in namen(r[4] for r in rows)}
        mark = defaultdict(int)
        try:
            for nr, n in db.execute("SELECT erlebnis_nr, SUM(markiert) FROM ueberraschungen GROUP BY erlebnis_nr"):
                mark[nr] = int(n or 0)
        except Exception:  # Überraschung noch nie gelaufen
            pass
        self.stuecke: dict[str, dict] = {}
        self.begriffe: dict[str, dict] = defaultdict(lambda: {"spuren": [], "stuecke": set()})
        self.jetzt = rows[-1][1] if rows else 0.0
        for nr, alter, welt, titel, text in rows:
            st = self.stuecke.setdefault(titel, {"spuren": [], "welten": set(), "begriffe": set(), "markiert": 0, "nr": []})
            n = 1 + (self.extra if mark[nr] else 0)
            st["spuren"] += [alter] * n
            st["welten"].add(welt)
            st["markiert"] += mark[nr]
            st["nr"].append(nr)
            B = begriffe(text, klein)
            st["begriffe"] |= B
            for b in B:
                self.begriffe[b]["spuren"].append(alter)
                self.begriffe[b]["stuecke"].add(titel)

    def _B(self, spuren: list[float], jetzt: float | None = None) -> float:
        jetzt = self.jetzt if jetzt is None else jetzt
        s = sum((max(0.0, jetzt - a) * TAG + 1.0) ** -self.d for a in spuren if a <= jetzt)
        return math.log(s) if s > 0 else float("-inf")

    def rauschen(self) -> float:
        u = min(max(self.rnd.random(), 1e-9), 1 - 1e-9)
        return self.s * math.log(u / (1 - u))

    def aktivierung(self, titel: str, jetzt: float | None = None) -> float:
        return self._B(self.stuecke[titel]["spuren"], jetzt)

    def leuchtend(self, k: int = 15, jetzt: float | None = None, mit_rauschen: bool = False) -> list[tuple[str, float]]:
        out = [(t, self._B(st["spuren"], jetzt) + (self.rauschen() if mit_rauschen else 0.0)) for t, st in self.stuecke.items()]
        return sorted(out, key=lambda x: -x[1])[:k]

    def abruf(self, hinweise: list[str], k: int = 5, jetzt: float | None = None, rauschen: bool = True,
              ausser: set[str] | None = None) -> list[dict]:
        """Teil weckt Ganzes: Stücke, die zu den Hinweis-Begriffen passen, gewichtet mit ihrer Aktivierung."""
        ausser = ausser or set()
        spread = defaultdict(float)
        treffer = defaultdict(list)
        for h in hinweise:
            b = self.begriffe.get(h)
            if not b:
                continue
            gewicht = self.S - math.log(len(b["stuecke"]))
            for t in b["stuecke"]:
                spread[t] += gewicht
                treffer[t].append(h)
        out = []
        for t, sp in spread.items():
            if t in ausser:
                continue
            B = self.aktivierung(t, jetzt)
            n = self.rauschen() if rauschen else 0.0
            out.append({"titel": t, "score": round(B + sp + n, 3), "basis": round(B, 3), "ausbreitung": round(sp, 3),
                        "ueber": treffer[t], "welten": sorted(self.stuecke[t]["welten"])})
        return sorted(out, key=lambda x: -x["score"])[:k]

    def run(self) -> dict:
        """Nach jedem Lesen: was gerade am stärksten leuchtet, ins Stationsgedächtnis und ins Log."""
        top = self.leuchtend(15)
        bg = sorted(((b, self._B(v["spuren"])) for b, v in self.begriffe.items()), key=lambda x: -x[1])[:20]
        stand = {"alter": self.jetzt, "stuecke": len(self.stuecke), "begriffe": len(self.begriffe),
                 "leuchtend": [(t, round(a, 2)) for t, a in top], "begriffe_leuchtend": [(b, round(a, 2)) for b, a in bg]}
        self.store.remember(NAME, "stand", stand)
        if self.log:
            self.log.emit(NAME, "arbeitsraum", "stand", f"Alter {self.jetzt:.1f}: {len(self.stuecke)} Stücke, "
                          f"am hellsten: {', '.join(t for t, _ in top[:3])}", daten=stand)
        return stand
