"""Wikipedia-Seitenaufrufe je Artikel und Tag (Wikimedia REST API, frei, ohne Schlüssel).

Freie Zeitreihe für fast jedes Thema: wie viel Aufmerksamkeit bekommt etwas? Für den Datentest.
"""
from __future__ import annotations

import time
import urllib.parse
from datetime import datetime, timedelta, timezone

from .. import net

API = "https://wikimedia.org/api/rest_v1/metrics/pageviews/per-article/{p}/all-access/user/{a}/daily/{s}/{e}"


def taeglich(artikel: str, sprache: str = "de", tage: int = 1100) -> list[tuple[int, float]]:
    """[(ts Tagesbeginn UTC, Aufrufe)] der letzten `tage` Tage bis gestern."""
    ende = datetime.now(timezone.utc).date() - timedelta(days=1)
    start = ende - timedelta(days=tage)
    url = API.format(p=f"{sprache}.wikipedia", a=urllib.parse.quote(artikel.replace(" ", "_"), safe=""),
                     s=start.strftime("%Y%m%d"), e=ende.strftime("%Y%m%d"))
    d = net.get_json(url, retries=1)
    out = []
    for it in d.get("items", []):
        t = datetime.strptime(it["timestamp"][:8], "%Y%m%d").replace(tzinfo=timezone.utc)
        out.append((int(t.timestamp()), float(it["views"])))
    time.sleep(0.3)
    return out
