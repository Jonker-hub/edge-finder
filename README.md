# Edge-Finder

KI-System, das neue Informationsvorteile findet: Es beobachtet frische Rohdaten aus vielen Branchen, entdeckt Ausreißer, erklärt sie, prüft die Erklärung an echten Daten und lernt aus jedem Irrtum.

**Aktuelle Version: v0.17** · Gehirn 0 „Vorbereitung“ sammelt Zahlen (Eingang + Überraschung) · Gehirn 1 „Test 1 · Runde 1“ wächst über einen Lebenslauf auf (Eingang gebaut, docs/10) · nächster Schritt: Station Gedächtnis für Gehirn 1

## Starten (Mac Mini)

```
cd ~/AI_Applicatons/edge-finder
bash deploy/install_mac.sh        # Tests, Geschichte laden, Dauerbetrieb alle 15 Min.
cd src && python3 -m edgefinder status    # Datenbestand und letzte Meldungen
python3 -m edgefinder events -n 20        # letzte Ereignisse
```

Nur Python-Standardbibliothek, keine Installation nötig. Daten liegen in `data/` (nicht im Git).

## Inhalt

| Pfad | Was |
|---|---|
| `research/mechanismen.md` | **Maßgeblich:** systematische Auswertung, 12 Mechanismen mit Note, KI-Baustein und A/B-Test |
| `docs/01-gehirn-kreativitaet.md` | Studienlage Kreativität im Gehirn, mit Gegenargumenten und Übertragung |
| `docs/02-profis-und-passung.md` | Profi-Ansätze, ihre veröffentlichten Ergebnisse, Kritik und Passung zu uns |
| `docs/03-architektur.md` | Bausteine, Status, Erfahrungsgedächtnis im Detail |
| `docs/04-entscheidungen.md` | Fortschritt, getroffene und offene Entscheidungen |
| `docs/05-datenquellen.md` | Datenquellen und Startauswahl |
| `docs/06-evidenz-protokoll.md` | Protokoll für die systematische Auswertung der Kreativitätsforschung |
| `docs/08-gehirntypen.md` | Fünf Gehirntypen als Inseln mit Belegen |
| `docs/07-vorbilder.md` | Wer hat Kreativität oder Gehirn schon mit KI nachgebaut, und was passt |
| `viz/gehirn/` | 3D-Gehirn mit animierter Schleife |
| `prompts/generator_v1.md` | Aktueller Erklär-Generator (Stufen-Grammatik), Bewerter, Prüfer-Reihenfolge |
| `experiments/` | Abgeschlossene Tests mit Ergebnissen |
| `data/ideen_archiv.md` | Alle bisher erzeugten Ideen |

## Versionsregel

Im aktuellen Stand liegt nur, was gilt. Überholte Systeme werden gelöscht und sind über Git-Tags abrufbar (`git show 66339e1:<pfad>`). Jede Version steht in `CHANGELOG.md`.
