"""Lexika über die MediaWiki-API: Klexikon (Kinderlexikon) und deutsche Wikipedia.

Liefert Text auf der passenden Stufe und die Links eines Artikels, damit der Eingang
wie ein neugieriges Kind von Artikel zu Artikel streifen kann.
"""
from __future__ import annotations

import urllib.parse

from .. import net

API = {
    "klexikon": "https://klexikon.zum.de/api.php",
    "wikipedia": "https://de.wikipedia.org/w/api.php",
    "wikibooks": "https://de.wikibooks.org/w/api.php",
    "wikiversity": "https://de.wikiversity.org/w/api.php",
    "wikipedia_en": "https://en.wikipedia.org/w/api.php",
}

# Lesestufe: welches Lexikon, wie viel Text
STUFEN = {
    "kind": {"quelle": "klexikon", "saetze": 5, "zeichen": 1500},
    "schueler": {"quelle": "klexikon", "saetze": None, "zeichen": 4000},
    "jugend": {"quelle": "wikipedia", "saetze": None, "zeichen": 3000, "nur_einleitung": True},
    "student": {"quelle": "wikipedia", "saetze": None, "zeichen": 8000},
    "erwachsen": {"quelle": "wikipedia", "saetze": None, "zeichen": 12000},
}

SKIP = ("Liste ", "Artikelübersicht", "Begriffsklärung")


def _q(quelle: str, **params) -> dict:
    params.update({"action": "query", "format": "json", "formatversion": "2"})
    return net.get_json(API[quelle] + "?" + urllib.parse.urlencode(params), timeout=30, retries=3, pause=5.0)  # bei 429: 20, 40, 60 s warten


def suche(quelle: str, begriff: str) -> str | None:
    """Bester Artikeltitel zu einem Suchbegriff."""
    d = _q(quelle, list="search", srsearch=begriff, srlimit=1, srnamespace=0)
    hits = d.get("query", {}).get("search", [])
    return hits[0]["title"] if hits else None


def zufall(quelle: str) -> str | None:
    d = _q(quelle, list="random", rnnamespace=0, rnlimit=1)
    r = d.get("query", {}).get("random", [])
    return r[0]["title"] if r else None


def lesen(stufe: str, titel: str) -> dict | None:
    """Text und Links eines Artikels auf der gegebenen Stufe. None, wenn es ihn nicht gibt."""
    s = STUFEN[stufe]
    p = {"prop": "extracts|links|categories", "titles": titel, "explaintext": 1, "redirects": 1,
         "pllimit": 200, "plnamespace": 0, "cllimit": 50, "clshow": "!hidden"}
    if s.get("saetze"):
        p["exsentences"] = s["saetze"]
    if s.get("nur_einleitung"):
        p["exintro"] = 1
    d = _q(s["quelle"], **p)
    pages = d.get("query", {}).get("pages", [])
    if not pages or pages[0].get("missing") or not pages[0].get("extract"):
        return None
    pg = pages[0]
    links = [l["title"] for l in pg.get("links", []) if len(l["title"]) >= 3 and not any(l["title"].startswith(x) or x in l["title"] for x in SKIP)]
    text = pg["extract"][: s["zeichen"]]
    # Nur Links folgen, die im gelesenen Text vorkommen (nicht Quellenangaben, Navigationsleisten)
    low = text.lower()
    im_text = [t for t in links if t.split(" (")[0].lower() in low]
    kat = [c["title"].split(":", 1)[-1] for c in pg.get("categories", [])]
    return {"titel": pg["title"], "text": text, "links": im_text if len(im_text) >= 3 else links, "quelle": s["quelle"],
            "alle_links": links[:300], "kategorien": kat}


def lesen_bei(quelle: str, begriff: str, zeichen: int = 8000) -> dict | None:
    """Freie Suche in einem MediaWiki (z. B. Wikibooks): bester Treffer, ganzer Text bis `zeichen`."""
    t = suche(quelle, begriff)
    if not t:
        return None
    d = _q(quelle, prop="extracts|links", titles=t, explaintext=1, redirects=1, pllimit=100, plnamespace=0)
    pages = d.get("query", {}).get("pages", [])
    if not pages or pages[0].get("missing") or not pages[0].get("extract"):
        return None
    pg = pages[0]
    links = [l["title"] for l in pg.get("links", []) if len(l["title"]) >= 3]
    return {"titel": pg["title"], "text": pg["extract"][:zeichen], "links": links, "quelle": quelle, "kategorien": []}


def englisch(begriff: str) -> str:
    """Deutscher Begriff → englischer Wikipedia-Titel (für englische Quellen); sonst der Begriff selbst."""
    try:
        d = _q("wikipedia", prop="langlinks", titles=begriff, lllang="en", redirects=1)
        pages = d.get("query", {}).get("pages", [])
        ll = pages[0].get("langlinks", []) if pages else []
        if ll:
            return ll[0].get("title") or begriff
    except Exception:
        pass
    return begriff
