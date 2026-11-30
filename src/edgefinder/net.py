"""Kleiner HTTP-Helfer ohne Fremdpakete."""
from __future__ import annotations

import json
import time
import urllib.error
import urllib.request

from .config import USER_AGENT


class FetchError(RuntimeError):
    pass


def get_json(url: str, timeout: float = 30, retries: int = 2, pause: float = 3.0):
    last = None
    for attempt in range(retries + 1):
        try:
            req = urllib.request.Request(url, headers={"User-Agent": USER_AGENT, "Accept": "application/json"})
            with urllib.request.urlopen(req, timeout=timeout) as r:
                return json.loads(r.read().decode("utf-8"))
        except urllib.error.HTTPError as e:
            last = e
            if e.code in (400, 403, 404):
                break  # nicht wiederholen
            time.sleep(pause * (attempt + 1) * (4 if e.code == 429 else 1))
        except (urllib.error.URLError, TimeoutError, json.JSONDecodeError) as e:
            last = e
            time.sleep(pause * (attempt + 1))
    raise FetchError(f"{url}: {last}")
