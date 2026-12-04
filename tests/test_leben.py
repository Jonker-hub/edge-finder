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
    "id": "t", "name": "T", "lesen_pro_lauf": 5, "pause_s": 0, "neustart": 0.3, "zufall": 0.1,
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


class MerkmaleTest(unittest.TestCase):
    def test_merkmale_mit_falschem_modell(self):
        from edgefinder.stations.merkmale import Merkmale
        antwort = json.dumps({"form": "Sprung, dann fallend", "rolle": ["knappes Gut"], "akteure": ["Sammler horten"],
                              "zeit": ["nach Ereignis"], "zweck": "Werte tauschen", "mechanismus": "Knappheit treibt Preise"})
        with tempfile.TemporaryDirectory() as d:
            st = Store(Path(d) / "g.db")
            for t in ("Sneaker", "Sneaker", "Roblox"):
                st.add_erlebnis({"ts": 0, "alter": 30, "phase": "P", "stufe": "s", "quelle": "q", "welt": "W",
                                 "titel": t, "text": "Text", "weg": "link"})
            with mock.patch("edgefinder.llm.schluessel", return_value="x"), \
                 mock.patch("edgefinder.llm.frage", return_value=("Hier: " + antwort, {"input_tokens": 10, "output_tokens": 5})):
                r = Merkmale(st).run()
            self.assertEqual(r["erledigt"], 2, "jedes Stück nur einmal, auch wenn zweimal gelesen")
            self.assertEqual(r["offen"], 0)
            row = st.db.execute("SELECT rolle FROM merkmale WHERE titel='Roblox'").fetchone()
            self.assertEqual(json.loads(row[0]), ["knappes Gut"])
            with mock.patch("edgefinder.llm.schluessel", return_value=None):
                self.assertEqual(Merkmale(st).run()["erledigt"], 0)
            st.close()


if __name__ == "__main__":
    unittest.main()
