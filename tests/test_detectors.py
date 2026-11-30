"""Tests mit künstlichen Daten: Jeder Detektor muss einen eingebauten Effekt finden und Rauschen ignorieren."""
import math
import os
import random
import sys
import tempfile
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))

from edgefinder import detectors as D  # noqa: E402
from edgefinder.events import EventLog  # noqa: E402
from edgefinder.sources.steam import parse_price, parse_volume  # noqa: E402
from edgefinder.sources import smard, pegelonline  # noqa: E402
from edgefinder.store import Store  # noqa: E402

H = 3600
T0 = 1_790_000_000 // H * H


def series(n_h, f, noise=1.0, seed=1):
    rnd = random.Random(seed)
    return [(T0 + i * H, f(i) + rnd.gauss(0, noise)) for i in range(n_h)]


class TestBreak(unittest.TestCase):
    def test_weekly_spike_found(self):
        pts = series(60 * 24, lambda i: 100 + 20 * math.sin(2 * math.pi * i / 24))
        t, v = pts[-1]
        pts[-1] = (t, v + 60)
        r = D.detect_break(pts, seasonal="weekly")
        self.assertIsNotNone(r)
        self.assertGreater(abs(r["z"]), 4)

    def test_noise_quiet(self):
        pts = series(60 * 24, lambda i: 100 + 20 * math.sin(2 * math.pi * i / 24), seed=3)
        r = D.detect_break(pts, seasonal="weekly")
        self.assertLess(abs(r["z"]), 4)

    def test_level_drop_change(self):
        pts = series(30 * 24, lambda i: 300 if i < 30 * 24 - 24 else 300 - 2 * (i - (30 * 24 - 24)), noise=0.5)
        r = D.detect_break(pts, seasonal="none")
        self.assertLess(r["z"], -4)


class TestPairs(unittest.TestCase):
    def test_decoupling(self):
        rnd = random.Random(5)
        a, b, xa, xb = [], [], 0.0, 0.0
        for i in range(40 * 24):
            s = rnd.gauss(0, 1)
            xa += s
            xb += (s if i < 40 * 24 - 72 else -s) + rnd.gauss(0, 0.2)
            a.append((T0 + i * H, xa))
            b.append((T0 + i * H, xb))
        r = D.detect_decoupling(a, b)
        self.assertTrue(r["treffer"], r)

    def test_coupled_no_hit(self):
        rnd = random.Random(6)
        a, b, xa, xb = [], [], 0.0, 0.0
        for i in range(40 * 24):
            s = rnd.gauss(0, 1)
            xa += s
            xb += s + rnd.gauss(0, 0.2)
            a.append((T0 + i * H, xa))
            b.append((T0 + i * H, xb))
        self.assertFalse(D.detect_decoupling(a, b)["treffer"])

    def test_new_lead(self):
        rnd = random.Random(7)
        n = 40 * 24
        steps = [rnd.gauss(0, 1) for _ in range(n + 10)]
        a, b, xa, xb = [], [], 0.0, 0.0
        for i in range(n):
            xa += steps[i]
            recent = i >= n - 7 * 24
            xb += (steps[i - 5] if recent else rnd.gauss(0, 1)) + rnd.gauss(0, 0.2)
            a.append((T0 + i * H, xa))
            b.append((T0 + i * H, xb))
        r = D.detect_new_lead(a, b, max_lag_h=8)
        self.assertTrue(r["treffer"], r)
        self.assertEqual(r["vorlauf_h"], 5)

    def test_quiet_trend_no_decoupling(self):
        # beide fallen ruhig und gleichmäßig, nur Messrauschen: keine Meldung
        rnd = random.Random(8)
        n = 40 * 24
        a, b = [], []
        for i in range(n):
            base = 300 + (20 * math.sin(i / 30) if i < n - 72 else -0.5 * (i - (n - 72)))
            a.append((T0 + i * H, base + rnd.gauss(0, 0.6)))
            b.append((T0 + i * H, base + 100 + rnd.gauss(0, 0.6)))
        self.assertFalse(D.detect_decoupling(a, b)["treffer"])

    def test_slow_week_decline_found(self):
        n = 30 * 24
        pts = series(n, lambda i: 300 + 10 * math.sin(i / 50) if i < n - 7 * 24 else 300 - 0.8 * (i - (n - 7 * 24)),
                     noise=0.5, seed=9)
        r = D.detect_break(pts, seasonal="none")
        self.assertLess(r["z"], -4, r)

    def test_priority(self):
        self.assertGreater(D.priority(8, 0), D.priority(8, 5))
        self.assertGreater(D.priority(9, 0), D.priority(5, 0))


class TestParsers(unittest.TestCase):
    def test_steam(self):
        self.assertEqual(parse_price("0,16€"), 0.16)
        self.assertEqual(parse_price("1.234,50€"), 1234.5)
        self.assertEqual(parse_price("$1.23"), 1.23)
        self.assertEqual(parse_volume("69,608"), 69608)

    def test_smard(self):
        self.assertEqual(smard.parse({"series": [[1795388400000, 187.22], [1795392000000, None]]}),
                         [(1795388400, 187.22)])

    def test_pegel(self):
        r = pegelonline.parse([{"timestamp": "2026-11-29T07:00:00+01:00", "value": 162.0}])
        self.assertEqual(r[0][1], 162.0)


class TestStoreLog(unittest.TestCase):
    def test_roundtrip(self):
        with tempfile.TemporaryDirectory() as d:
            s = Store(Path(d) / "x.db")
            s.upsert_series("a", "t", "A")
            self.assertEqual(s.add_points("a", [(1, 1.0), (2, 2.0)]), 2)
            self.assertEqual(s.add_points("a", [(2, 2.0)]), 0)
            s.remember("eingang", "k", {"x": 1})
            self.assertEqual(s.recall("eingang", "k"), {"x": 1})
            log = EventLog(Path(d) / "ev")
            ev = log.emit("eingang", "ueberraschung", "rohdaten", "test")
            self.assertEqual(log.read()[0]["fall"], ev["fall"])
            s.close()


if __name__ == "__main__":
    unittest.main()
