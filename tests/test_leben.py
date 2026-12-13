"""Eingang mit Lebenslauf ohne Internet: Lexikon-API wird durch Antworten im echten MediaWiki-Format ersetzt."""
import json
import random
import sys
import tempfile
import unittest
import urllib.parse
from pathlib import Path
from unittest import mock

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))

from edgefinder.events import EventLog  # noqa: E402
from edgefinder.stations.eingang_leben import EingangLeben  # noqa: E402
from edgefinder.store import Store  # noqa: E402

WORDS = ["Pflanzen", "Käfer", "Mineral", "Baum", "Wald", "Geld", "Chemie", "Atom", "Börse", "Zucker", "Handel", "Wetter"]
CALLS = []


def fake(url, **_):
    q = dict(urllib.parse.parse_qsl(urllib.parse.urlsplit(url).query))
    CALLS.append((url.split("?")[0], q))
    if q.get("list") == "search":
        return {"query": {"search": [{"title": q["srsearch"].capitalize()}]}}
    if q.get("list") == "random":
        return {"query": {"random": [{"id": 1, "ns": 0, "title": "Zufallsartikel"}]}}
    t = q["titles"]
    if t == "Fehlt":
        return {"query": {"pages": [{"title": t, "missing": True}]}}
    rnd = random.Random(t)
    links = [{"ns": 0, "title": w} for w in rnd.sample(WORDS, 4)] + [{"ns": 0, "title": "Liste der Dinge"}]
    text = f"{t} ist ein Ding. " * (40 if "wikipedia" in url else 10)
    if "exsentences" in q:
        text = " ".join(text.split(". ")[: int(q["exsentences"])])
    return {"query": {"pages": [{"pageid": 1, "ns": 0, "title": t, "extract": text, "links": links}]}}


CHAR = {
    "id": "t", "name": "T", "lesen_pro_lauf": 5,
    # nur Lexikon: der Phasen-Test soll nicht vom Zufall im Quellenmix abhängen (eigener Test unten)
    "quellenmix": {"kind": {}, "schueler": {}, "jugend": {}, "student": {}, "erwachsen": {}}, "pause_s": 0, "neustart": 0.3, "zufall": 0.1,
    "phasen": [
        {"name": "Kindheit", "alter": [6, 10], "stufe": "kind", "artikel": 8, "interessen": {"Pflanzen": 2, "Käfer": 1}},
        {"name": "Jugend", "alter": [14, 18], "stufe": "jugend", "artikel": 8, "interessen": {"Chemie": 1}},
        {"name": "Erwachsen", "alter": [25, 35], "stufe": "erwachsen", "artikel": 8, "interessen": {"Börse": 1}},
    ],
}


class LebenTest(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        d = Path(self.tmp.name)
        self.store, self.log = Store(d / "g.db"), EventLog(d / "ev")

    def tearDown(self):
        self.store.close()
        self.tmp.cleanup()

    def lauf(self, n, seed=1):
        with mock.patch("edgefinder.net.get_json", side_effect=fake):
            return EingangLeben(self.store, self.log, CHAR, random.Random(seed)).run(n)

    def test_waechst_durch_alle_phasen(self):
        for i in range(6):
            self.lauf(5, seed=i)
        st = self.store.erlebnis_stats()
        self.assertEqual(st["erlebnisse"], 30)
        rows = list(self.store.db.execute("SELECT phase, quelle, alter_j, weg, length(text) FROM erlebnisse ORDER BY nr"))
        self.assertEqual(rows[0][0], "Kindheit")
        self.assertEqual(rows[0][1], "klexikon")
        self.assertEqual(rows[-1][0], "Erwachsen")
        self.assertEqual(rows[-1][1], "wikipedia")
        ages = [r[2] for r in rows]
        self.assertEqual(ages, sorted(ages), "Alter darf nie sinken")
        self.assertTrue({r[3] for r in rows} >= {"interesse", "link"}, "streift über Links weiter")
        kind = max(r[4] for r in rows if r[0] == "Kindheit")
        erw = max(r[4] for r in rows if r[0] == "Erwachsen")
        self.assertLess(kind, erw, "Kinderstufe liest weniger Text")

    def test_zustand_ueberlebt_laeufe(self):
        self.lauf(3)
        z = self.store.recall("eingang", "leben")
        self.assertEqual(z["gelesen"], 3)
        self.lauf(3, seed=2)
        self.assertEqual(self.store.erlebnis_stats()["erlebnisse"], 6)

    def test_links_ohne_listen_und_ereignisse(self):
        self.lauf(5)
        for (links,) in self.store.db.execute("SELECT links FROM erlebnisse"):
            self.assertFalse(any(l.startswith("Liste") for l in json.loads(links)))
        evs = [e for e in self.log.read() if e["art"] == "erlebnis"]
        self.assertEqual(len(evs), 5)
        self.assertEqual(evs[0]["von"], "eingang")
        self.assertEqual(evs[0]["nach"], "gedaechtnis")

    def test_netzfehler_bricht_sauber_ab(self):
        from edgefinder.net import FetchError
        with mock.patch("edgefinder.net.get_json", side_effect=FetchError("weg")):
            s = EingangLeben(self.store, self.log, CHAR, random.Random(1)).run(5)
        self.assertEqual(s["gelesen"], [])
        self.assertEqual(len(s["fehler"]), 3)


class VertiefungTest(LebenTest):
    def test_tunnel_und_spezialinteresse(self):
        c = {**CHAR, "neustart": 0.9, "zufall": 0.0, "vertiefung": {"chance": 1.0, "chance_wiederkehr": 0, "laenge": [4, 4]}}
        with mock.patch("edgefinder.net.get_json", side_effect=fake):
            EingangLeben(self.store, self.log, c, random.Random(3)).run(6)
        wege = [r[0] for r in self.store.db.execute("SELECT weg FROM erlebnisse ORDER BY nr")]
        self.assertEqual(wege[1:5], ["vertiefung"] * 4, "im Tunnel kein Neustart trotz hoher Neustart-Chance")
        z = self.store.recall("eingang", "leben")
        self.assertTrue(z["spezial"], "nach dem Tunnel bleibt ein Spezialinteresse")
        arten = [e["art"] for e in self.log.read()]
        self.assertIn("vertiefung_start", arten)
        self.assertIn("vertiefung_ende", arten)


class UeberraschungTest(unittest.TestCase):
    def test_fremd_und_neu_in_lebensreihenfolge(self):
        from edgefinder.stations.ueberraschung_text import UeberraschungText, begriffe
        self.assertNotIn("Häufig", begriffe("Häufig wächst der Baum. Das ist häufig so.", {"häufig"}))
        with tempfile.TemporaryDirectory() as d:
            st, lg = Store(Path(d) / "g.db"), EventLog(Path(d) / "ev")
            def add(welt, text):
                st.add_erlebnis({"ts": 0, "alter": 6, "phase": "K", "stufe": "kind", "quelle": "q", "welt": welt,
                                 "titel": welt, "text": text, "weg": "link"})
            for i in range(6):
                add("Botanik", f"Die Pflanze braucht Wasser und Licht. Blatt Wurzel Stamm{i}.")
            for i in range(5):
                add("Börse", f"Der Markt kennt Arbitrage und Preis{i}.")
            for w in ("Geld", "Kunst", "Musik", "Film", "Sport", "Wetter", "Auto"):
                add(w, f"Hier gibt es {w}thema und Zeug.")
            add("Botanik", "Die Pflanze und die Arbitrage am Markt.")
            r = UeberraschungText(st, lg).run()
            self.assertEqual(r["geprueft"], 19)
            last = st.db.execute("SELECT woerter FROM ueberraschungen WHERE art='fremd' ORDER BY nr DESC LIMIT 1").fetchone()[0]
            self.assertIn("Arbitrage", json.loads(last)["woerter"])
            first = st.db.execute("SELECT staerke FROM ueberraschungen WHERE art='neu' ORDER BY nr LIMIT 1").fetchone()[0]
            self.assertEqual(first, 1.0)  # das allererste Erlebnis ist komplett neu
            self.assertEqual(UeberraschungText(st, lg).run()["geprueft"], 0)  # nichts doppelt
            st.close()


class GedaechtnisTest(unittest.TestCase):
    def test_aktivierung_und_abruf(self):
        from edgefinder.stations.gedaechtnis import Gedaechtnis
        with tempfile.TemporaryDirectory() as d:
            st = Store(Path(d) / "g.db")
            def add(alter, titel, text):
                st.add_erlebnis({"ts": 0, "alter": alter, "phase": "P", "stufe": "s", "quelle": "q", "welt": "W",
                                 "titel": titel, "text": text, "weg": "link"})
            add(6, "Pflanzen", "Die Pflanze braucht Wasser.")
            add(31, "Börse", "An der Börse bilden sich Preise aus Nachfrage.")
            add(31, "Kaffee", "Kaffee hat Preise.")
            g = Gedaechtnis(st, rnd=random.Random(1))
            self.assertGreater(g.aktivierung("Kaffee"), g.aktivierung("Pflanzen"), "Frisches leuchtet stärker")
            add(31, "Pflanzen", "Die Pflanze braucht Wasser.")
            g2 = Gedaechtnis(st)
            self.assertGreater(g2.aktivierung("Pflanzen"), g.aktivierung("Pflanzen"), "erneutes Lesen stärkt")
            r = g2.abruf(["Preise", "Nachfrage"], rauschen=False)
            self.assertEqual(r[0]["titel"], "Börse", "zwei passende Hinweise schlagen einen")
            self.assertEqual(g2.run()["stuecke"], 3)
            st.close()


class ArbeitsraumTest(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.st = Store(Path(self.tmp.name) / "g.db")
        def add(welt, titel, text):
            self.st.add_erlebnis({"ts": 0, "alter": 30, "phase": "P", "stufe": "s", "quelle": "q", "welt": welt,
                                  "titel": titel, "text": text, "weg": "link"})
        add("Spiele", "Roblox", "Seltene Gegenstände steigen nach einem Drop im Preis, Sammler horten die Knappheit "
            "und der Preis fällt danach langsam, weil Händler verkaufen. " * 2)
        add("Mode", "Sneaker", "Nach einem Drop horten Sammler die Schuhe, die Knappheit treibt den Preis, "
            "danach fallen die Preise langsam. " * 2)
        add("Wetter", "Regen", "Regen fällt aus Wolken. Das Wasser sammelt sich in Flüssen und Seen. " * 3)

    def tearDown(self):
        self.st.close()
        self.tmp.cleanup()

    def test_takt_mit_claude_treffer_wird_gedanke(self):
        from edgefinder.stations.arbeitsraum import Arbeitsraum, absaetze
        self.assertEqual(len(absaetze("kurz\n" + "x" * 200)), 1)
        antwort = json.dumps({"urteil": "treffer", "verbindung": "Beide: Knappheit nach Drop", "entsprechungen": [],
                              "uebertragung": "Sneaker-Preise nach Roblox-Muster", "dagegen": "andere Käufer", "pruefbar": ""})
        lg = EventLog(Path(self.tmp.name) / "ev")
        with mock.patch("edgefinder.llm.frage", return_value=antwort):
            r = Arbeitsraum(self.st, lg, {"arbeitsraum": {"claude_pro_tag": 1}}, random.Random(2)).run(3)
        ok = [x for x in r if x.get("status") == "ok"]
        self.assertEqual(len(ok), 1, "Tagesbudget 1: nur ein Claude-Aufruf")
        self.assertIn("Tagesbudget", r[1]["status"])
        self.assertNotEqual(ok[0]["welt_a"], ok[0]["welt_b"], "nur Paare aus verschiedenen Welten")
        n = self.st.db.execute("SELECT COUNT(*) FROM erlebnisse WHERE weg='gedanke'").fetchone()[0]
        self.assertEqual(n, 1, "Treffer wird selbst ein Stück im Gedächtnis")
        self.assertIn("treffer", [e["art"] for e in lg.read()])

    def test_welten_nach_inhalt(self):
        from edgefinder.stations.arbeitsraum import Arbeitsraum
        def add(welt, titel, links, kat=()):
            self.st.add_erlebnis({"ts": 0, "alter": 30, "phase": "P", "stufe": "s", "quelle": "q", "welt": welt,
                                  "titel": titel, "text": "Ein Text über " + titel + ". " * 30, "weg": "link",
                                  "links": list(links), "kategorien": list(kat)})
        add("Europa", "Glarner Alpen", ["Andermatt", "Disentis", "Alpen"])
        add("zufall", "Gotthardpass", ["Andermatt", "Disentis", "Pass"])
        add("KI", "Expertensystem", ["Computer"], ["Informatik"])
        add("Handel", "Seidenstraße", ["China"], ["Handelsweg"])
        add("Börse", "Aktie", ["Seidenstraße"])
        a = Arbeitsraum(self.st, None, {}, random.Random(1))
        self.assertTrue(a.nah("Glarner Alpen", "Gotthardpass"), "teilen seltene Ortslinks")
        self.assertTrue(a.nah("Aktie", "Seidenstraße"), "direkter Link")
        self.assertFalse(a.nah("Expertensystem", "Seidenstraße"))

    def test_ohne_claude_kein_absturz(self):
        from edgefinder.stations.arbeitsraum import Arbeitsraum
        from edgefinder import llm
        with mock.patch("edgefinder.llm.frage", side_effect=llm.LLMError("nicht angemeldet")):
            r = Arbeitsraum(self.st, None, {}, random.Random(1)).run(2)
        self.assertTrue(all("nicht erreichbar" in x["status"] for x in r))


class VielfaltTest(LebenTest):
    def test_andere_quellen_und_fallback(self):
        from edgefinder.sources import vielfalt
        c = {**CHAR, "quellenmix": {"kind": {"openalex": 0.5, "hackernews": 0.5}}}
        oa = {"results": [{"display_name": "Scarcity and prices", "abstract_inverted_index": {"Scarcity": [0], "drives": [1], "prices": [2]},
                           "topics": [{"display_name": "Market Microstructure"}], "keywords": [{"display_name": "scarcity"}]}]}
        def f(url, **k):
            if "openalex" in url:
                return oa
            if "algolia" in url:
                raise vielfalt.net.FetchError("403")
            return fake(url)
        with mock.patch("edgefinder.net.get_json", side_effect=f):
            EingangLeben(self.store, self.log, c, random.Random(4)).run(12)
        qs = {r[0] for r in self.store.db.execute("SELECT quelle FROM erlebnisse")}
        self.assertIn("openalex", qs)
        self.assertIn("klexikon", qs, "bei Fehlern und sonst: Lexikon")
        st = self.store.recall("eingang", "quellen")
        self.assertGreater(st["hackernews"]["fehler"], 0)
        txt = self.store.db.execute("SELECT text FROM erlebnisse WHERE quelle='openalex'").fetchone()[0]
        self.assertEqual(txt, "Scarcity drives prices", "Zusammenfassung aus OpenAlex-Index zurückgebaut")


if __name__ == "__main__":
    unittest.main()
