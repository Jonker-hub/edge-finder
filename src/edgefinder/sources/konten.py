"""Reddit und X über Jonahs Extra-Konto: ein eigenes Browser-Profil (data/browser-profil), einmal von Hand
angemeldet mit „Reddit und X anmelden.command“. Danach liest der Eingang unsichtbar mit diesem Profil.

Kein API-Schlüssel, kein Geld. Sparsam: wenige Abrufe, damit das Konto nicht auffällt.
Das Profil kann nur ein Prozess zugleich öffnen; ist es belegt (anderes Gehirn liest gerade), kommt nichts.
"""
from __future__ import annotations

import fcntl
import json
import random
import re
import urllib.parse
from contextlib import contextmanager

from .. import config
from . import lexikon

PROFIL = config.DATA_DIR / "browser-profil"


def angemeldet() -> bool:
    return (PROFIL / "angemeldet.json").exists()


@contextmanager
def _browser():
    """Unsichtbarer Browser mit dem angemeldeten Profil, oder None, wenn belegt."""
    lock = open(PROFIL / ".lock", "w")
    try:
        fcntl.flock(lock, fcntl.LOCK_EX | fcntl.LOCK_NB)
    except OSError:
        lock.close()
        yield None
        return
    from playwright.sync_api import sync_playwright
    kanal = json.loads((PROFIL / "angemeldet.json").read_text()).get("kanal")
    try:
        with sync_playwright() as p:
            ctx = p.chromium.launch_persistent_context(str(PROFIL / "chrome"), headless=True, channel=kanal,
                                                       locale="de-DE", viewport={"width": 1280, "height": 1600})
            try:
                yield ctx
            finally:
                ctx.close()
    finally:
        fcntl.flock(lock, fcntl.LOCK_UN)
        lock.close()


def _sauber(t: str) -> str:
    return re.sub(r"\s+", " ", t or "").strip()


def reddit(q: str, rnd: random.Random) -> dict | None:
    if not angemeldet():
        return None
    such = lexikon.englisch(q)
    with _browser() as ctx:
        if ctx is None:
            return None
        r = ctx.request.get("https://www.reddit.com/search.json?" + urllib.parse.urlencode(
            {"q": such, "sort": rnd.choice(["top", "relevance", "new"]), "t": "all", "limit": 25}))
        if not r.ok:
            raise RuntimeError(f"Reddit {r.status}")
        posts = [c["data"] for c in r.json().get("data", {}).get("children", [])]
        if not posts:
            return None
        lang = [p for p in posts if len(p.get("selftext", "")) > 200]
        if lang:
            p = rnd.choice(lang)
            text = p["selftext"]
        else:  # Linkposts: die besten Kommentare lesen
            p = rnd.choice(posts[:10])
            r2 = ctx.request.get(f"https://www.reddit.com/comments/{p['id']}.json?sort=top&limit=15&depth=1")
            if not r2.ok:
                raise RuntimeError(f"Reddit {r2.status}")
            kom = [c["data"].get("body", "") for c in r2.json()[1]["data"]["children"] if c.get("kind") == "t1"]
            kom = [k for k in kom if len(k) > 150]
            if not kom:
                return None
            text = "\n\n".join(kom[:3])
    sub = p.get("subreddit", "")
    return {"titel": f"Reddit r/{sub}: {p.get('title', q)}"[:200], "text": _sauber(text)[:4000],
            "links": [sub, q], "kategorien": [sub], "quelle": "reddit", "niveau": "szene"}


def x(q: str, rnd: random.Random) -> dict | None:
    if not angemeldet():
        return None
    such = rnd.choice([q, lexikon.englisch(q)]) + " min_faves:20 -filter:replies"
    with _browser() as ctx:
        if ctx is None:
            return None
        page = ctx.new_page()
        page.goto("https://x.com/search?" + urllib.parse.urlencode({"q": such, "f": "top"}), timeout=45000)
        try:
            page.wait_for_selector('[data-testid="tweetText"]', timeout=20000)
        except Exception:
            if "login" in page.url:
                raise RuntimeError("X: nicht mehr angemeldet")
            return None
        page.mouse.wheel(0, 2500)
        page.wait_for_timeout(1500)
        texte = [_sauber(t) for t in page.locator('[data-testid="tweetText"]').all_inner_texts()]
    texte = [t for t in texte if len(t) > 100]
    if not texte:
        return None
    t = rnd.choice(texte)
    tags = re.findall(r"#(\w+)", t)
    return {"titel": f"X: {t[:60]}", "text": t[:3000], "links": tags or [q], "kategorien": tags,
            "quelle": "x", "niveau": "szene"}
