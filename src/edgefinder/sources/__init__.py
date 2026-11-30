"""Datenquellen. Jede liefert Listen von (Reihen-Definition, Punkte)."""
from __future__ import annotations

from dataclasses import dataclass, field


@dataclass
class SeriesDef:
    id: str
    source: str
    name: str
    unit: str = ""
    meta: dict = field(default_factory=dict)
    seasonal: str = "none"  # none | daily | weekly
    step_s: int = 3600      # typischer Abstand der Messpunkte
