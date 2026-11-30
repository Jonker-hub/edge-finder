"""Steam Community Market: aktueller Preis und 24h-Volumen je Item.

Ohne Login gibt es keine Preis-Historie, darum baut Edge-Finder sie selbst auf,
indem es regelmäßig abfragt. Nur lesen, mit Pause zwischen Abrufen.
"""
from __future__ import annotations

import re
import time
import urllib.parse

from ..config import STEAM_APPID, STEAM_CURRENCY, STEAM_ITEMS, STEAM_PAUSE_S
from ..net import get_json
from . import SeriesDef

BASE = "https://steamcommunity.com/market/priceoverview/"


def parse_price(s: str | None) -> float | None:
    """'0,16€' → 0.16 ; '1.234,50€' → 1234.5 ; '$1.23' → 1.23"""
    if not s:
        return None
    s = re.sub(r"[^\d,.\-]", "", s)
    if "," in s and "." in s:
        s = s.replace(".", "").replace(",", ".") if s.rfind(",") > s.rfind(".") else s.replace(",", "")
    elif "," in s:
        s = s.replace(",", ".")
    try:
        return float(s)
    except ValueError:
        return None


def parse_volume(s: str | None) -> float | None:
    if not s:
        return None
    s = re.sub(r"[^\d]", "", s)
    return float(s) if s else None


def fetch():
    now = int(time.time()) // 900 * 900  # auf 15 Minuten runden
    for i, item in enumerate(STEAM_ITEMS):
        url = BASE + "?" + urllib.parse.urlencode(
            {"appid": STEAM_APPID, "currency": STEAM_CURRENCY, "market_hash_name": item})
        price = SeriesDef(id=f"steam:{item}", source="steam", name=f"Steam {item} (Preis)", unit="EUR",
                          meta={"item": item, "appid": STEAM_APPID}, seasonal="daily", step_s=900)
        vol = SeriesDef(id=f"steam-vol:{item}", source="steam", name=f"Steam {item} (24h-Volumen)", unit="Stück",
                        meta={"item": item, "appid": STEAM_APPID}, seasonal="daily", step_s=900)

        def load(url=url, i=i):
            if i:
                time.sleep(STEAM_PAUSE_S)
            d = get_json(url)
            if not d.get("success"):
                return {"leer": True}
            p = parse_price(d.get("median_price") or d.get("lowest_price"))
            v = parse_volume(d.get("volume"))
            return {"price": [(now, p)] if p is not None else [], "vol": [(now, v)] if v is not None else []}

        yield (price, vol), url, load
