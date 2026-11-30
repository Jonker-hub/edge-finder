"""Ereignis-Log: jede Nachricht zwischen Stationen landet als eine JSON-Zeile.

Schema (docs/03): {"t","von","nach","fall","art","inhalt","daten","bezug"}
Das 3D-Gehirn liest diese Dateien live und als Wiederholung.
"""
from __future__ import annotations

import json
import secrets
from datetime import datetime, timezone
from pathlib import Path


def now_iso() -> str:
    return datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")


def new_case_id() -> str:
    return "F-" + datetime.now(timezone.utc).strftime("%Y%m%d") + "-" + secrets.token_hex(3)


class EventLog:
    def __init__(self, folder: Path):
        self.folder = folder
        folder.mkdir(parents=True, exist_ok=True)

    def emit(self, von: str, nach: str, art: str, inhalt: str, fall: str | None = None,
             daten: dict | None = None, bezug: list[str] | None = None) -> dict:
        ev = {
            "t": now_iso(), "von": von, "nach": nach, "fall": fall or new_case_id(),
            "art": art, "inhalt": inhalt, "daten": daten or {}, "bezug": bezug or [],
        }
        day = ev["t"][:10]
        with open(self.folder / f"{day}.jsonl", "a", encoding="utf-8") as f:
            f.write(json.dumps(ev, ensure_ascii=False) + "\n")
        return ev

    def read(self, day: str | None = None) -> list[dict]:
        files = [self.folder / f"{day}.jsonl"] if day else sorted(self.folder.glob("*.jsonl"))
        out: list[dict] = []
        for p in files:
            if p.exists():
                with open(p, encoding="utf-8") as f:
                    out.extend(json.loads(line) for line in f if line.strip())
        return out
