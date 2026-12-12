# Bauplan v1.4 – das System, wie wir es besprochen haben

Stand: 04.12.2026 (v1.4: Prüfstand aus Runde 3 · v1.3: Vielfaltsschutz) · Zusammenführung aus dem gesamten Gespräch (29.11.–01.12.) und docs/01–08.
Status je Teil: **gebaut** · **geplant** · *(Annahme: noch von Jonah zu bestätigen)*

## Grundsätze

| # | Grundsatz | Herkunft |
|---|---|---|
| G1 | Die KI bekommt keine Liste bekannter Edge-Strategien. Ob etwas schon bekannt ist, wird erst ganz am Ende geprüft. | E1 |
| G2 | Erzeugen und Bewerten sind immer getrennte Agenten. | E2 |
| G3 | Eine Idee zählt erst, wenn sie an echten Daten bestanden hat. | E3 |
| G4 | Information läuft durch Stationen nach Vorbild von Hirnarealen; jede Station ist ein eigener Agent mit eigenem Gedächtnis. Kein 1:1-Nachbau des Gehirns. | E7, E8 |
| G5 | Abweichungen nie wegwerfen (Penicillin-Prinzip). Auch Unauffälliges und Durchgefallenes wird gespeichert. | Gespräch 01.12. |
| G6 | Inspiration darf rein, auch als reine Annahme (Gehirntypen, Wissenskreise, Mischphase). Ob sie etwas bringt, zeigt unser eigener Vergleich gegen eine Variante ohne sie. Studien zählen nur beim Prüfer. | Gespräch 01.12. |
| G7 | Varianten statt fester Regeln: Startwerte sind nur Startwerte; mehrere Varianten laufen parallel, die Treffer entscheiden. | Gespräch 01.12. |
| G8 | Erst die Vermutung, dann die Daten. Welche Daten, welcher Takt (Minute, Stunde, Woche …) und welcher Zeitversatz, entscheidet die Vermutung, nicht wir vorab. | Gespräch 01.12. |
| G9 | Jede Station schreibt jeden Schritt ins Ereignis-Log; die Darstellung zeigt es live und als Wiederholung. | E10 |
| G10 | Läuft auf dem Mac Mini. | E5 |
| G11 | Kreativität entsteht, wo sich mindestens zwei Gedanken treffen. Erstes Ziel ist, Gedanken zusammenzuführen, egal was. Ob daraus eine Handelsidee wird, kommt erst danach. | Jonah, 02.12. |
| G12 | Lieber verwerfen als verbiegen. Passt eine Verbindung nicht, wird sie geparkt oder verworfen, nie zurechtgebogen. | Jonah, 04.12. |
| G13 | Die Darstellung (viz/fluss) wird bei jeder Änderung am Bauplan mit aktualisiert. | Jonah, 04.12. |

## Der Weg eines Funds

```
Quellen → 1 Eingang → 2 Überraschung ─┐
                                         ▼
               3 Erinnerung ⇄ 4 ARBEITSRAUM (Gedanken treffen sich)
                    ↑                    ▼
                    │        5 Bewerten: Gegenprüfen → Datentest
                    └─ Rückmeldung ─ 6 Lernen ◀┘
```

### 0 Quellen
Plattformen, auf denen Menschen schreiben und handeln: Reddit, Discord, YouTube, Google (Suche, Trends), Foren, Fan-Wikis und Fan-Seiten (z. B. Rolimon's), Patchnotes, Marktplätze (Steam, Roblox), offene Messwerte (Pegelonline, SMARD).
**Gebaut:** Pegelonline, SMARD, Steam Market. **Geplant:** alle Text-Plattformen.

### 1 Eingang (Vorbild Thalamus)
- **Streuner · Gehirntyp ADS:** liest breit und nebenbei in vielen Welten mit, ohne Ziel. Er sucht nicht, er nimmt auf.
- **Kartograf:** führt die Karte der Welten (Arenen), in denen Preise, Mengen oder Wartezeiten schwanken, und schlägt neue Quellen vor.
- Sammler + Normalisierer.
- **Raus geht:** Rohfund = Quelle, Welt, Zeit, Inhalt (Zahl oder Text).
- **Status:** Sammler gebaut (v0.8), Streuner und Kartograf geplant.

### 2 Überraschung (Vorbild Salienznetz)
- **Detektoren für Zahlen:** Bruch (Niveau, Änderung, 7-Tage-Trend), Entkopplung, neuer Vorlauf. **Gebaut v0.8.1.**
- **Detektor für Texte:** einziges Prinzip: „Was hätte ich nach allem, was ich in dieser Welt erlebt habe, nicht erwartet?“ Gemessen am eigenen **Welt-Tagebuch**, das anfangs leer ist. Dazu zählen auch neue Begriffe, Häufungen, Wörter aus fremden Bereichen und **Wandern** (eine Sache bekommt eine andere Rolle, z. B. Limited: Sammelstück → Geldanlage). **Geplant.**
- **Gewöhnung:** Was immer wiederkommt, löst schwächer aus.
- **Priorität** = Stärke × Neuheit (M7).
- **Raus geht:** Rohfund + Auffälligkeit + Stärke. Unauffälliges wird gespeichert, aber nicht weitergereicht.

### 3 Erinnerung (Vorbild Hippocampus)
- **Spezialist · Gehirntyp Asperger:** taucht lange in eine Welt ein (Tunnel), sammelt Details, knackt Regeln (z. B. wie der RAP-Preis entsteht) und baut daraus die **Systemkarte**: Speicher, Flüsse, Engpässe, Verzögerungen, Regeln. Glaubt keiner fertigen Beschreibung.
- **Rolle zuordnen:** abstrakter Kern des Funds, z. B. Füllstand, Engpass, Stimmung, Nachfrage, Knappheit.
- **Gedächtnisse:** Episoden-Archiv · Welt-Tagebücher · Systemkarten · **Skizzen-Gedächtnis** (grobe Form statt Zahlen, z. B. „monatelang runter, dann Sprung“, plus Ereignis-Ticker) · Irrtumsliste.
- **Abruf wie ACT-R:** frische Spuren zählen stark, danach schnell schwächer, ein Rest bleibt lange (Abbau d = 0,5). Jedes erneute Auftauchen legt eine neue Spur an. Eine starke Überraschung zählt wie 2–3 Spuren *(Startwert)*. Rauschen auf jeden Abruf.
- **Raus geht:** Fund + Rolle + Systemkarte-Ausschnitt + ähnliche Episoden + passende Skizzen.
- **Status:** geplant.

### 4 Verbinden = der Arbeitsraum (Vorbild Ruhenetz)
Kein Rohr, durch das ein einzelner Gedanke läuft, sondern ein Raum, in dem **neue Infos und vorhandenes Wissen gleichzeitig aktiv** sind.

**So finden Gedanken zusammen (5 Schritte):**
1. **Gleichzeitig an:** Der Arbeitsraum hält nur wenige aktive Stücke (Startwert 5): frische Infos, Auffälliges, offene Fragen und ein Zufallsgast. Die Enge erzwingt Begegnungen.
2. **Teil weckt Ganzes:** Ein einziges passendes Merkmal holt eine ganze Erinnerung herein (Musterergänzung). Gesucht wird getrennt je Merkmal.
3. **Wellen treffen sich:** Jede Info verteilt Aktivierung über ein Begriffsnetz (Aktivierungsausbreitung). Wo Wellen aus zwei Welten ankommen, ist ein Treffpunkt. Einzelne Überlappungen sind oft Zufall; erst wenn sich mehrere aus verschiedenen Quellen (Text, Zahl, Bild) summieren, zählt es.
4. **Abbilden:** Die KI legt die beiden Gedanken nebeneinander und benennt frei, was einander entspricht und wo es bricht. Keine feste Tabelle mit vorgegebenen Rollen (zu eng für die breite Suche).
5. **Übertragen:** Was in der einen Welt bekannt ist, wird für die andere vorhergesagt. Ergebnis: ein **verschmolzener Gedanke**, der in keiner der beiden Welten stand.

**Vier Arten der Überlappung** (ohne gemeinsame Wörter): Form (Kurvenverlauf, auch aus Bildern) · Rolle (z. B. knappes Gut, Engpass, Vorrat) · Akteure (wer handelt wie) · Zeit (gleichzeitig oder immer nacheinander). Jedes Stück bekommt Merkmale auf diesen Ebenen; verglichen werden die Merkmale.

**Wer arbeitet hier:**
- **Springer · Gehirntyp ADHS:** viele Verbindungen, gezielt und mit Zufallspartnern aus fremden Branchen (E9).
- **Querdenker · Gehirntyp mildes Asperger:** wählt danach die ungewöhnlichste Verbindung, die noch trägt. *(Annahme)*
- **Wissenskreise:** Jeder Denk-Agent hat eine künstliche Biografie (Job + 2–3 Hobbys) und kennt nur die Skizzen, die dazu passen.
- **Mischphase (nachts):** gewichteter Zufall; Auffälliges, offene Fragen und Frisches kommen öfter in den Arbeitsraum. Ein Weite-Regler bestimmt, wie weit gesprungen wird.
- **Erklär-Agent:** prüft mit der Informationskette, warum der Markt es noch nicht weiß (getestet v0.1).

**Raus geht:** verschmolzener Gedanke + benannte Entsprechungen und Brüche, versiegelt vor jedem Test.
**Status:** geplant.

### 5 Bewerten (Vorbild Kontrollnetz)
**Teil 1 – Gegenprüfen, noch ohne Daten.** Sieben Sicherungen gegen Zurechtbiegen:
1. **Gegenthesen wie Peter Thiel:** zu jedem Gedanken Gegenthesen aufstellen und abwägen, ob sie wirklich gegen ihn anschlagen. Was teilweise anschlägt, wird zum Prüfpunkt für Teil 2.
2. **Merkmal für Merkmal** (Vorbild Patentprüfung): einzeln vergleichen statt Gesamteindruck.
3. **Gegenbeweise zuerst** (Vorbild Geheimdienst-Analyse, konkurrierende Hypothesen nach Heuer).
4. **Ankläger, Verteidiger, Richter** (Vorbild Gericht, Red Team): einer schlägt vor, einer zerlegt, ein dritter entscheidet blind.
5. **Fangpaare untermischen** (Vorbild Flughafen-Röntgenkontrolle): bewusst unsinnige Paare; nimmt der Richter sie an, ist er nicht verlässlich.
6. **Abbruchregel vorher** (Vorbild Pre-mortem): z. B. ein zentraler Teil ohne Gegenstück oder mehr als zwei Zusatzannahmen → Schluss.
7. **Nein ist normal:** Ablehnungsquote wird gemessen; sagt der Richter fast immer Ja, ist das ein Warnsignal.

**Status:** gebaut v0.28 (docs/10). **Urteil, nur grob:** passt → Teil 2 · teilweise / zu wenig → geparkt, kommt wieder, wenn eine neue Info die Lücke füllt · passt nicht → Irrtumsliste, kein zweiter Versuch mit demselben Paar.

**Teil 2 – Datentest.**
- **Prüfer**, streng und getrennt, kein Gehirntyp.
- Erst jetzt: Daten, Takt und Zeitversatz wählen (G8), Daten holen.
- **Vorlauftest:** Änderungen statt Stände vergleichen; ein versiegelter Datenteil wird nur einmal geöffnet; Korrektur für die vielen probierten Paare und Abstände; Vergleich gegen Zufallsvermutungen.
- **Schon bekannt?** Kurze Suche als Filter (Stufe 1: findet Google es sofort, ist es kein Vorsprung).
- Danach echte Vorhersage festschreiben und abwarten.
- **Raus geht:** bestanden → Lernen · durchgefallen → **Irrtumsliste** mit „wo bricht die Kette“.
- **Status:** gebaut v0.28 (Seitenaufrufe + Reihen von Gehirn 0; „Schon bekannt?“ und Abwarten offen).

### 6 Lernen (Vorbild Dopamin/Striatum)
- Merkt, welche Variante, welcher Gehirntyp und welche Biografie Treffer hatte, und gibt ihnen mehr Zeit.
- Destilliert Regeln aus der Irrtumsliste (Prozess, nicht fertige Strategien).
- **Neuheits-Archiv:** je Nische (Welt × Rolle × Vorlauf) bleibt die beste geprüfte Idee. Neuheit = Abstand der Signalkurve zu allem Bekannten.
- Nach einem Treffer: in der Nähe weitersuchen.
- Stellt den Weite-Regler nach, so lange mehr Zufall mehr Treffer bringt.
- **Rückmeldung** an Erinnerung.
- **Status:** geplant.


## Der Takt: wie Dinge im Gedächtnis aufeinanderprallen (v1.2)

Nicht ein Gedanke wird abgearbeitet, sondern im Gedächtnis treffen ständig Dinge aufeinander. Nur Treffer gehen danach durch die Prüfung (Ringlinie).

1. **Anschalten:** Jedes Stück hat eine Aktivierung nach ACT-R (frisch, oft gesehen, überraschend = stärker; Überraschung zählt wie 2–3 Spuren) plus Rauschen bei jedem Takt. Was die Station Überraschung markiert hat, leuchtet stärker.
2. **Anker ziehen:** gewichtet zufällig, Markiertes doppelt gewichtet (Startwert).
3. **Partner holen** (Arbeitsraum, 5 Plätze): 2 über ein gleiches Merkmal (Teil weckt Ganzes), 1 aus der Biografie des Agenten (fremder Wissenskreis), 1 reiner Zufallsgast.
4. **Alle gegen alle:** jedes Stück mit jedem, nicht nur mit dem Anker. Nur Paare aus zwei verschiedenen Welten zählen.
5. **Ergebnis:** ab 3 gemeinsamen Merkmalen Treffpunkt → Ringlinie (Abbilden, Übertragen, Gegenprüfen, Datentest, Lernen); bei 2 → Abstellgleis, leicht markiert; sonst nichts (Normalfall).
6. **Nachwirkung:** benutzte Stücke leuchten danach schwächer (Gewöhnung); Treffer lassen ihre Nachbarn stärker leuchten (in der Nähe weitersuchen).
- Nachts: mehr Takte, mehr Rauschen, Anker öfter aus dem Abstellgleis und aus offenen Fragen.
- Alle Zahlen sind Startwerte; Varianten laufen parallel, die Treffer entscheiden (G7).

## Vielfaltsschutz (v1.3)

Problem: Wer nur Treffer belohnt, landet bei dem, was einmal geklappt hat (Einstellungseffekt, vorzeitige Konvergenz). Nach einem Öltank-Fund würde das System nur noch Füllstände absuchen und z. B. Roblox nie finden.

1. **Inseln:** mehrere Denk-Agenten (Startwert 3: „Gamer“, „Logistik“, „frische Augen“) nutzen dasselbe Gedächtnis, aber mit eigenen Gewichten und eigenem Takt. Ein Erfolg auf einer Insel überschwemmt nicht die anderen. Die Insel „frische Augen“ hat keine Irrtumsliste und keine gelernten Gewichte. Die schwächsten Inseln werden regelmäßig neu gestartet.
2. **Erkundungslinie:** ein fester Anteil der Takte (Startwert ein Viertel) zieht Anker nur aus Welten und Paaren, die selten oder nie dran waren. Erfolge dürfen diesen Anteil nicht auffressen.
3. **Nischen-Archiv:** je Nische (Welt × Rolle × Zeitversatz) bleibt nur die beste geprüfte Idee. Nischen konkurrieren nicht miteinander; eine neue Nische zählt besonders viel. Belohnt wird auch Neuheit, nicht nur Treffer.
4. **Sättigung je Familie:** jeder weitere Fund aus derselben Familie (z. B. Füllstände) zählt weniger.
5. **Stellwerk Vielfalt:** misst laufend, wie viele Nischen Treffer haben und wie stark sich die Versuche ballen. Ballt es sich, erhöht es die Erkundung.
- Gelernt wird der Weg („sichtbarer Füllstand verrät Angebot“), nicht die fertige Idee.

## Prüfstand aus Runde 3 (v1.4)

Claude Science hat 161 Systeme und Studien geprüft, die unserem Aufbau ähneln (research/runde-3). Ergebnis: Getrennte Welten verbinden, Treffer auswählen und Unsinn aussortieren gibt es schon mehrfach (Swanson-Methode, BISON, Analogy Mining, KI-Ideensysteme). Keines hat seinen Nutzen gegen einen Zufallsarm *und* an echten späteren Daten gezeigt. Unser versiegelter Datentest mit Zufallsarm ist die Stelle, an der wir strenger sind als alle anderen.

Nach G6 und G7 ersetzt nichts davon unser Original. Jede Änderung läuft als **zweiter Arm** neben dem Original, mit gleichem Rechenbudget. Endpunkt: bestandene Vorlauftests im versiegelten Datenteil je 100 Treffpunkte.

| # | Original (Arm A, bleibt) | Herausforderer (Arm B) | Wo |
|---|---|---|---|
| P1 | Treffpunkt ab 3 gemeinsamen Merkmalen | **Zufallsvergleich:** zählt nur, wie viel mehr Merkmale gemeinsam sind als bei zufällig vertauschten Merkmalen (z-Wert). Allerwelts-Merkmale („Nachfrage“, „Risiko“, „Modell“) stehen auf einer Stoppliste. | Takt 5 |
| P2 | Partner: 2 über Merkmal + 1 Biografie + 1 Zufall | **Zweistufig:** erst billig ~20 Kandidaten über Zweck, Mechanismus, Form, Zeit (Zweck und Mechanismus getrennt), dann genauer Strukturabgleich nur für diese. | Takt 3 |
| P3 | Ankläger, Verteidiger, Richter | **3–5 unabhängige Richter**, Urteile als Wahrscheinlichkeit gemittelt, keine Debatte. Jedes Paar in beiden Reihenfolgen und mit vertauschten Weltnamen; Richter ist ein anderes Modell als der Erzeuger und kennt die Herkunft nicht. Fangpaare in Blöcken mit hoher Quote, Fehler auch in echten Paaren versteckt, eine Null-Antwort als Fangfall. | Sicherungen 3–7 |
| P4 | Zufallsgast fest | **Weite-Regler würfelt:** der Zufallsgast kommt pro Takt zufällig aus nah, mittel oder fern. Bewertet wird die Spitze (beste 5 %) je Stufe, nicht der Durchschnitt, weil ferne Paare vor allem die Streuung erhöhen. | Arbeitsraum, Lernen |
| P5 | Arbeitsraum 5 Plätze | **Größe 3 / 5 / 10** als Varianten, Zugang nach Aktivierung (die stärksten k). | Arbeitsraum |

**Messbuch (Pflicht, kein A/B):** je Agent, Gehirntyp und Biografie loggen: Richter-Note, Neuheit, Duplikatquote und später das Datentest-Ergebnis. So sieht man, ob vorab gut bewertete Ideen später wirklich bestehen, und ob die Gehirntypen sich unterscheiden (G6 wird messbar). Dazu eine Filterkaskade mit Zählung je Stufe (z. B. 378 → 47 → 6 → 1).

**Datentest ergänzt:** Vergleich gegen die eigene Vergangenheit der Zielreihe; Schrumpfung einplanen (im versiegelten Teil etwa halb so stark wie bei der Entdeckung ist normal).

**Hinweise, die unsere Annahmen nicht kippen, aber einordnen:**
- Zu G11: Sprachmodelle verbinden ohnehin oft zwei Welten (47–64 % „Brücken-Ideen“). Dass sich zwei Gedanken treffen, ist also Startpunkt, kein Qualitätszeichen. Erst der Datentest entscheidet.
- Das Sprachmodell wählt den fernen Partner nicht selbst; das macht der Takt.
- Gegenbeweise zuerst (ACH) und Pre-mortem sind schwach belegt und bleiben als Variante; „Gegenteil bedenken“ ist gut belegt.
- Die fünf Gehirntypen hat niemand geprüft. Ob sie etwas bringen, zeigt nur unser eigener Vergleich gegen die Normal-Variante.

**Auf keinen Fall:** Erfolg über Wiederentdeckung, KI-Neuheitsurteil oder Rangliste messen · den besten von vielen Begriffen ohne Mehrfachtest-Korrektur nehmen · Selbstkorrektur oder Debatte ohne äußeres Signal als Prüfer.

## Quer durch alle Stationen

- **Normal · Gehirntyp neurotypisch:** macht jeden Schritt parallel mit, als Vergleich. *(Annahme)*
- **Inseln:** mehrere Gehirne laufen parallel, auch je Problem ein eigenes; schwächere werden neu gestartet; eine Insel mit frischen Augen ohne Irrtumsliste (docs/03).
- **Ereignis-Log** (JSONL): Quelle für die Darstellung, live und als Wiederholung. **Gebaut v0.8.**

## Offen

- Bildgedächtnis: Charts als Bild merken oder als grobe Form? Vorschlag: erst Form, Bild später als Vergleich.
- Rollen der Gehirntypen bestätigen (vor allem Querdenker und Normal).
- Anzahl Inseln und Größe des Erkundungsbudgets (O5).
- Darstellung: viz/fluss, oben U-Bahn-Plan mit Gedächtnis als Hauptbahnhof und Ringlinie, alles antippbar, Takt als Innenansicht; oben die aktuelle Variante, darunter die vorherige (v0.16).
- Startwerte: Größe des Arbeitsraums (5), Schwelle für einen Treffpunkt (3 Überlappungen), Abbruchregel (2 Zusatzannahmen). Für 3 und 5 fand Runde 3 keine Quelle; beide laufen jetzt gegen Herausforderer (P1, P5).
- Welche der Herausforderer P1–P5 zuerst laufen (Rechenbudget).
- Keine festen Steckbriefe je Stück (Jonah, 05.12.): Merkmale werden nicht als Felder gespeichert und verglichen, sondern das Sprachmodell vergleicht zwei Stücke frei im Arbeitsraum. Sprachmodell über das Claude-Abo (Claude Code), nicht über API-Schlüssel.
- Eingang später: aktuelle Quellen (Nachrichten, YouTube-Kommentare, Foren) mit Meinungen; Spezialinteressen auch dort vertiefen (Jonah, 05.12.). Umsetzung Gehirn 1 und 2: docs/10.
