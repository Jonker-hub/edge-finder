"""Offene Gemeinschaften mit echten Menschen, ohne Schlüssel und ohne Anmeldung (v0.29, Wunsch Jonah 13.12.).

- 4chan (live): offizielle Lese-API a.4cdn.org, nur inhaltliche, jugendfreie Boards; höchstens 1 Anfrage/s über
  alle Prozesse (Sperrdatei). Faden passend zum Begriff, sonst ein lebhafter Faden des Boards.
- 4chan-Archiv vor KI (bis Ende 2021): Desuarchive (FoolFuuka-JSON-API), Suche nach dem Begriff.
- PubMed: Abstracts aus der Medizin- und Biologieforschung (NCBI E-Utilities, frei).
Alle liefern dasselbe Format wie vielfalt.py. Was nicht frei ging, steht in docs/05-datenquellen.md.
"""
from __future__ import annotations

import fcntl
import html
import json
import random
import re
import time
import urllib.parse

from .. import config, net
from . import lexikon

# Jugendfreie Fach-Boards (kein /pol/, /b/, keine NSFW-Boards)
BOARDS = ["sci", "his", "biz", "diy", "lit", "g", "out", "ck", "tg", "sp", "trv", "fit", "adv", "wsr", "n", "o",
          "k", "p", "vr", "mu", "tv", "news"]
ARCHIV_BOARDS = ["g", "his", "fit", "k", "tv", "co", "vr"]  # bei Desuarchive vorhanden
ZITAT = re.compile(r">>\d+")


def _sauber(t: str) -> str:
    t = re.sub(r"<br\s*/?>", "\n", t or "")
    t = html.unescape(re.sub(r"<[^>]+>", " ", t))
    t = ZITAT.sub(" ", t)
    return re.sub(r"[ \t]+", " ", re.sub(r"\n\s*\n+", "\n", t)).strip()


def _takt(name: str, abstand: float) -> None:
    """Höchstens eine Anfrage je `abstand` Sekunden, auch über mehrere Gehirn-Prozesse hinweg."""
    p = config.DATA_DIR / f".takt-{name}"
    with open(p, "a+") as f:
        fcntl.flock(f, fcntl.LOCK_EX)
        f.seek(0)
        try:
            letzte = float(f.read() or 0)
        except ValueError:
            letzte = 0.0
        warte = letzte + abstand - time.time()
        if warte > 0:
            time.sleep(warte)
        f.seek(0)
        f.truncate()
        f.write(str(time.time()))


def _passt(text: str, woerter: list[str]) -> int:
    t = text.lower()
    return sum(1 for w in woerter if w in t)


def viererchan(q: str, rnd: random.Random) -> dict | None:
    board = rnd.choice(BOARDS)
    _takt("4chan", 1.1)
    seiten = net.get_json(f"https://a.4cdn.org/{board}/catalog.json", retries=1)
    faeden = [t for s in seiten for t in s.get("threads", []) if not t.get("sticky")]
    woerter = [w.lower() for w in re.findall(r"\w{4,}", lexikon.englisch(q))]
    treffer = [t for t in faeden if _passt((t.get("sub") or "") + " " + (t.get("com") or ""), woerter)]
    if treffer:
        faden, wie = rnd.choice(treffer), "passend"
    else:
        lebhaft = sorted(faeden, key=lambda t: -t.get("replies", 0))[:15]
        if not lebhaft:
            return None
        faden, wie = rnd.choice(lebhaft), "lebhaft"
    _takt("4chan", 1.1)
    posts = net.get_json(f"https://a.4cdn.org/{board}/thread/{faden['no']}.json", retries=1).get("posts", [])
    texte = [_sauber(p.get("com", "")) for p in posts]
    texte = [texte[0]] + [t for t in texte[1:] if len(t) > 80][:10] if texte else []
    text = "\n\n".join(t for t in texte if t)
    if len(text) < 200:
        return None
    titel = _sauber(faden.get("sub") or "") or texte[0][:60]
    return {"titel": f"4chan /{board}/: {titel}"[:200], "text": text[:5000], "links": [board, q],
            "kategorien": [f"/{board}/"], "quelle": "4chan", "niveau": "szene", "faden": wie}


def chanarchiv(q: str, rnd: random.Random) -> dict | None:
    """4chan vor der KI-Zeit (bis 31.12.2021) aus Desuarchive."""
    board = rnd.choice(ARCHIV_BOARDS)
    _takt("desuarchive", 2.0)
    url = "https://desuarchive.org/_/api/chan/search/?" + urllib.parse.urlencode(
        {"boards": board, "text": lexikon.englisch(q), "end": "2021-12-31"})
    d = net.get_json(url, retries=1)
    posts = (d.get("0") or {}).get("posts") or [] if isinstance(d, dict) else []
    posts = [p for p in posts if len(_sauber(p.get("comment") or "")) > 150]
    if not posts:
        return None
    p = rnd.choice(posts)
    gleich = [x for x in posts if x.get("thread_num") == p.get("thread_num")][:4]
    text = "\n\n".join(_sauber(x.get("comment") or "") for x in gleich)
    jahr = time.strftime("%Y", time.gmtime(int(p.get("timestamp") or 0)))
    return {"titel": f"4chan-Archiv /{board}/ {jahr}: {_sauber(p.get('title') or '') or text[:60]}"[:200],
            "text": text[:5000], "links": [board, q], "kategorien": [f"/{board}/", jahr], "quelle": "4chan-archiv",
            "niveau": "szene", "jahr": jahr}


def pubmed(q: str, rnd: random.Random) -> dict | None:
    base = "https://eutils.ncbi.nlm.nih.gov/entrez/eutils/"
    _takt("ncbi", 0.4)  # frei bis 3 Anfragen/s
    ids = net.get_json(base + "esearch.fcgi?" + urllib.parse.urlencode(
        {"db": "pubmed", "term": lexikon.englisch(q) + " AND hasabstract", "retmode": "json", "retmax": 10,
         "sort": rnd.choice(["relevance", "pub_date"])}), retries=1).get("esearchresult", {}).get("idlist", [])
    if not ids:
        return None
    _takt("ncbi", 0.4)
    roh = net.get_text(base + "efetch.fcgi?" + urllib.parse.urlencode(
        {"db": "pubmed", "id": rnd.choice(ids), "rettype": "abstract", "retmode": "text"}))
    bloecke = [b.strip() for b in re.split(r"\n\s*\n", roh) if b.strip()]
    if len(bloecke) < 4:
        return None
    titel = re.sub(r"\s+", " ", bloecke[1])
    abstract = max(bloecke[2:], key=len)
    if len(abstract) < 300:
        return None
    return {"titel": f"PubMed: {titel}"[:200], "text": re.sub(r"\s+", " ", abstract)[:5000], "links": [q],
            "kategorien": [re.sub(r"\s+", " ", bloecke[0])[:80]], "quelle": "pubmed", "niveau": "forschung"}


QUELLEN = {"4chan": viererchan, "4chan-archiv": chanarchiv, "pubmed": pubmed}

if __name__ == "__main__":  # Probe: python3 -m edgefinder.sources.gemeinschaften Lagerhaltung
    import sys
    r = random.Random()
    for name, f in QUELLEN.items():
        a = f(sys.argv[1] if len(sys.argv) > 1 else "Inflation", r)
        print(name, json.dumps({k: (v[:300] if isinstance(v, str) else v) for k, v in (a or {}).items()}, ensure_ascii=False))
