"""Öffnet einen Browser mit dem eigenen Edge-Finder-Profil. Dort bei Reddit und X mit dem Extra-Konto anmelden."""
import json
import os
import sys
from pathlib import Path

PROFIL = Path(__file__).resolve().parent.parent / "data" / "browser-profil"
PROFIL.mkdir(parents=True, exist_ok=True)
kanal = "chrome" if Path("/Applications/Google Chrome.app").exists() else None

from playwright.sync_api import sync_playwright

with sync_playwright() as p:
    ctx = p.chromium.launch_persistent_context(str(PROFIL / "chrome"), headless=False, channel=kanal,
                                               locale="de-DE", no_viewport=True)
    ctx.pages[0].goto("https://www.reddit.com/login")
    ctx.new_page().goto("https://x.com/i/flow/login")
    input("\n  Im Browser bei Reddit UND X anmelden (je ein Tab). Fertig? Dann hier Enter drücken. ")
    namen = {"kanal": kanal}
    for c in ctx.cookies():
        if c["domain"].endswith("reddit.com") and c["name"] == "reddit_session":
            namen["reddit"] = True
        if c["domain"].endswith("x.com") and c["name"] == "auth_token":
            namen["x"] = True
    ctx.close()

(PROFIL / "angemeldet.json").write_text(json.dumps(namen))
print("\n  Reddit:", "✅ angemeldet" if namen.get("reddit") else "❌ nicht angemeldet")
print("  X:     ", "✅ angemeldet" if namen.get("x") else "❌ nicht angemeldet")
