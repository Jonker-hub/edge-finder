# Bauplan v1.0 – das System, wie wir es besprochen haben

Stand: 01.12.2026 · Zusammenführung aus dem gesamten Gespräch (29.11.–01.12.) und docs/01–08.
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

## Der Weg eines Funds

```
Quellen → 1 Eingang → 2 Überraschung → 3 Erinnerung → 4 Verbinden → 5 Bewerten → 6 Lernen
                                            ↑                                        │
                                            └──────────── Rückmeldung ───────────────┘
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

### 4 Verbinden (Vorbild Ruhenetz)
- **Wissenskreise:** Jeder Denk-Agent hat eine künstliche **Biografie** (Job + 2–3 zufällig gezogene Hobbys aus fernen Bereichen) und kennt nur die Skizzen, die dazu passen.
- **Springer · Gehirntyp ADHS:** viele Verbindungen, gezielt passende Erinnerungen **und** Zufallspartner aus fremden Branchen (E9). Verbunden wird über den gleichen Kern (Rolle), nicht über Zahlenvergleich.
- **Querdenker · Gehirntyp mildes Asperger:** wählt danach die ungewöhnlichste Verbindung aus, die noch Sinn ergibt (Seltenheits-Bonus). *(Annahme)*
- **Mischphase (nachts):** gewichteter Zufall. Bevorzugt dran kommen Auffälliges (aus Station 2), offene Fragen und Frisches, plus Rauschen. Ein Weite-Regler bestimmt, wie weit gesprungen wird.
- **Erklär-Agent:** prüft mit der Informationskette (Ereignis → Spur → Messung → Zugang → Wahrnehmung → Folgen → Handeln), warum der Markt es noch nicht weiß. **Getestet v0.1.**
- **Doppeltes** wird vor dem Test aussortiert (Abstand zu allen bisherigen Ideen).
- **Raus geht:** Vermutung mit Kette, **versiegelt** vor jedem Test.
- **Status:** geplant.

### 5 Bewerten (Vorbild Kontrollnetz)
- **Prüfer**, streng und getrennt, kein Gehirntyp.
- Erst jetzt: Daten, Takt und Zeitversatz wählen (G8), Daten holen.
- **Vorlauftest:** Änderungen statt Stände vergleichen; ein versiegelter Datenteil wird nur einmal geöffnet; Korrektur für die vielen probierten Paare und Abstände; Vergleich gegen Zufallsvermutungen.
- **Schon bekannt?** Kurze Suche als Filter (Stufe 1: findet Google es sofort, ist es kein Vorsprung).
- Danach echte Vorhersage festschreiben und abwarten.
- **Raus geht:** bestanden → Lernen · durchgefallen → **Irrtumsliste** mit „wo bricht die Kette“.
- **Status:** spezifiziert.

### 6 Lernen (Vorbild Dopamin/Striatum)
- Merkt, welche Variante, welcher Gehirntyp und welche Biografie Treffer hatte, und gibt ihnen mehr Zeit.
- Destilliert Regeln aus der Irrtumsliste (Prozess, nicht fertige Strategien).
- **Neuheits-Archiv:** je Nische (Welt × Rolle × Vorlauf) bleibt die beste geprüfte Idee. Neuheit = Abstand der Signalkurve zu allem Bekannten.
- Nach einem Treffer: in der Nähe weitersuchen.
- Stellt den Weite-Regler nach, so lange mehr Zufall mehr Treffer bringt.
- **Rückmeldung** an Erinnerung.
- **Status:** geplant.

## Quer durch alle Stationen

- **Normal · Gehirntyp neurotypisch:** macht jeden Schritt parallel mit, als Vergleich. *(Annahme)*
- **Inseln:** mehrere Gehirne laufen parallel, auch je Problem ein eigenes; schwächere werden neu gestartet; eine Insel mit frischen Augen ohne Irrtumsliste (docs/03).
- **Ereignis-Log** (JSONL): Quelle für die Darstellung, live und als Wiederholung. **Gebaut v0.8.**

## Offen

- Bildgedächtnis: Charts als Bild merken oder als grobe Form? Vorschlag: erst Form, Bild später als Vergleich.
- Rollen der Gehirntypen bestätigen (vor allem Querdenker und Normal).
- Anzahl Inseln und Größe des Erkundungsbudgets (O5).
- Darstellungsform (U-Bahn oder andere).
