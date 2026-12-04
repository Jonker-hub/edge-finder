"""Claude-API ohne Fremdpakete. Schlüssel kommt aus ANTHROPIC_API_KEY oder der Datei data/anthropic_key.txt
(nicht im Git). Modell je Aufgabe wählbar; Standard: Haiku 5.5, bei Bedarf Sonnet oder stärker."""
from __future__ import annotations

import json
import os
import re
import time
import urllib.error
import urllib.request

from . import config

URL = "https://api.anthropic.com/v1/messages"
HAIKU = "claude-haiku-5-5"
SONNET = "claude-sonnet-5-5"


class LLMError(RuntimeError):
    pass


def schluessel() -> str | None:
    k = os.environ.get("ANTHROPIC_API_KEY")
    if k:
        return k.strip()
    p = config.DATA_DIR / "anthropic_key.txt"
    if p.exists():
        k = p.read_text(encoding="utf-8").strip()
        return k or None
    return None


def frage(system: str, text: str, modell: str = HAIKU, max_tokens: int = 800, retries: int = 3) -> tuple[str, dict]:
    k = schluessel()
    if not k:
        raise LLMError("kein API-Schlüssel (data/anthropic_key.txt)")
    body = json.dumps({"model": modell, "max_tokens": max_tokens, "system": system,
                       "messages": [{"role": "user", "content": text}]}).encode("utf-8")
    last = None
    for i in range(retries + 1):
        req = urllib.request.Request(URL, data=body, method="POST", headers={
            "x-api-key": k, "anthropic-version": "2023-06-01", "content-type": "application/json"})
        try:
            with urllib.request.urlopen(req, timeout=90) as r:
                d = json.loads(r.read().decode("utf-8"))
            txt = "".join(c.get("text", "") for c in d.get("content", []) if c.get("type") == "text")
            return txt, d.get("usage", {})
        except urllib.error.HTTPError as e:
            last = f"HTTP {e.code}: {e.read()[:300]!r}"
            if e.code in (400, 401, 403, 404):
                break
            time.sleep(5 * (i + 1) * (3 if e.code in (429, 529) else 1))
        except (urllib.error.URLError, TimeoutError) as e:
            last = str(e)
            time.sleep(5 * (i + 1))
    raise LLMError(last or "unbekannter Fehler")


def json_aus(txt: str) -> dict:
    m = re.search(r"\{.*\}", txt, re.S)
    if not m:
        raise LLMError(f"keine JSON-Antwort: {txt[:200]}")
    return json.loads(m.group(0))
