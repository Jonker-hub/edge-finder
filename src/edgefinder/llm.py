"""Sprachmodell für die Stationen, die denken müssen (Arbeitsraum, Gegenprüfen).

Weg 1 (Standard): Claude Code im Abo (`claude -p`), Modell haiku, sonnet oder opus. Kein API-Schlüssel nötig,
Claude Code muss auf dem Mac installiert und einmal angemeldet sein. Achtung: zählt aufs Abo-Kontingent.
Weg 2 (falls vorhanden): API-Schlüssel aus ANTHROPIC_API_KEY oder data/anthropic_key.txt.
"""
from __future__ import annotations

import json
import os
import re
import shutil
import subprocess
import time
from pathlib import Path

from . import config

HAIKU, SONNET, OPUS = "haiku", "sonnet", "opus"
KANDIDATEN = ["~/.local/bin/claude", "~/.claude/local/claude", "/opt/homebrew/bin/claude", "/usr/local/bin/claude",
              "~/.npm-global/bin/claude"]


class LLMError(RuntimeError):
    pass


def claude_cli() -> str | None:
    p = shutil.which("claude")
    if p:
        return p
    for k in KANDIDATEN:
        q = Path(k).expanduser()
        if q.exists():
            return str(q)
    return None


class _Ergebnis:
    def __init__(self, code, out, err):
        self.returncode, self.stdout, self.stderr = code, out, err


def _lauf(cmd: list[str], text: str, timeout: int):
    """Startet Claude Code in eigener Prozessgruppe; bei Zeitüberschreitung wird die ganze Gruppe beendet,
    damit keine Kindprozesse den Lauf festhalten. None = Zeit überschritten."""
    import signal
    env = {**os.environ, "PATH": os.environ.get("PATH", "") + ":/opt/homebrew/bin:/usr/local/bin"}
    p = subprocess.Popen(cmd, stdin=subprocess.PIPE, stdout=subprocess.PIPE, stderr=subprocess.PIPE, text=True,
                         env=env, start_new_session=True)
    try:
        out, err = p.communicate(text, timeout=timeout)
        return _Ergebnis(p.returncode, out, err)
    except subprocess.TimeoutExpired:
        try:
            os.killpg(p.pid, signal.SIGKILL)
        except ProcessLookupError:
            pass
        try:
            p.communicate(timeout=5)
        except Exception:
            pass
        return None


def frage(system: str, text: str, modell: str = HAIKU, timeout: int = 180, versuche: int = 3) -> str:
    cli = claude_cli()
    if not cli:
        raise LLMError("Claude Code nicht gefunden")
    cmd = [cli, "-p", "--model", modell, "--output-format", "json", "--append-system-prompt", system]
    err = ""
    for i in range(versuche):
        r = _lauf(cmd, text, timeout)
        if r is None:
            err = f"keine Antwort nach {timeout} s (evtl. nicht angemeldet)"
            continue
        if r.returncode == 0:
            try:
                d = json.loads(r.stdout)
                if d.get("is_error"):
                    raise LLMError(str(d.get("result"))[:300])
                return str(d.get("result", ""))
            except json.JSONDecodeError:
                return r.stdout
        try:
            d = json.loads(r.stdout)
            err = str(d.get("result") or d)[:300]
        except json.JSONDecodeError:
            err = (r.stderr or r.stdout)[-300:]
        if "authenticate" in err.lower() or "login" in err.lower():
            raise LLMError(f"Claude Code nicht angemeldet: {err}")
        if "usage limit" in err.lower() or "rate limit" in err.lower():
            raise LLMError(f"Abo-Limit erreicht: {err}")
        time.sleep(10 * (i + 1))
    raise LLMError(f"Claude Code antwortet nicht: {err}")


def json_aus(txt: str) -> dict:
    m = re.search(r"\{.*\}", txt, re.S)
    if not m:
        raise LLMError(f"keine JSON-Antwort: {txt[:200]}")
    roh = m.group(0)
    try:
        return json.loads(roh)
    except json.JSONDecodeError:
        pass
    # Claude setzt manchmal Anführungszeichen ohne Escape in Texte: Felder einzeln herauslösen,
    # ein Wert endet erst vor dem nächsten '", "schlüssel":' oder vor der schließenden Klammer.
    d = {}
    for k in re.finditer(r'"(\w+)"\s*:\s*', roh):
        rest = roh[k.end():]
        if rest.startswith('"'):
            e = re.search(r'"\s*(?:,\s*"\w+"\s*:|\}\s*$)', rest[1:], re.S)
            if e:
                d[k.group(1)] = rest[1:1 + e.start()].replace('\\"', '"')
        else:
            v = re.match(r'[^,}\n]+', rest)
            if v:
                try:
                    d[k.group(1)] = json.loads(v.group(0).strip())
                except json.JSONDecodeError:
                    d[k.group(1)] = v.group(0).strip()
    if not d:
        raise LLMError(f"JSON nicht lesbar: {roh[:200]}")
    return d


def status_pruefen(neu_nach_s: int = 6 * 3600) -> str | None:
    """Einmal je 6 Stunden: Ist Claude Code da und angemeldet? Ergebnis in data/llm_status.json."""
    p = config.DATA_DIR / "llm_status.json"
    if p.exists() and time.time() - p.stat().st_mtime < neu_nach_s:
        return None
    st = {"zeit": time.strftime("%Y-%m-%d %H:%M"), "claude_code": claude_cli(), "ok": False, "fehler": "Prüfung läuft"}
    p.write_text(json.dumps(st, ensure_ascii=False, indent=1), encoding="utf-8")  # Marke: nicht doppelt prüfen
    if st["claude_code"]:
        try:
            v = subprocess.run([st["claude_code"], "--version"], capture_output=True, text=True, timeout=30)
            st["version"] = (v.stdout or v.stderr).strip()[:100]
            st["test"] = frage("Antworte nur mit dem Wort OK.", "Test", HAIKU, timeout=60, versuche=1)[:100]
            st["ok"] = "OK" in st["test"].upper()
            if st["ok"]:
                st.pop("fehler", None)
        except Exception as ex:
            st["ok"], st["fehler"] = False, f"{type(ex).__name__}: {str(ex)[:300]}"
    else:
        st["ok"], st["fehler"] = False, "Claude Code nicht installiert"
    p.write_text(json.dumps(st, ensure_ascii=False, indent=1), encoding="utf-8")
    return f"{'bereit' if st['ok'] else 'nicht bereit'} ({st.get('fehler') or st.get('version')})"
