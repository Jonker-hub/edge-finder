"""Ende-zu-Ende ohne Internet: Netz wird durch künstliche API-Antworten im echten Format ersetzt."""
import math
import random
import sys
import tempfile
import unittest
from datetime import datetime, timezone
from pathlib import Path
from unittest import mock

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))

H = 3600
NOW = int(datetime(2026, 11, 30, 12, tzinfo=timezone.utc).timestamp()) // H * H
WEEK = 7 * 24 * H


def fake_get_json(url, **_):
    rnd = random.Random(hash(url) % 1000)
    if "pegelonline" in url:
        out = []
        n = 30 * 96
        for i in range(n):
            t = NOW - (n - i) * 900
            v = 250 + 30 * math.sin(i / 400) + rnd.gauss(0, 1)
            if "KAUB" in url and i > n - 96:
                v -= (i - (n - 96)) * 1.5  # Kaub fällt am letzten Tag stark
            out.append({"timestamp": datetime.fromtimestamp(t, timezone.utc).isoformat(), "value": round(v, 1)})
        return out
    if "smard" in url and url.endswith("index_hour.json"):
        start = (NOW - 12 * WEEK) // WEEK * WEEK
        return {"timestamps": [(start + k * WEEK) * 1000 for k in range(13)]}
    if "smard" in url:
        ts0 = int(url.rsplit("_", 1)[1].split(".")[0]) // 1000
        ser = []
        for h in range(168):
            t = ts0 + h * H
            v = None if t > NOW else 100 + 40 * math.sin(2 * math.pi * h / 24) + rnd.gauss(0, 3)
            ser.append([t * 1000, v])
        return {"meta_data": {"version": 1}, "series": ser}
    if "steamcommunity" in url:
        return {"success": True, "lowest_price": "0,16€", "volume": "69,608", "median_price": "0,17€"}
    raise AssertionError(url)


class TestE2E(unittest.TestCase):
    def test_backfill_then_run(self):
        with tempfile.TemporaryDirectory() as d:
            import edgefinder.config as C
            with mock.patch.object(C, "DB_PATH", Path(d) / "db.sqlite"), \
                 mock.patch.object(C, "EVENT_DIR", Path(d) / "events"), \
                 mock.patch.object(C, "DATA_DIR", Path(d)), \
                 mock.patch.object(C, "STEAM_PAUSE_S", 0), \
                 mock.patch("edgefinder.net.get_json", side_effect=fake_get_json), \
                 mock.patch("edgefinder.sources.pegelonline.get_json", side_effect=fake_get_json), \
                 mock.patch("edgefinder.sources.smard.get_json", side_effect=fake_get_json), \
                 mock.patch("edgefinder.sources.steam.get_json", side_effect=fake_get_json), \
                 mock.patch("edgefinder.sources.steam.STEAM_PAUSE_S", 0), \
                 mock.patch("subprocess.Popen") as popen, \
                 mock.patch("time.time", return_value=NOW + 600):
                popen.return_value.wait.return_value = 0
                import importlib
                import edgefinder.__main__ as M
                importlib.reload(M)
                M.DB_PATH, M.EVENT_DIR = Path(d) / "db.sqlite", Path(d) / "events"
                self.assertEqual(M.main(["backfill", "--quellen", "pegelonline", "smard"]), 0)
                self.assertEqual(M.main(["run"]), 0)
                gestartet = [c.args[0][-1] for c in popen.call_args_list]
                self.assertIn("test-1-runde-1", gestartet)
                self.assertIn("test-1-runde-2", gestartet)
                from edgefinder.events import EventLog
                evs = EventLog(Path(d) / "events").read()
                arten = {e["art"] for e in evs}
                self.assertIn("rohdaten", arten)
                self.assertIn("pruefung", arten)
                kaub = [e for e in evs if e["art"] == "anomalie" and "KAUB" in e["daten"]["reihe"]]
                self.assertTrue(kaub, "Kaub-Einbruch muss gemeldet werden")
                self.assertEqual(kaub[0]["nach"], "erinnerung")


if __name__ == "__main__":
    unittest.main()
