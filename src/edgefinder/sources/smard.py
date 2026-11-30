"""SMARD (Bundesnetzagentur): Strommarktdaten, Stundenwerte in Wochenblöcken."""
from __future__ import annotations

from ..config import SMARD_SERIES
from ..net import get_json
from . import SeriesDef

BASE = "https://www.smard.de/app/chart_data"


def parse(payload: dict) -> list[tuple[int, float]]:
    out = []
    for ts_ms, v in payload.get("series", []):
        if v is None:
            continue  # Zukunft oder fehlender Wert
        out.append((int(ts_ms) // 1000, float(v)))
    return out


def fetch(weeks: int = 1):
    weeks = max(1, min(52, weeks))
    for fid, region, name, unit in SMARD_SERIES:
        sd = SeriesDef(id=f"smard:{fid}:{region}", source="smard", name=name, unit=unit,
                       meta={"filter": fid, "region": region}, seasonal="weekly", step_s=3600)

        def load(fid=fid, region=region):
            idx = get_json(f"{BASE}/{fid}/{region}/index_hour.json")["timestamps"]
            pts: list[tuple[int, float]] = []
            for ts in idx[-(weeks + 1):]:  # letzte Woche ist oft noch unvollständig
                pts += parse(get_json(f"{BASE}/{fid}/{region}/{fid}_{region}_hour_{ts}.json"))
            return pts

        yield sd, f"{BASE}/{fid}/{region}", load
