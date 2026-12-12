"""Konten: eigener Tab im Agenten-Chrome wird im Hintergrund angelegt und wiederverwendet (ohne echten Browser)."""
import json
import sys
import tempfile
import unittest
from pathlib import Path
from unittest import mock

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))

from edgefinder.sources import konten  # noqa: E402


class Seite:
    def __init__(self, tid):
        self.tid = tid


class Sitzung:
    def __init__(self, browser, seite=None):
        self.b, self.seite = browser, seite

    def send(self, cmd, args=None):
        if cmd == "Target.getTargetInfo":
            return {"targetInfo": {"targetId": self.seite.tid}}
        if cmd == "Target.getTargets":
            return {"targetInfos": [{"type": "page"} for _ in self.b.ctx.pages]}
        if cmd == "Target.createTarget":
            self.b.erstellt.append(args)
            s = Seite(f"neu{len(self.b.erstellt)}")
            self.b.ctx.pages.append(s)
            return {"targetId": s.tid}
        raise AssertionError(cmd)

    def detach(self):
        pass


class Kontext:
    def __init__(self, browser, pages):
        self.b, self.pages = browser, pages

    def new_cdp_session(self, pg):
        return Sitzung(self.b, pg)


class Browser:
    def __init__(self, pages):
        self.erstellt = []
        self.ctx = Kontext(self, pages)
        self.contexts = [self.ctx]

    def new_browser_cdp_session(self):
        return Sitzung(self)


class KontenTabTest(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.p = mock.patch.object(konten, "TAB", Path(self.tmp.name) / "tab.json")
        self.p.start()

    def tearDown(self):
        self.p.stop()
        self.tmp.cleanup()

    def test_hintergrund_und_wiederverwenden(self):
        b = Browser([Seite("fremd")])
        p1 = konten._eigener_tab(b)
        self.assertEqual(b.erstellt, [{"url": "about:blank", "background": True, "focus": False}])
        self.assertEqual(json.loads(konten.TAB.read_text())["id"], p1.tid)
        p2 = konten._eigener_tab(b)
        self.assertIs(p1, p2)
        self.assertEqual(len(b.erstellt), 1)  # kein zweiter Tab

    def test_ohne_fenster_minimiert(self):
        b = Browser([])
        konten._eigener_tab(b)
        self.assertTrue(b.erstellt[0]["newWindow"])
        self.assertEqual(b.erstellt[0]["windowState"], "minimized")
        self.assertFalse(b.erstellt[0]["focus"])

    def test_start_im_hintergrund(self):
        self.assertIn("-g", konten.START)
        self.assertIn("--no-startup-window", konten.START)


if __name__ == "__main__":
    unittest.main()
