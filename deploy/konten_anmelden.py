"""Öffnet das Agenten-Chrome (Google-Konto jokom33ger) mit Reddit und X. Dort „Mit Google fortfahren“."""
import json
import subprocess
import time
import urllib.request
from pathlib import Path

DATA = Path(__file__).resolve().parent.parent / "data"
CDP = "http://127.0.0.1:9222"


def laeuft():
    try:
        urllib.request.urlopen(CDP + "/json/version", timeout=2).read()
        return True
    except Exception:
        return False


if not laeuft():
    subprocess.run(["bash", str(Path.home() / "Agent" / "chrome-starten.command")])
    for _ in range(30):
        if laeuft():
            break
        time.sleep(1)

from playwright.sync_api import sync_playwright

with sync_playwright() as p:
    b = p.chromium.connect_over_cdp(CDP)
    ctx = b.contexts[0]
    ctx.new_page().goto("https://www.reddit.com/register/")
    ctx.new_page().goto("https://x.com/i/flow/signup")
    input("\n  Im Agenten-Chrome bei Reddit UND X „Mit Google fortfahren“ (jokom33ger@gmail.com).\n"
          "  Fertig? Dann hier Enter drücken. ")
    st = {"reddit": False, "x": False}
    for c in ctx.cookies():
        if c["domain"].endswith("reddit.com") and c["name"] == "reddit_session":
            st["reddit"] = True
        if c["domain"].endswith("x.com") and c["name"] == "auth_token":
            st["x"] = True

(DATA / "konten.json").write_text(json.dumps(st))
print("\n  Reddit:", "✅ angemeldet" if st["reddit"] else "❌ nicht angemeldet")
print("  X:     ", "✅ angemeldet" if st["x"] else "❌ nicht angemeldet")
