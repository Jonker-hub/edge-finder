# Architektur v0.2 (Vorschlag, Entscheidung durch Jonah offen)

## Gesamtbild

```
[1 Rohdaten]  →  [2 Detektoren]  →  [3 Anomalie-Archiv]  →  [4 KI erklärt]  →  [5 Prüfer]  →  [6 Erfahrung]
 frische Daten     Sensor/Salienz      Episoden-Gedächtnis    Hypothesen           Backtest       Irrtumsliste
 viele Branchen    „hier stimmt was     ungeklärte Fälle        + Vorhersage          echte Daten   → Regeln
                   nicht“                ↑                                                         │
                                         └──── nächtlicher Replay ←────────────────────────────────┘
```

Gehirn-Analogie (siehe docs/01): 2 = Salienz/Überraschung, 3 = Hippocampus-Episoden, 4 = Erzeugen (DMN-Analog), 5 = Kontrollnetz, 6 = Lernen aus Vorhersagefehler, Replay = Inkubation/Schlaf.

## Stationen und Ereignis-Log (v0.7, Entscheidungen E7–E10)

Jede Station ist ein eigener Agent mit eigenem Gedächtnis. Stationen tauschen nur Nachrichten aus; jede Nachricht landet als Ereignis im Log:

```json
{"t":"2026-12-03T06:12:04Z","von":"ueberraschung","nach":"erinnerung","fall":"F-0412","art":"anomalie","inhalt":"Pegel Kaub −40 %","bezug":["E-2026-11-17-003"]}
```

| Station | Agent | Hirn-Vorbild | 3D-Areale |
|---|---|---|---|
| Eingang | Sammler + Normalisierer | Thalamus | Thalamus, primäre Rinden |
| Überraschung | Detektoren + Priorisierer (M7) | Salienznetz | Insula, vorderer Gürtel, Amygdala |
| Erinnerung | Archiv-Agent (Episoden, Irrtumsliste) | Hippocampus | Hippocampus, Fornix |
| Verbinden | Verbinder: gezielter Abruf + Zufall aus anderen Branchen (E9) | Ruhenetz | Precuneus, hinterer Gürtel, Gyrus angularis |
| Bewerten | Kritiker (M2) + blinder Backtest-Prüfer | Kontrollnetz | seitliche Stirn |
| Lernen | Irrtumsliste → Regeln | Dopamin/Striatum | Substantia nigra, Striatum |

Das Log ist die Quelle für das 3D-Gehirn: live (Ereignisse streamen) und als Wiederholung (Log abspielen).

## Elemente und Status

| # | Element | Status | Beleg |
|---|---|---|---|
| 1 | Rohdaten-Sammler: Pegelonline (7 Pegel), SMARD (6 Reihen), Steam (8 Items, Preis + Volumen) | **gebaut v0.8** | Tests mit echten Formaten |
| 2 | Detektoren: Bruch (Niveau + Änderung, robuster z), Entkopplung, neuer Vorlauf, Überraschungs-Priorisierer (M7); Textneuheit vorbereitet ohne Textquelle | **gebaut v0.8** | Tests mit künstlichen Effekten |
| 3 | Anomalie-Archiv (Episoden mit Kontext) | geplant | Duff 2013, Madore 2015 |
| 4 | Erklär-Agent mit Stufen-Grammatik | **getestet v0.1** | eigener Blindtest: höchste Neuheit |
| 4b | Turnier zur Rangfolge | optional | Co-Scientist |
| 5 | Prüfer: erst Vorlauftest, dann Rendite mit deflated Sharpe / Out-of-Sample | spezifiziert | Si et al.: nur Ausführung zählt |
| 6 | Erfahrungsgedächtnis (Irrtumsliste → Regeln) | geplant | Reflexion, ExpeL |
| 7 | Nächtlicher Replay ungeklärter Anomalien | geplant | Sio & Ormerod, Lacaux |

## Neu in v0.3: Gegen Faulheit durch Erfahrung

Risiko: Erfahrung führt zum Einstellung-Effekt. Eine vertraute Lösung blockiert die bessere, selbst bei Schachmeistern (Bilalić et al. 2008). Eine Irrtumsliste allein könnte das System dazu bringen, alte Muster zu kopieren.

| Gegenmittel | Herkunft | Umsetzung bei uns |
|---|---|---|
| Inseln | FunSearch (Nature 2024): mehrere getrennte Populationen, die schwächere Hälfte wird regelmäßig neu gestartet | 4–6 Erklär-„Gehirne“ mit eigenem Gedächtnis, gemeinsamer Sensor und gemeinsames Archiv |
| Frische Augen | Lila Sciences 2026: Modelle, die ein Fachgebiet wirklich vergessen haben, liefern Ideen weit außerhalb der Basis; nur „sei naiv“ im Prompt bringt kaum etwas | Eine Insel ohne Zugriff auf Regeln/Irrtumsliste; Test mit kleinem lokalen Modell als Ideengeber + großem Modell als Mentor |
| Prozess statt Produkt lernen | Lila „Creative Priming“ 2026: Lernen aus fertigen Ergebnissen verankert, Lernen aus dem Prozess nicht | Irrtumsliste speichert *wo die Kette bricht*, keine fertigen Strategien |
| Erkundungsbudget | Novelty Search (Stanley) | Fester Anteil Rechenzeit nur für noch nie untersuchte Kombinationen |

## Neu in v0.3: Element 0 – Kartograf (Überblick)

Nicht nur Daten sammeln, sondern zuerst wissen, **wo überhaupt etwas möglich ist**: Welche Arenen gibt es, in denen Preise, Mengen oder Wartezeiten schwanken? Wer setzt den Preis, wie oft, mit welcher Verzögerung? Beispiel: Spiele-Items in Roblox oder Steam haben Preise, die schwanken, und das weiß man nur, wenn man sich einen Überblick verschafft hat.
Der Kartograf pflegt eine Karte der Arenen mit ihren Mechaniken. Er schlägt neue Datenquellen vor; die Detektoren laufen dann darauf.

## Element 6 genau: „Erfahrung = Liste, wo man sich geirrt hat“

Erfahrung entsteht nur, wo eine **Vorhersage** auf ein **Ergebnis** trifft. Ohne vorher festgeschriebene Vorhersage gibt es keinen Irrtum, nur nachträgliches Erzählen.

Ein Eintrag:

```yaml
id: E-2026-12-03-017
anomalie: Pegel Rhein-Kaub 40 % unter Saisonnorm, 9 Tage
erklaerung: Binnenschiffe fahren mit Teillast → Frachtpreise steigen → Chemiewerk X liefert verzögert
vorhersage: Frachtindex +8 % binnen 14 Tagen; Aktie X schwächer als Sektor binnen 30 Tagen
festgeschrieben_am: 2026-12-03   # vor dem Ergebnis, unveränderbar
ergebnis: Frachtindex +11 % ✔; Aktie X kein Unterschied ✘
fehlerart: Kette bricht bei Stufe Zugang→Preis (Markt kannte Pegel schon)
lektion: Öffentliche, tägliche Daten mit großem Medienecho sind meist eingepreist
gewicht: hoch (Vorhersagefehler groß)
```

Aus vielen Einträgen destilliert ein getrennter Agent regelmäßig **Regeln** (ExpeL-Stufe 2), indem er Paare vergleicht: ähnliche Anomalie, einmal Treffer, einmal Fehlschlag. Regeln landen als Text im Prompt des Erklär-Agenten (Karpathys System-Prompt-Learning). Wiederholte Fehler werden zu festen Code-Checks (Tan).

Abruf beim nächsten Fall: Relevanz (Ähnlichkeit) × Wichtigkeit (Größe des Vorhersagefehlers, nicht KI-Schätzung) × Aktualität (Generative Agents).

## Was in v0.2 verworfen ist (nur noch in Git-Historie, Commit 66339e1)

| Verworfen | Grund |
|---|---|
| Zielzerlegung (out_v3) | weniger neu als Grammatik |
| Mehr Linsen (out_v4) | Overfitting auf die Testfälle |
| Archiv-Neuheitssuche (out_novelty) | lieferte keine verwertbaren Neuheiten |
| Baseline-Prompt | nur Vergleichsgruppe |

Abrufen: `git show 66339e1:experiments/2026-11-29-generator-test/raw/out_v4.md`
