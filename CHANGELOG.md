# Changelog

Alte Stände abrufen: `git show <commit>:<pfad>`, z. B. `git show 66339e1:experiments/2026-11-29-generator-test/raw/out_v4.md`.









## v0.29 – 2026-12-13
- Neue Quellen mit echten Menschen (sources/gemeinschaften.py, Wunsch Jonah 13.12.): 4chan live über die offizielle Lese-API (22 jugendfreie Fach-Boards, kein /pol/, /b/, NSFW; 1 Anfrage/s über alle Gehirne per Sperrdatei), 4chan-Archiv vor der KI-Zeit (Desuarchive, Beiträge bis Ende 2021), PubMed-Abstracts (Medizin/Biologie).
- 12 weitere offene Discourse-Fachforen: Home Assistant, iNaturalist, ethresear.ch, Ethereum Magicians, Uniswap-Governance, Datamethods, Stan, Arduino, Level1Techs, Hugging Face, Obsidian, NixOS.
- Mix: Jugend +4chan; Student +4chan, 4chan-Archiv, PubMed, mehr Foren; Erwachsen +4chan 5 %, Archiv 4 %, PubMed 5 %, Foren 7 % (OpenAlex und HN etwas weniger).
- Geprüft und nicht frei (archived.moe, 4plebs, warosu, Lobsters-Suche, Tildes, Bogleheads-Suche, CourtListener, EPO, Europe PMC, Habr …): Liste mit Grund in docs/05-datenquellen.md.
## v0.28 – 2026-12-12
- Station Gegenprüfen (stations/gegenpruefen.py): jeder Treffer und jede Ahnung durch die sieben Sicherungen: Gegenthesen nach Thiel (teilweise anschlagende werden Prüfpunkte), Merkmal für Merkmal, Gegenbeweise zuerst, Ankläger+Verteidiger (Haiku) und blinder Richter (Sonnet, Weltnamen verborgen, Reihenfolge zufällig), Fangpaare (15 %), Abbruchregel vorab (zentrales Merkmal ohne Gegenstück oder > 2 Zusatzannahmen), Ja-Quote mit Warnung. passt → Datentest, teilweise → Abstellgleis, passt nicht → Irrtumsliste.
- Station Datentest (stations/datentest.py, Rechnung in stations/vorlauftest.py): Gedanke mit „passt“ wird erst als Vermutung formuliert, erst danach wählt Claude (Sonnet) freie Daten, Takt und Versatz (G8): Wikipedia-Seitenaufrufe (sources/seitenaufrufe.py, neu) oder Reihen von Gehirn 0. Prüfer = reine Rechnung: log-Änderungen, eigene Vergangenheit der Zielreihe abgezogen, Zufallsvergleich über verschobene Reihen, versiegeltes letztes Drittel einmal geöffnet. Bestanden → Vorhersage festgeschrieben; sonst Irrtumsliste mit „wo bricht die Kette“.
- Fünf Gehirntypen + Kette als eigene Gehirne (charaktere/typ-*.json): Kopie von Runde 1 als gleicher Start, gleiches Budget, gleicher Prüfer; Unterschiede nur in Eingang (Zufall, Neustart, Vertiefung) und Arbeitsraum (Plätze und Gewichte je Partner-Art, Temperatur). Charaktere mit „basis“ (Lebenslauf erben) und „start_von“ (Gedächtnis kopieren).
- Gehirntypen lesen 10 Artikel je Lauf: erster Lauf mit 8 Gehirnen gleichzeitig brachte Wikipedia-Drosselung (429) und über 25 Minuten Laufzeit.
- Messbuch (messbuch.py, `python3 -m edgefinder messbuch`, data/messbuch.json): je Gehirn Takte, Treffer, Neuheit, Duplikate, Richter-Note, Fangpaare, Datentests, Filterkaskade.
- 15-Minuten-Lauf: je Gehirn Datentest → Gegenprüfen → Arbeitsraum.
- U-Bahn-Plan (viz/fluss): Arbeitsraum, Gegenprüfen, Datentest, Messbuch als gebaut mit Dateien; Gehirntypen mit ihrem Gehirn (typ-1 … typ-6).
- Claude-Tagesbudget in Töpfe je Station (stations/budget.py): Arbeitsraum 120, Gegenprüfen 60, Datentest 20 je Gehirn und Tag (zusammen wie bisher 200).
## v0.27 – 2026-12-12
- Konten: Agenten-Chrome startet im Hintergrund (`open -g`, ohne Startfenster) und liest in einem festen eigenen Tab, angelegt per CDP Target.createTarget mit background und ohne focus, danach wiederverwendet. Vorher holte new_page das Fenster nach vorn und nahm Jonah den Fokus. Live geprüft: vorderstes Programm vor und nach Reddit+X-Abruf unverändert.
## v0.26 – 2026-12-10
- Reddit und X über das Agenten-Google-Konto im Agenten-Chrome (sources/konten.py, CDP 9222 oder Profil unsichtbar), unsichtbar gelesen, sparsam im Mix; Anmeldung per „Reddit und X anmelden.command“.
## v0.25.1 – 2026-12-10
- Neue Quellen: Tagesschau (Niveau „aktuell“) und offene Discourse-Fachforen (Python, Julia, OpenStreetMap, fast.ai, Mozilla).
- llm.json_aus: liest auch Claude-Antworten mit unescapten Anführungszeichen (vorher 3 Takte verloren).
## v0.25 – 2026-12-10
- Quellen-Vielfalt im Eingang (sources/vielfalt.py): Wikibooks, Wikiversity, OpenAlex, arXiv, Hacker-News-Kommentare, Stack Exchange, Lemmy, Mastodon, Bluesky; Mix je Lesestufe, Ausfall fällt aufs Lexikon zurück, Statistik je Quelle.
- net: gzip selbst entpacken; Lexikon: Suche in weiteren MediaWikis, englischer Begriff über Sprachverknüpfung.
## v0.24 – 2026-12-10
- Arbeitsraum: Welten nach Inhalt (Links, seltene gemeinsame Links, Kategorien) statt Lesefaden; Claude-Limit 200 je Gehirn und Tag, über den Tag verteilt; Pause bei Abo-Limit.
- Eingang speichert Wikipedia-Kategorien und alle Links.
- docs/11-merkliste.md: alles, was Jonah gesagt hat und noch offen ist.
## v0.23 – 2026-12-09
- Station Arbeitsraum mit Takt v1 (stations/arbeitsraum.py): Anker per geordnetem Zufall, Absätze statt Artikel, Partner aus anderen Welten (Begriff, Biografie, Zufall), Claude vergleicht frei, Gedanken zurück ins Gedächtnis, Tagesbudget für Claude.
- Anmelde-Skript „Claude anmelden.command“ für Claude Code (nicht im Git).
## v0.22 – 2026-12-05
- Feste Steckbriefe (Merkmale-Felder) verworfen: machen Wissen statisch (Jonah). Vergleich später frei im Arbeitsraum.
- llm.py: Sprachmodell über das Claude-Abo mit Claude Code (`claude -p`), Statusprüfung alle 6 Stunden.
## v0.21 – 2026-12-05
- Gedächtnis v2: Merkmale je Stück mit Claude Haiku 5.5 (stations/merkmale.py, llm.py ohne Fremdpakete). Schlüssel aus data/anthropic_key.txt.
## v0.20 – 2026-12-05
- Überraschung v2: fremd nur, wenn typisch für eine erfahrene andere Welt; Allerweltsbegriffe auch über Artikelhäufigkeit; Zufallsfäden als eigene Welt; Namen raus; Neuberechnung des ganzen Lebens.
- Eingang: Vertiefung (Tunnel 10–40 Artikel, ausführlicher) und bleibende Spezialinteressen.
- Station Gedächtnis v1: Spuren, Aktivierung nach ACT-R über das Lebensalter, Abruf über Begriffsnetz mit Fächer-Effekt und Rauschen.
- Notiert: Eingang später mit aktuellen Quellen und Meinungen (Nachrichten, YouTube-Kommentare, Foren).
## v0.19 – 2026-12-05
- Station Überraschung für Texte (stations/ueberraschung_text.py): Welt-Tagebuch, Arten „neu“ und „fremd“, Gewöhnung, Markierung relativ zum eigenen Leben. Läuft nach jedem Lesen.
- U-Bahn-Plan: Überraschung für Gehirn 1 und 2 grün.
## v0.18 – 2026-12-04
- Gehirn 2 „Test 1 · Runde 2“: gleicher Lebenslauf, eigene Zufälle.
- Jedes Gehirn liest in einem eigenen Prozess, gleichzeitig.
- Eingang Gehirn 1: beim Aufwachsen bis 300 Artikel je Lauf, 1,5 s Pause, bei Wikipedia-Bremse (429) warten, nur Links aus dem Text.
## v0.17 – 2026-12-04
- Mehrere Gehirne: gehirn-0 „Vorbereitung“ (bisheriger Stand) und test-1-runde-1 „Test 1 · Runde 1“ mit leerem Gedächtnis (src/edgefinder/gehirne.py).
- Charakter für Gehirn 1 aus den Lebensläufen von Hayek, Keynes, Ricardo, Jevons und Simon: sechs Lebensphasen mit Lesestufe und Interessen (charaktere/test-1-runde-1.json, docs/10-gehirn-1.md).
- Station Eingang für Gehirn 1 (stations/eingang_leben.py, sources/lexikon.py): liest Klexikon und Wikipedia auf Altersstufe, streift über zufällige Links, speichert Erlebnisse. Läuft im 15-Minuten-Takt mit.
- Befehle `leben` und `gehirne`; Tests test_leben.py.

## v0.16 – 2026-12-04
- research/runde-3 von Claude Science übernommen: 161 geprüfte Funde (A 1 · B 25 · C 116 · D 19), Vergleich in 8 Richtungen, fünf Änderungen als A/B-Tests.
- Bauplan v1.4: Abschnitt „Prüfstand aus Runde 3“. Original bleibt Arm A; Herausforderer P1 Zufallsvergleich (z-Wert, Stoppliste), P2 zweistufige Partnerwahl, P3 unabhängige gemittelte Richter, P4 gewürfelte Weite, P5 Arbeitsraum 3/5/10. Messbuch als Pflicht.
- U-Bahn-Plan v0.16 oben (A/B-Schilder, Messbuch, Messleitung; Takt zeigt beide Arme), v0.15 darunter; neuer Abschnitt „Prüfstand“; Hinweise an den Sicherungen.

## v0.15 – 2026-12-04
- Bauplan v1.3: Vielfaltsschutz (Inseln, Erkundungslinie, Nischen-Archiv, Sättigung je Familie, Stellwerk Vielfalt)
- viz/fluss: neue Variante v0.15 oben, v0.14 bleibt darunter zum Vergleich

## v0.14 – 2026-12-04
- Bauplan v1.2: Takt-Algorithmus (Gedächtnis als Mitte, Anker, Partner über Merkmal/Biografie/Zufall, alle gegen alle, Nachwirkung); „Steckbrief“ heißt jetzt „Merkmale“
- viz/fluss: Gedächtnis als Hauptbahnhof, Ringlinie für Treffer, jede Haltestelle und Linie antippbar mit Kurzbeschreibung, Takt als Innenansicht im Gedächtnis

## v0.13 – 2026-12-04
- viz/fluss: U-Bahn-Plan im Stil des ersten Entwurfs (waagrechte Hauptlinie, Zubringer aus den Plattformen, Gedächtnis-Depot, Abstellgleis, Irrtumsliste, Rückmeldung, Normal-Variante, fahrende Züge mit wechselnder Fracht); Gehirntypen einzeln an ihren Haltestellen; Detailliste aufklappbar

## v0.12 – 2026-12-04
- viz/fluss: Linienplan des ganzen Systems oben (Haltestellen mit Gehirntyp, Fracht nach jeder Station, Abstellgleis, Irrtumsliste, Rückmeldung, Normal-Variante parallel); ersetzt die alte Stationsliste

## v0.11 – 2026-12-04
### Neu
- docs/09 Bauplan v1.1: Arbeitsraum statt Rohr (Gedanken treffen sich in 5 Schritten), vier Arten der Überlappung, sieben Sicherungen gegen Zurechtbiegen inkl. Gegenthesen nach Thiel, grobes Urteil passt/geparkt/verworfen, Grundsätze G11–G13
- viz/fluss: neu um den Arbeitsraum gebaut (drei Beispiele: Treffer, Scheinzusammenhang, zu wenig)
### Verworfen
- Vergleichstabelle mit fest vorgegebenen Rollen (zu eng für die breite Suche)

## v0.10 – 2026-12-01
### Neu
- `docs/09-bauplan.md`: das System 1:1 wie besprochen (Grundsätze G1–G10, Weg eines Funds durch 6 Stationen, Gehirntypen an ihren Stationen, Gedächtnisse, offene Punkte)
- `viz/fluss/`: neue Darstellung „Wie ein Fund durch den Edge-Finder läuft“ (Strecke + wachsende Fallakte, drei Beispiele) – live unter https://claude.ai/artifact/AHaudRq3TMj5aZ5EnHZ1CC

## v0.9 – 2026-12-01
### Neu
- `research/runde-2/`: zweite Prüfrunde durch Claude Science (evidenz.csv 458 Zeilen, ki-systeme.csv 24 Systeme, mechanismen.md, empfehlung.md). DOIs gegen CrossRef/arXiv geprüft; 74 bzw. 12 Zeilen tragen noch „[nicht geprüft]“.
- Kernbefund: zuerst ein strenger, unbeeinflussbarer Prüfer (Registrierung, versiegelter Hold-out, max-T-Vorlauftest, Zufallsarm), dann Kreativität als A/B-Test.
### Offen (Entscheidung Jonah)
- Note C2 (Text-/Embedding-Abstand): D oder C
- Vier Abweichungen von docs/03 (siehe Ende von mechanismen.md); docs/ noch unverändert

## v0.8.1 – 2026-11-30
- Bruch-Detektor prüft zusätzlich den 7-Tage-Trend; Entkopplung robust gegen ruhige Phasen (3-h-Änderungen, Aktivitätsschutz); Priorität je Detektor skaliert; leere Steam-Antworten werden als Fehler geloggt

## v0.8 – 2026-11-30
### Neu
- `src/edgefinder/`: Stationen **Eingang** (Pegelonline, SMARD, Steam) und **Überraschung** (Bruch, Entkopplung, neuer Vorlauf, Überraschungs-Priorisierer), Ereignis-Log `data/events/*.jsonl`, SQLite-Speicher mit Gedächtnis je Station
- `tests/`: 12 Tests (Detektoren mit eingebauten Effekten, Parser mit echten API-Formaten, Ende-zu-Ende ohne Netz)
- `deploy/install_mac.sh`: Einrichtung auf dem Mac Mini mit launchd (alle 15 Minuten)

## v0.7 – 2026-11-30
- Entscheidungen E7–E10: Stationen-Agenten, Verbinden gemischt, Ereignis-Log für 3D-Gehirn

## v0.6 – 2026-11-30
### Neu
- `research/`: systematische Auswertung durch Claude Science (evidenz.csv 196 Zeilen, ki-umsetzungen.csv 36 Zeilen, mechanismen.md mit KI-Baustein und A/B-Test je Mechanismus)
### Korrigiert
- docs/01: Baustein A von ●●● auf ●●○ (Madore-Effekt nicht robust), Inkubation d = 0,29 und Null-Befund McDaniel 2025, Schlaf nur C
- docs/08: T3 mildes Asperger von B– auf D; Zitierfehler (Stolte statt Hoogman 2022; Tran statt Wiklund 2025)

## v0.3 – 2026-11-29 · Commit 8cd0958
### Neu
- `viz/gehirn/`: 3D-Gehirn, Schleife in 7 Schritten animiert (Basis Brain Project, CC BY-SA 4.0)
- `docs/05-datenquellen.md`: Kandidaten und Startempfehlung
- `docs/03`: Gegenmittel gegen Einstellung-Effekt (Inseln, frische Augen, Prozess-Lernen, Erkundungsbudget), Element 0 Kartograf
- `docs/02`: FunSearch, Lila Sciences, Darwin Gödel Machine, Einstellung-Effekt
### Geändert
- `docs/04`: Entscheidungen E4–E6 (Detektoren + Irrtumsliste zuerst, Mac Mini, Turnier später)

## v0.2 – 2026-11-29 · Commit 982ea26
### Neu
- `docs/01-gehirn-kreativitaet.md`: 5-Baustein-Modell mit Beweislage und Gegenargumenten
- `docs/02-profis-und-passung.md`: 10 Ansätze mit Ergebnissen, Kritik, Passung
- `docs/03-architektur.md`: Sensor → Archiv → Erklären → Prüfen → Erfahrung, Eintragsformat der Irrtumsliste
- `docs/04-entscheidungen.md`
- `experiments/2026-11-29-generator-test/ERGEBNIS.md`: Kurzfassung des Tests
### Entfernt (abrufbar über Tag v0.1)
- Rohausgaben der verworfenen Varianten: Zielzerlegung (`out_v3`), Linsen-Ausbau (`out_v4`), Archiv-Neuheit (`out_novelty`), Baseline (`out_baseline`)
- `docs/stille_post.html` (liegt als Artifact online)
### Behalten
- Stufen-Grammatik-Generator (`prompts/generator_v1.md`) und seine Ausgabe (`raw/out_grammar.md`)

## v0.1 – 2026-11-29 · Commit 66339e1
- Generator-Varianten, Blindtest, Ideenarchiv
