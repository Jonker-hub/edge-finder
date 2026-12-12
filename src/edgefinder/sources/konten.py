"""Reddit und X über das Agenten-Google-Konto (jokom33ger@gmail.com) im Agenten-Chrome (~/Agent/chrome).
Einmal von Hand angemeldet mit „Reddit und X anmelden.command“ (dort „Mit Google fortfahren“).

Der Eingang liest über das Agenten-Chrome (Port 9222) in einem eigenen Tab. Läuft es nicht, startet er es
selbst mit ~/Agent/chrome-starten.command (unsichtbar/headless blocken Reddit und X). Kein API-Schlüssel, kein Geld.
Nur ein Prozess zugleich; ist das Profil belegt (anderes Gehirn liest gerade), kommt nichts.
"""
from __future__ import annotations

import fcntl
import json
import subprocess
import time
import random
import re
import urllib.parse
import urllib.request
from contextlib import contextmanager
from pathlib import Path

from .. import config
from . import lexikon

PROFIL = Path.home() / "Agent" / "chrome"
MARKE = config.DATA_DIR / "konten.json"
CDP = "http://127.0.0.1:9222"
STARTER = Path.home() / "Agent" / "chrome-starten.command"


def angemeldet(dienst: str) -> bool:
    """True nur, wenn konten.json den Dienst ausdrücklich als angemeldet führt."""
    if not (MARKE.exists() and PROFIL.exists()):
        return False
    try:
        return bool(json.loads(MARKE.read_text()).get(dienst))
    except (ValueError, OSError):
        return False


def _cdp_laeuft() -> bool:
    try:
        urllib.request.urlopen(CDP + "/json/version", timeout=2).read()
        return True
    except Exception:
        return False


def _chrome_bereit() -> bool:
    """Agenten-Chrome erreichbar machen; startet es bei Bedarf (bis 30 s warten)."""
    if _cdp_laeuft():
        return True
    if not STARTER.exists():
        return False
    subprocess.run(["bash", str(STARTER)], timeout=30, check=False)
    for _ in range(30):
        if _cdp_laeuft():
            return True
        time.sleep(1)
    return False


@contextmanager
def _browser():
    """Browser-Kontext mit dem angemeldeten Agenten-Profil, oder None, wenn belegt."""
    lock = open(config.DATA_DIR / ".konten.lock", "w")
    try:
        fcntl.flock(lock, fcntl.LOCK_EX | fcntl.LOCK_NB)
    except OSError:
        lock.close()
        yield None
        return
    from playwright.sync_api import sync_playwright
    try:
        with sync_playwright() as p:
            if not _chrome_bereit():
                raise RuntimeError("Agenten-Chrome startet nicht (Port 9222)")
            ctx = p.chromium.connect_over_cdp(CDP).contexts[0]
            offen = list(ctx.pages)
            try:
                yield ctx
            finally:
                for pg in ctx.pages:  # nur eigene Tabs schließen
                    if pg not in offen:
                        pg.close()
    finally:
        fcntl.flock(lock, fcntl.LOCK_UN)
        lock.close()


def _sauber(t: str) -> str:
    return re.sub(r"\s+", " ", t or "").strip()


def _json(page, url: str):
    """JSON per Seitenaufruf holen (ctx.request und fetch werden von Reddit mit 403 geblockt)."""
    r = page.goto(url, timeout=45000)
    if not r or not r.ok:
        raise RuntimeError(f"Reddit {r.status if r else '?'}")
    return json.loads(page.locator("body").inner_text())


def reddit(q: str, rnd: random.Random) -> dict | None:
    if not angemeldet("reddit"):
        return None
    such = lexikon.englisch(q)
    with _browser() as ctx:
        if ctx is None:
            return None
        page = ctx.new_page()
        # search.json ist gesperrt -> Suche über old.reddit (HTML), Inhalte über comments/<id>.json
        r = page.goto("https://old.reddit.com/search?" + urllib.parse.urlencode(
            {"q": such, "sort": rnd.choice(["top", "relevance", "new"]), "t": "all"}), timeout=45000)
        if not r or not r.ok:
            raise RuntimeError(f"Reddit {r.status if r else '?'}")
        ids = page.evaluate("""() => [...document.querySelectorAll('.search-result-link')]
            .map(e => (e.getAttribute('data-fullname') || '').replace('t3_', '')).filter(Boolean)""")
        if not ids:
            return None
        daten = _json(page, f"https://www.reddit.com/comments/{rnd.choice(ids[:10])}.json?sort=top&limit=15&depth=1")
        p = daten[0]["data"]["children"][0]["data"]
        if len(p.get("selftext", "")) > 200:
            text = p["selftext"]
        else:  # Linkpost: die besten Kommentare lesen
            kom = [c["data"].get("body", "") for c in daten[1]["data"]["children"] if c.get("kind") == "t1"]
            kom = [k for k in kom if len(k) > 150]
            if not kom:
                return None
            text = "\n\n".join(kom[:3])
    sub = p.get("subreddit", "")
    return {"titel": f"Reddit r/{sub}: {p.get('title', q)}"[:200], "text": _sauber(text)[:4000],
            "links": [sub, q], "kategorien": [sub], "quelle": "reddit", "niveau": "szene"}


def x(q: str, rnd: random.Random) -> dict | None:
    if not angemeldet("x"):
        return None
    such = rnd.choice([q, lexikon.englisch(q)]) + " min_faves:20 -filter:replies"
    with _browser() as ctx:
        if ctx is None:
            return None
        page = ctx.new_page()
        page.goto("https://x.com/search?" + urllib.parse.urlencode({"q": such, "f": "top"}), timeout=45000)
        try:
            page.wait_for_selector("article div[lang]", timeout=25000)  # data-testid gibt es nicht mehr
        except Exception:
            if "login" in page.url:
                raise RuntimeError("X: nicht mehr angemeldet")
            return None
        page.mouse.wheel(0, 2500)
        page.wait_for_timeout(1500)
        texte = [_sauber(t) for t in page.locator("article div[lang]").all_inner_texts()]
    texte = [t for t in texte if len(t) > 100]
    if not texte:
        return None
    t = rnd.choice(texte)
    tags = re.findall(r"#(\w+)", t)
    return {"titel": f"X: {t[:60]}", "text": t[:3000], "links": tags or [q], "kategorien": tags,
            "quelle": "x", "niveau": "szene"}
