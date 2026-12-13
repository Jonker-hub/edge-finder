"""Quellen jenseits des Lexikons, nach Wissensniveau. Alle frei, ohne Schlüssel, ohne Anmeldung.

Jede Quelle bekommt einen Suchbegriff und liefert ein Stück im selben Format wie das Lexikon:
{"titel", "text", "links" (Begriffe zum Weiterstreifen), "kategorien", "quelle", "niveau"}.
Englische Quellen bekommen den Begriff über die Sprachverknüpfung der Wikipedia auf Englisch.

Niveaus: schule · studium · forschung · szene (Meinungen) · aktuell
"""
from __future__ import annotations

import html
import random
import re
import urllib.parse
import xml.etree.ElementTree as ET

from .. import net
from . import gemeinschaften, konten, lexikon

TAG = re.compile(r"<[^>]+>")


def _sauber(t: str) -> str:
    return re.sub(r"\s+", " ", html.unescape(TAG.sub(" ", t or ""))).strip()


def _url(base: str, **p) -> str:
    return base + "?" + urllib.parse.urlencode(p)


def wikibooks(q: str, rnd: random.Random) -> dict | None:
    a = lexikon.lesen_bei("wikibooks", q)
    return a and {**a, "niveau": "schule"}


def wikiversity(q: str, rnd: random.Random) -> dict | None:
    a = lexikon.lesen_bei("wikiversity", q)
    return a and {**a, "niveau": "studium"}


def openalex(q: str, rnd: random.Random) -> dict | None:
    d = net.get_json(_url("https://api.openalex.org/works", search=lexikon.englisch(q), per_page=8,
                          filter="has_abstract:true", mailto="edge-finder@users.noreply.github.com"), retries=1)
    res = d.get("results") or []
    if not res:
        return None
    w = rnd.choice(res[:8])
    inv = w.get("abstract_inverted_index") or {}
    pos = sorted((i, wort) for wort, ii in inv.items() for i in ii)
    text = " ".join(wort for _, wort in pos)
    themen = [t.get("display_name", "") for t in (w.get("topics") or [])][:5]
    schlag = [k.get("display_name", "") for k in (w.get("keywords") or [])][:8]
    return {"titel": w.get("display_name") or w.get("title") or q, "text": text[:6000], "links": schlag + themen,
            "kategorien": themen, "quelle": "openalex", "niveau": "forschung",
            "url": w.get("doi") or w.get("id"), "jahr": w.get("publication_year")}


def arxiv(q: str, rnd: random.Random) -> dict | None:
    xml = net.get_text(_url("https://export.arxiv.org/api/query", search_query=f"all:{lexikon.englisch(q)}",
                            max_results=8, sortBy="relevance"))
    ns = {"a": "http://www.w3.org/2005/Atom"}
    es = ET.fromstring(xml).findall("a:entry", ns)
    if not es:
        return None
    e = rnd.choice(es)
    kat = [c.get("term") for c in e.findall("a:category", ns)]
    return {"titel": _sauber(e.findtext("a:title", "", ns)), "text": _sauber(e.findtext("a:summary", "", ns)),
            "links": kat, "kategorien": kat, "quelle": "arxiv", "niveau": "forschung", "url": e.findtext("a:id", "", ns)}


def hackernews(q: str, rnd: random.Random) -> dict | None:
    ende = rnd.choice(["search", "search_by_date"])  # halb nach Relevanz, halb ganz frisch
    d = net.get_json(_url(f"https://hn.algolia.com/api/v1/{ende}", query=lexikon.englisch(q), tags="comment",
                          hitsPerPage=20), retries=1)
    hits = [h for h in d.get("hits", []) if len(_sauber(h.get("comment_text", ""))) > 200]
    if not hits:
        return None
    h = rnd.choice(hits)
    story = h.get("story_title") or q
    return {"titel": f"HN-Kommentar: {story}"[:200], "text": _sauber(h["comment_text"])[:4000],
            "links": [story, q], "kategorien": [], "quelle": "hackernews", "niveau": "szene"}


SE_SEITEN = ["economics", "money", "quant", "physics", "chemistry", "biology", "history", "philosophy", "law",
             "politics", "engineering", "gaming", "music", "movies", "cooking", "travel", "datascience", "stats",
             "academia", "worldbuilding", "skeptics", "earthscience", "diy", "mechanics", "aviation"]


def stackexchange(q: str, rnd: random.Random) -> dict | None:
    seite = rnd.choice(SE_SEITEN)
    d = net.get_json(_url("https://api.stackexchange.com/2.3/search/excerpts", order="desc", sort="relevance",
                          q=lexikon.englisch(q), site=seite, pagesize=10), retries=1)
    items = [i for i in d.get("items", []) if len(_sauber(i.get("body") or i.get("excerpt", ""))) > 150]
    if not items:
        return None
    i = rnd.choice(items)
    tags = i.get("tags") or []
    return {"titel": f"{seite}.SE: {_sauber(i.get('title', q))}"[:200], "text": _sauber(i.get("body") or i.get("excerpt"))[:4000],
            "links": tags, "kategorien": [seite] + tags, "quelle": "stackexchange", "niveau": "szene"}


def lemmy(q: str, rnd: random.Random) -> dict | None:
    d = net.get_json(_url("https://lemmy.world/api/v3/search", q=lexikon.englisch(q), type_="Posts",
                          sort="TopAll", limit=15), retries=1)
    ps = [p for p in d.get("posts", []) if len((p.get("post") or {}).get("body") or "") > 150]
    if not ps:  # viele Posts sind nur Links: dann Kommentare nehmen
        d = net.get_json(_url("https://lemmy.world/api/v3/search", q=lexikon.englisch(q), type_="Comments",
                              sort="TopAll", limit=15), retries=1)
        cs = [c for c in d.get("comments", []) if len((c.get("comment") or {}).get("content") or "") > 150]
        if not cs:
            return None
        c = rnd.choice(cs)
        gem = (c.get("community") or {}).get("name", "")
        titel = (c.get("post") or {}).get("name", q)
        return {"titel": f"Lemmy-Kommentar {gem}: {titel}"[:200], "text": _sauber(c["comment"]["content"])[:4000],
                "links": [gem, titel], "kategorien": [gem], "quelle": "lemmy", "niveau": "szene"}
    p = rnd.choice(ps)
    gem = (p.get("community") or {}).get("name", "")
    return {"titel": f"Lemmy {gem}: {p['post'].get('name', q)}"[:200], "text": _sauber(p["post"]["body"])[:4000],
            "links": [gem, q], "kategorien": [gem], "quelle": "lemmy", "niveau": "szene"}


def mastodon(q: str, rnd: random.Random) -> dict | None:
    tag = re.sub(r"[^a-z0-9]", "", lexikon.englisch(q).lower())
    if not tag:
        return None
    d = net.get_json(_url(f"https://mastodon.social/api/v1/timelines/tag/{tag}", limit=20), retries=1)
    ts = [t for t in (d or []) if len(_sauber(t.get("content", ""))) > 120]
    if not ts:
        return None
    t = rnd.choice(ts)
    tags = [x.get("name", "") for x in t.get("tags", [])]
    return {"titel": f"Mastodon #{tag}: {_sauber(t['content'])[:60]}", "text": _sauber(t["content"])[:3000],
            "links": tags or [q], "kategorien": tags, "quelle": "mastodon", "niveau": "szene"}


def bluesky(q: str, rnd: random.Random) -> dict | None:
    d = net.get_json(_url("https://public.api.bsky.app/xrpc/app.bsky.feed.searchPosts", q=lexikon.englisch(q),
                          limit=25, sort="top"), retries=1)
    ps = [p for p in d.get("posts", []) if len((p.get("record") or {}).get("text", "")) > 120]
    if not ps:
        return None
    p = rnd.choice(ps)
    return {"titel": f"Bluesky: {p['record']['text'][:60]}", "text": p["record"]["text"][:3000], "links": [q],
            "kategorien": [], "quelle": "bluesky", "niveau": "szene"}


def tagesschau(q: str, rnd: random.Random) -> dict | None:
    """Aktuelle Nachrichten (deutsch, frei, ohne Schlüssel)."""
    d = net.get_json(_url("https://www.tagesschau.de/api2u/search/", searchText=q, pageSize=15), retries=1)
    rs = d.get("searchResults") or d.get("news") or [] if isinstance(d, dict) else []
    rs = [r for r in rs if r.get("title")]
    if not rs:
        return None
    r = rnd.choice(rs)
    text = ""
    if r.get("details"):  # ganzer Artikel: Textbausteine aus dem Detail-Abruf
        try:
            det = net.get_json(r["details"], retries=0)
            text = " ".join(_sauber(c.get("value", "")) for c in det.get("content", []) if c.get("type") == "text")
        except net.FetchError:
            pass
    text = text or _sauber(r.get("firstSentence") or r.get("shorttext") or r.get("teaserText") or "")
    if len(text) < 60:
        return None
    tags = [t.get("tag", "") for t in (r.get("tags") or []) if t.get("tag")]
    return {"titel": f"Nachricht: {_sauber(r.get('title', q))}"[:200], "text": text[:4000],
            "links": tags or [q], "kategorien": tags, "quelle": "tagesschau", "niveau": "aktuell"}


# Offene Discourse-Foren: Fach-Gemeinschaften, öffentlich lesbar, Suche als JSON
# v0.29: mehr Fachgebiete (Haustechnik, Natur, Krypto/Finanzen, Medizin-Statistik, Elektronik, Hardware, KI)
DISCOURSE = ["https://discuss.python.org", "https://discourse.julialang.org",
             "https://community.openstreetmap.org", "https://forums.fast.ai", "https://discourse.mozilla.org",
             "https://community.home-assistant.io", "https://forum.inaturalist.org", "https://ethresear.ch",
             "https://ethereum-magicians.org", "https://gov.uniswap.org", "https://discourse.datamethods.org",
             "https://discourse.mc-stan.org", "https://forum.arduino.cc", "https://forum.level1techs.com",
             "https://discuss.huggingface.co", "https://forum.obsidian.md", "https://discourse.nixos.org"]


def discourse(q: str, rnd: random.Random) -> dict | None:
    """Beiträge aus offenen Fachforen (Discourse)."""
    base = rnd.choice(DISCOURSE)
    d = net.get_json(_url(f"{base}/search.json", q=lexikon.englisch(q)), retries=1)
    topics = {t.get("id"): t.get("title", "") for t in (d.get("topics") or [])}
    ps = [p for p in (d.get("posts") or []) if len(_sauber(p.get("blurb", ""))) > 120]
    if not ps:
        return None
    p = rnd.choice(ps)
    forum = base.split("//")[1]
    titel = topics.get(p.get("topic_id"), q)
    return {"titel": f"Forum {forum}: {titel}"[:200], "text": _sauber(p["blurb"])[:3000],
            "links": [titel, q], "kategorien": [forum], "quelle": "discourse", "niveau": "szene"}


QUELLEN = {"wikibooks": wikibooks, "wikiversity": wikiversity, "openalex": openalex, "arxiv": arxiv,
           "hackernews": hackernews, "stackexchange": stackexchange, "lemmy": lemmy, "mastodon": mastodon,
           "bluesky": bluesky, "tagesschau": tagesschau, "discourse": discourse,
           "reddit": konten.reddit, "x": konten.x, **gemeinschaften.QUELLEN}

# Anteil je Lesestufe (Rest: Klexikon bzw. Wikipedia). Im Charakter überschreibbar („quellenmix“).
MIX = {
    "kind": {},
    "schueler": {"wikibooks": 0.10},
    "jugend": {"wikibooks": 0.10, "hackernews": 0.05, "lemmy": 0.05, "tagesschau": 0.04, "4chan": 0.03},
    "student": {"wikibooks": 0.08, "wikiversity": 0.05, "openalex": 0.08, "arxiv": 0.04, "stackexchange": 0.06,
                "hackernews": 0.05, "lemmy": 0.05, "tagesschau": 0.04, "discourse": 0.05, "reddit": 0.04, "x": 0.02,
                "4chan": 0.03, "4chan-archiv": 0.02, "pubmed": 0.03},
    # Bluesky seit 10.12. aus dem Mix: öffentliche Suche antwortet mit 403
    # v0.29: 4chan (live + Archiv vor 2022), PubMed, mehr Fachforen; OpenAlex und HN etwas weniger
    "erwachsen": {"openalex": 0.08, "arxiv": 0.05, "stackexchange": 0.07, "hackernews": 0.07, "lemmy": 0.07,
                  "mastodon": 0.04, "wikibooks": 0.03, "wikiversity": 0.02, "tagesschau": 0.06,
                  "discourse": 0.07, "reddit": 0.05, "x": 0.03, "4chan": 0.05, "4chan-archiv": 0.04, "pubmed": 0.05},
}


def waehle(stufe: str, rnd: random.Random, mix: dict | None = None) -> str | None:
    m = (mix or {}).get(stufe, MIX.get(stufe, {}))
    r = rnd.random()
    for name, p in m.items():
        r -= p
        if r < 0:
            return name
    return None  # Lexikon
