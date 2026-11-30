"""Welche Reihen gesammelt und welche Paare verglichen werden."""
from __future__ import annotations

import os
from pathlib import Path

ROOT = Path(os.environ.get("EDGEFINDER_HOME", Path(__file__).resolve().parents[2]))
DATA_DIR = ROOT / "data"
DB_PATH = DATA_DIR / "edgefinder.db"
EVENT_DIR = DATA_DIR / "events"

USER_AGENT = "edge-finder/0.8 (private research; contact via GitHub Jonker-hub)"

# Pegelonline: Wasserstand (W) in cm. Reihenfolge flussabwärts, damit Vorlauf sichtbar wird.
PEGEL_STATIONS = [
    ("MAXAU", "RHEIN"),
    ("KAUB", "RHEIN"),
    ("KÖLN", "RHEIN"),
    ("DUISBURG-RUHRORT", "RHEIN"),
    ("DRESDEN", "ELBE"),
    ("MAGDEBURG-STROMBRÜCKE", "ELBE"),
    ("HOFKIRCHEN", "DONAU"),
]

# SMARD (Bundesnetzagentur): Filter-ID, Region, Name, Einheit
SMARD_SERIES = [
    (4169, "DE-LU", "Großhandelspreis DE/LU", "EUR/MWh"),
    (410, "DE", "Stromverbrauch (Netzlast)", "MWh"),
    (4067, "DE", "Erzeugung Wind an Land", "MWh"),
    (1225, "DE", "Erzeugung Wind auf See", "MWh"),
    (4068, "DE", "Erzeugung Photovoltaik", "MWh"),
    (4071, "DE", "Erzeugung Erdgas", "MWh"),
]

# Steam Community Market, appid 730 (Counter-Strike 2). Nur lesen, langsam abfragen.
STEAM_APPID = 730
STEAM_CURRENCY = 3  # EUR
STEAM_ITEMS = [
    "Revolution Case",
    "Kilowatt Case",
    "Recoil Case",
    "Dreams & Nightmares Case",
    "Fracture Case",
    "Snakebite Case",
    "Clutch Case",
    "Prisma 2 Case",
]
STEAM_PAUSE_S = 4.0  # Abstand zwischen Abrufen, schont das Limit

# Paare für Entkopplung und neuen Vorlauf (Reihen-IDs, siehe sources/*)
PAIRS = [
    ("smard:4169:DE-LU", "smard:410:DE"),      # Preis vs. Last
    ("smard:4169:DE-LU", "smard:4067:DE"),     # Preis vs. Wind an Land
    ("smard:4169:DE-LU", "smard:4068:DE"),     # Preis vs. Solar
    ("smard:4169:DE-LU", "smard:4071:DE"),     # Preis vs. Gas-Erzeugung
    ("pegel:MAXAU", "pegel:KAUB"),
    ("pegel:KAUB", "pegel:KÖLN"),
    ("pegel:KÖLN", "pegel:DUISBURG-RUHRORT"),
    ("pegel:DRESDEN", "pegel:MAGDEBURG-STROMBRÜCKE"),
    ("steam:Revolution Case", "steam:Kilowatt Case"),
    ("steam:Recoil Case", "steam:Fracture Case"),
]

# Schwellen der Detektoren
BREAK_Z = 4.0            # robuster z-Wert für Bruch
DECOUPLE_MIN_LONG = 0.5  # Mindest-Korrelation im langen Fenster
DECOUPLE_DROP = 0.6      # Abstand kurz vs. lang
LEAD_MIN_RECENT = 0.6
LEAD_MAX_LONG = 0.3
LEAD_MAX_LAG_H = 24
COOLDOWN_H = 12          # gleiche Meldung nicht öfter
