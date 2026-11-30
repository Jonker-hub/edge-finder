"""Pegelonline (WSV): Wasserstände der Bundeswasserstraßen, 15-Minuten-Werte, bis 30 Tage zurück."""
from __future__ import annotations

import urllib.parse
from datetime import datetime

from ..config import PEGEL_STATIONS
from ..net import get_json
from . import SeriesDef

BASE = "https://www.pegelonline.wsv.de/webservices/rest-api/v2/stations"


def parse(rows: list[dict]) -> list[tuple[int, float]]:
    out = []
    for r in rows:
        v = r.get("value")
        if v is None:
            continue
        ts = int(datetime.fromisoformat(r["timestamp"]).timestamp())
        out.append((ts, float(v)))
    return out


def fetch(days: int = 3):
    days = max(1, min(30, days))
    for short, water in PEGEL_STATIONS:
        sd = SeriesDef(id=f"pegel:{short}", source="pegelonline", name=f"Pegel {short.title()} ({water.title()})",
                       unit="cm", meta={"station": short, "water": water}, seasonal="none", step_s=900)
        url = f"{BASE}/{urllib.parse.quote(short)}/W/measurements.json?start=P{days}D"
        yield sd, url, lambda u=url: parse(get_json(u))
