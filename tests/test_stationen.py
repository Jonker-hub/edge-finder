"""Gegenprüfen, Datentest, Gehirntypen und Messbuch ohne Internet und ohne Claude (Antworten gestellt)."""
import json
import random
import sys
import tempfile
import unittest
from pathlib import Path
from unittest import mock

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))

from edgefinder.events import EventLog  # noqa: E402
from edgefinder.store import Store  # noqa: E402

ANKLAGE_GUT = {"gegenbeweise": ["wenig Daten"], "gegenthesen": [
    {"these": "Saisonalität erklärt beides", "schlaegt_an": "teilweise", "warum": "prüfbar"},
    {"these": "Zufall", "schlaegt_an": "nein", "warum": "Mechanismus da"}],
    "merkmale": [{"merkmal": "Knappheit", "gegenstueck": "Drop", "zentral": True, "haelt": True}],
    "zusatzannahmen": ["Käufer reagieren schnell"], "verteidigung": "klarer Mechanismus",
    "pruefpunkte": ["Seitenaufrufe Sneaker vs. Roblox"]}


def antworten(anklage, richter):
    def f(system, text, modell, **k):
        return json.dumps(anklage if "Ankläger" in system else richter)
    return f


class Basis(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.st = Store(Path(self.tmp.name) / "g.db")
        self.log = EventLog(Path(self.tmp.name) / "ev")
        from edgefinder.stations.gegenpruefen import SCHEMA
        self.st.db.executescript(SCHEMA)
        for welt, titel in (("Spiele", "Roblox"), ("Mode", "Sneaker"), ("Wetter", "Regen")):
            self.st.add_erlebnis({"ts": 0, "alter": 30, "phase": "P", "stufe": "s", "quelle": "q", "welt": welt,
                                  "titel": titel, "text": f"{titel} ist ein langer Text. " * 30, "weg": "link"})

    def gedanke(self, urteil="treffer"):
        ant = {"verbindung": "Knappheit nach Drop", "uebertragung": "Sneaker wie Roblox", "dagegen": "andere Käufer"}
        self.st.db.execute("INSERT INTO gedanken(ts, alter_j, anker, partner, welt_a, welt_b, wie, absatz_a, absatz_b, "
                           "urteil, antwort) VALUES(0,30,'Roblox','Sneaker','Spiele','Mode','zufall','a','b',?,?)",
                           (urteil, json.dumps(ant)))
        self.st.db.commit()

    def tearDown(self):
        self.st.close()
        self.tmp.cleanup()


class GegenpruefenTest(Basis):
    def lauf(self, anklage, richter, cfg=None, n=1):
        from edgefinder.stations.gegenpruefen import Gegenpruefen
        c = {"gegenpruefen": {"fang": 0, **(cfg or {})}}
        with mock.patch("edgefinder.llm.frage", side_effect=antworten(anklage, richter)):
            return Gegenpruefen(self.st, self.log, c, random.Random(1)).run(n)

    def test_passt_geht_zum_datentest(self):
        self.gedanke()
        r = self.lauf(ANKLAGE_GUT, {"urteil": "passt", "wahrscheinlichkeit": 0.7, "begruendung": "trägt"})
        self.assertEqual(r[0]["urteil"], "passt")
        punkte = json.loads(self.st.db.execute("SELECT pruefpunkte FROM pruefungen").fetchone()[0])
        self.assertIn("Saisonalität erklärt beides", punkte, "teilweise anschlagende Gegenthese wird Prüfpunkt")
        self.assertIn("datentest", [e["nach"] for e in self.log.read()])
        self.assertEqual(self.lauf(ANKLAGE_GUT, {})[0:1], [], "jeder Gedanke nur einmal")

    def test_abbruchregel_schlaegt_richter(self):
        self.gedanke()
        schlecht = {**ANKLAGE_GUT, "zusatzannahmen": ["a", "b", "c"]}
        r = self.lauf(schlecht, {"urteil": "passt", "wahrscheinlichkeit": 0.9})
        self.assertEqual(r[0]["urteil"], "passt_nicht")
        self.assertIn("Zusatzannahmen", r[0]["abbruch"])
        ohne = {**ANKLAGE_GUT, "merkmale": [{"merkmal": "Kern", "gegenstueck": "", "zentral": True}]}
        from edgefinder.stations.gegenpruefen import Gegenpruefen
        self.assertIn("ohne Gegenstück", Gegenpruefen.abbruch(ohne, 2))

    def test_fangpaar_und_quote(self):
        r = self.lauf(ANKLAGE_GUT, {"urteil": "passt", "wahrscheinlichkeit": 0.8}, {"fang": 1.0})
        self.assertTrue(r[0]["fang"])
        q = self.st.recall("gegenpruefen", "quoten")
        self.assertEqual((q["fang"], q["fang_ja"]), (1, 1), "angenommenes Fangpaar wird gezählt")

    def test_budget_topf(self):
        for _ in range(3):
            self.gedanke("ahnung")
        r = self.lauf(ANKLAGE_GUT, {"urteil": "teilweise", "wahrscheinlichkeit": 0.4}, {"claude_pro_tag": 1}, n=3)
        self.assertIn("Tagesbudget", r[-1]["status"])


class DatentestTest(Basis):
    def test_vermutung_dann_daten(self):
        from edgefinder.stations.datentest import Datentest
        from edgefinder.stations import vorlauftest
        self.gedanke()
        self.st.db.execute("INSERT INTO pruefungen(ts, gedanke, fang, urteil, richter, anklage, pruefpunkte) "
                           "VALUES(0,1,0,'passt','{}','{}','[]')")
        rnd = random.Random(3)
        x = [rnd.gauss(0, 1) for _ in range(300)]
        y = [0.0] + [0.9 * x[i - 1] + rnd.gauss(0, 0.3) for i in range(1, 300)]
        ex, ey = [10.0], [10.0]
        for a, b in zip(x, y):
            ex.append(ex[-1] * (1 + 0.05 * a))
            ey.append(ey[-1] * (1 + 0.05 * b))
        reihen = {"A": dict(enumerate(ex)), "B": dict(enumerate(ey))}
        plan = {"pruefbar": True, "vermutung": "A läuft B einen Tag voraus", "fuehrend": {"quelle": "wiki", "id": "A"},
                "folgend": {"quelle": "wiki", "id": "B"}, "richtung": "+", "takt": "tag", "versatz": 1}
        with mock.patch("edgefinder.llm.frage", return_value=json.dumps(plan)), \
                mock.patch.object(Datentest, "daten", lambda self, s, t: reihen[s["id"]]), \
                mock.patch.object(Datentest, "reihen", staticmethod(lambda: {})):
            r = Datentest(self.st, self.log, {}, random.Random(1)).run()
        self.assertEqual(r[0]["ergebnis"], "bestanden", r[0])
        self.assertIsNotNone(self.st.db.execute("SELECT vorhersage FROM datentests").fetchone()[0])
        dx, dy = vorlauftest.aenderungen({0: 1, 1: 2, 3: 4}, {0: 1, 1: 2, 3: 4})
        self.assertEqual(len(dx), 1, "Lücken im Takt zählen nicht als Änderung")

    def test_zufall_faellt_durch(self):
        from edgefinder.stations import vorlauftest
        rnd = random.Random(5)
        r = vorlauftest.pruefen([rnd.gauss(0, 1) for _ in range(300)], [rnd.gauss(0, 1) for _ in range(300)], 2, 1, rnd)
        self.assertEqual(r["ergebnis"], "durchgefallen")
        self.assertEqual(vorlauftest.pruefen([0.1] * 20, [0.1] * 20, 1, 1, rnd)["ergebnis"], "zu_wenig_daten")


class GehirntypenTest(unittest.TestCase):
    def test_typen_erben_lebenslauf_und_unterscheiden_sich(self):
        from edgefinder import gehirne
        gs = {g.id: g.charakter for g in gehirne.alle() if g.charakter}
        typen = [k for k in gs if k.startswith("typ-")]
        self.assertEqual(len(typen), 6, "fünf Typen + Kette")
        for k in typen:
            self.assertEqual(gs[k]["phasen"], gs["test-1-runde-1"]["phasen"], "gleicher Lebenslauf")
            self.assertEqual(gs[k]["start_von"], "test-1-runde-1")
            self.assertEqual(gs[k]["arbeitsraum"]["claude_pro_tag"], 40, "gleiches Budget für alle Typen")
        self.assertGreater(gs["typ-5-ads"]["zufall"], gs["typ-1-normal"]["zufall"], "ADS streut im Eingang")
        self.assertGreater(gs["typ-2-asperger"]["vertiefung"]["chance"], gs["typ-1-normal"]["vertiefung"]["chance"])
        self.assertEqual(gs["typ-1-normal"]["vertiefung"]["laenge"], [10, 40], "tief zusammengeführt")

    def test_anlegen_als_kopie(self):
        from edgefinder import gehirne
        with tempfile.TemporaryDirectory() as d:
            src = Store(Path(d) / "a" / "gehirn.db")
            src.db.execute("CREATE TABLE gedanken(nr INTEGER)")
            src.add_erlebnis({"ts": 0, "alter": 1, "phase": "P", "stufe": "s", "quelle": "q", "welt": "W",
                              "titel": "T", "text": "x", "weg": "link"})
            src.remember("arbeitsraum", "claude_heute", {"tag": "x", "n": 5})
            src.close()
            a = gehirne.Gehirn("a", "A", Path(d) / "a" / "gehirn.db", Path(d) / "a" / "ev", {})
            b = gehirne.Gehirn("b", "B", Path(d) / "b" / "gehirn.db", Path(d) / "b" / "ev", {"start_von": "a"})
            with mock.patch.object(gehirne, "hole", lambda gid: a):
                self.assertTrue(gehirne.anlegen(b))
                self.assertFalse(gehirne.anlegen(b), "nur einmal")
            st = Store(b.db)
            self.assertEqual(st.erlebnis_stats()["erlebnisse"], 1, "Gedächtnis kopiert")
            self.assertIsNone(st.recall("arbeitsraum", "claude_heute"), "Budget neu")
            self.assertEqual(st.recall("gehirn", "geboren")["von"], "a")
            from edgefinder import messbuch
            m = messbuch.messen(b.db)
            self.assertEqual(m["kaskade"], [0, 0, 0, 0])
            st.close()


class GemeinschaftenTest(unittest.TestCase):
    def test_4chan_faden_gesaeubert_nur_fachboards(self):
        from edgefinder.sources import gemeinschaften as g
        self.assertNotIn("pol", g.BOARDS)
        self.assertNotIn("b", g.BOARDS)
        katalog = [{"threads": [{"no": 7, "sub": "Inventory cycles", "com": "Why do <b>inventories</b> swing?", "replies": 9}]}]
        faden = {"posts": [{"com": "Why do inventories swing?<br>&gt;&gt;123 because"},
                           {"com": "&gt;&gt;7<br>" + "Retailers overorder after a shortage and then cut orders hard. " * 3}]}
        with mock.patch.object(g, "_takt", lambda *a: None), \
                mock.patch.object(g.lexikon, "englisch", lambda q: "inventory"), \
                mock.patch("edgefinder.net.get_json", side_effect=[katalog, faden]):
            a = g.viererchan("Lager", random.Random(1))
        self.assertEqual(a["faden"], "passend")
        self.assertNotIn(">>", a["text"])
        self.assertIn("Retailers overorder", a["text"])
        from edgefinder.sources import vielfalt
        for q in ("4chan", "4chan-archiv", "pubmed"):
            self.assertIn(q, vielfalt.QUELLEN)
        self.assertLess(sum(vielfalt.MIX["erwachsen"].values()), 1.0)


if __name__ == "__main__":
    unittest.main()
