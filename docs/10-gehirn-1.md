# Gehirn 1 · „Test 1 · Runde 1“

Stand 04.12.2026 · Entscheidung Jonah: neues Gehirn mit leerem Gedächtnis, Stationen werden Stück für Stück gebaut.

## Gehirne

| ID | Name | Was | Daten |
|---|---|---|---|
| gehirn-0 | Vorbereitung | Bisheriger Stand seit 30.11.: Pegel, Strom, CS2-Kisten, Detektoren | `data/edgefinder.db` |
| test-1-runde-1 | Test 1 · Runde 1 | Startet leer und wächst über einen künstlichen Lebenslauf auf | `data/gehirne/test-1-runde-1/` |
| test-1-runde-2 | Test 1 · Runde 2 | Gleicher Lebenslauf, eigene Zufälle: zeigt, wie stark der Zufall das Wissen prägt | `data/gehirne/test-1-runde-2/` |
| typ-1 … typ-6 | Gehirntypen | Kopie von Runde 1 (12.12.), je ein Denkstil-Profil, gleiches Budget (docs/08) | `data/gehirne/typ-*/` |

Jedes Gehirn mit Lebenslauf liest in einem eigenen Prozess, alle gleichzeitig. Neues Gehirn = neue Datei in `src/edgefinder/charaktere/`.

Jedes Gehirn hat eigene Datenbank und eigenes Ereignis-Log. Gehirn 0 läuft weiter, beeinflusst Gehirn 1 aber nicht.

## Warum ein Lebenslauf statt gezielter Quellen

Gezielte Quellen (CS2-Kisten, Roblox, Patchnotes) folgen dem, was wir schon vermuten. Gehirn 1 soll stattdessen breites, unsortiertes Allgemeinwissen aufnehmen wie ein Mensch, der sich im Lauf seines Lebens für vieles interessiert, und erst durch das Mischen auf Spezielles kommen.

## Vorbild: wofür sich große Ökonomen im Lauf ihres Lebens interessiert haben

| Ökonom | Kindheit | Schule, Studium | Später, neben der Arbeit |
|---|---|---|---|
| Hayek | Mit dem Vater Pflanzen, Mineralien, Insekten sammeln; nur in Biologie gut | Recht, Philosophie, Psychologie, Biologie, Anatomie, Nervensystem | Psychologie des Gehirns, Rechtsgeschichte |
| Keynes | Briefmarken mit dem Vater; ab 12 alte Bücher sammeln | Mathematik, Geschichte, Aufsatz; Logik, Wahrscheinlichkeit | Spekulation, Kunstsammlung, Ballett, Theater |
| Ricardo | Ab 14 an der Börse beim Vater | kaum Schule | Mathematik, Chemie, Mineralogie, Geologie |
| Jevons | Chemie, Botanik | Chemie, Mathematik, Logik | Als Münzprüfer in Sydney: Wetter, Botanik, Geologie, Fotografie |
| Simon | Briefmarken, Käfer, Schach | erst Naturwissenschaft, dann über die Bücher des Onkels Gesellschaft und Psychologie | Computer, KI, Schach, viele Sprachen |

**Gemeinsames Muster:** früh sammeln und bestimmen (Natur), dann Mathematik und Logik, dann Mensch und Gesellschaft. Geld kommt spät oder über die Praxis. Fast alle behalten ein Hobby fern der Arbeit.

Quellen: Biografien bei NYRB, Britannica, MacTutor (St Andrews), Australian Dictionary of Biography, Nobelpreis-Autobiografie Simon, Liberty Fund.

## Der Charakter

Datei `src/edgefinder/charaktere/test-1-runde-1.json`. Sechs Phasen: Kindheit (6–10), 5.–6. Klasse, 7.–8. Klasse, Jugend, Studium, Erwachsen. Jede Phase hat eine Lesestufe, eine Anzahl Artikel und gewichtete Interessen. Alles Startwerte.

| Stufe | Lexikon | Textmenge |
|---|---|---|
| kind | Klexikon | 5 Sätze |
| schueler | Klexikon | ganzer Artikel (max. 4.000 Zeichen) |
| jugend | Wikipedia | Einleitung |
| student | Wikipedia | bis 8.000 Zeichen |
| erwachsen | Wikipedia | bis 12.000 Zeichen |

## Station Eingang (gebaut, v0.17)

Datei `src/edgefinder/stations/eingang_leben.py`. Solange es aufwächst, liest es pro Lauf bis zu 300 Artikel (1,5 s Pause je Artikel, Wikipedia drosselt sonst mit Fehler 429), das ganze Leben ist also nach zwei bis drei Läufen durch. Danach 40 Artikel pro Lauf. Ein Sperrschloss verhindert, dass zwei Läufe gleichzeitig lesen.
- 30 % Neustart bei einem gewichteten Interesse der aktuellen Phase,
- 7 % ganz zufälliger Artikel (Streuner),
- sonst ein zufälliger Link aus dem gerade gelesenen Artikel. So driftet der Faden von selbst in andere Gebiete.

**Vertiefung (Spezialinteressen, v0.20):** Mit 4 % Chance je Artikel (15 %, wenn das Thema schon einmal vorkam) bleibt das Gehirn hängen und gräbt sich 10–40 Artikel tief hinein: kein Neustart, kein Zufall, es folgt Links, die zum im Tunnel Gelesenen passen, und liest eine Stufe ausführlicher. Danach bleibt das Thema als Spezialinteresse und kommt in allen späteren Phasen wieder (z. B. eine bestimmte Epoche, Wirtschaftspolitik, eine Musikrichtung, eine Band).

**Quellen-Vielfalt (v0.25):** Datei `src/edgefinder/sources/vielfalt.py`. Je Lesestufe liest das Gehirn einen Teil seiner Artikel nicht im Lexikon, sondern in anderen freien Quellen (ohne Schlüssel, ohne Anmeldung), mit demselben Suchbegriff:

| Niveau | Quellen |
|---|---|
| Schule | Wikibooks |
| Studium | Wikiversity |
| Forschung | OpenAlex (Paper-Zusammenfassungen), arXiv |
| Szene / Meinungen | Hacker-News-Kommentare (halb relevant, halb frisch), Stack-Exchange-Fachforen (25 Seiten), Lemmy (Posts, sonst Kommentare), Mastodon; Bluesky raus (403 seit 10.12.) |

Erwachsen: etwa die Hälfte der Lesezüge aus diesen Quellen, der Rest Wikipedia. Englische Quellen bekommen den Begriff über die Sprachverknüpfung der Wikipedia. Fällt eine Quelle aus, liest das Gehirn stattdessen im Lexikon; Erfolg und Fehler je Quelle stehen im Stationsgedächtnis (`quellen`). Reddit und X kommen später über ein eigenes Konto (Jonah, 10.12.).

**Später (geplant):** aktuelle Quellen statt nur Lexikon: Nachrichten, YouTube-Kommentare, Foren, also auch Meinungen. Das Gehirn liest dann täglich, was gerade passiert, und vertieft auch dort einzelne Themen.

Jeder Artikel wird ein **Erlebnis** (Lebensalter, Phase, Quelle, Welt, Titel, Text, Weg, Vorgänger, Links) und geht als Ereignis `eingang → gedaechtnis` ins Log.

Befehle: `python3 -m edgefinder gehirne` (Stand) · `python3 -m edgefinder leben -n 10` (sofort weiterlesen).

## Station Überraschung (gebaut, v0.19)

Datei `src/edgefinder/stations/ueberraschung_text.py`. Läuft nach jedem Lesen mit, ohne Internet.
- **Welt-Tagebuch:** je Welt die Begriffe, die dort schon vorkamen (anfangs leer). Erlebnisse werden in Lebensreihenfolge geprüft: Überraschend ist, was das Gehirn *damals* noch nicht kannte.
- **Neu:** Anteil der Begriffe, die im ganzen Leben noch nie vorkamen (Kindheit 60 %, später rund 35–40 %; Sprung beim Wechsel ins Wikipedia-Deutsch).
- **Fremd:** Begriff, der typisch für wenige andere Welten ist, hier aber noch nie vorkam, obwohl hier schon 5+ Artikel gelesen wurden. Allerweltsbegriffe (in mehr als einem Viertel der Welten) zählen nie. Beispiel: „Kolonialismus“ in der Welt Kunst bringt Handel, Güter, Abhängigkeiten aus Börse und Volkswirtschaft mit.
- **Gewöhnung:** ein schon aufgefallener fremder Begriff zählt beim nächsten Mal halb so viel.
- **Markiert:** stärkste 20 % im Vergleich zum eigenen bisherigen Leben, keine feste Schwelle. Markiertes geht als Ereignis `ueberraschung → gedaechtnis`.
- **Begriffe:** großgeschriebene Wörter ab 4 Buchstaben ohne Füllwörter; was auch kleingeschrieben vorkommt (Satzanfang wie „Häufig“), fliegt raus.
- **Bekannte Schwächen:** Zufallsartikel landen alle in einer Welt „zufall“; abstrakte Allgemeinwörter („Möglichkeiten“, „Lage“) rutschen noch durch; Vornamen werden als Begriffe gezählt.

Erster Lauf auf Gehirn 1 (615 Erlebnisse): 294 mit fremden Begriffen, davon 218 markiert; 34 markiert wegen viel Neuem.

## Station Gedächtnis (v1 gebaut, v0.20)

Datei `src/edgefinder/stations/gedaechtnis.py`. Läuft nach Eingang und Überraschung mit.
- **Stücke:** jeder gelesene Artikel; jedes Lesen ist eine Spur mit dem Lebensalter. Markiertes zählt wie 3 Spuren.
- **Begriffsnetz:** Stücke hängen an ihren Begriffen.
- **Aktivierung (ACT-R):** B = ln(Σ Δt^−0,5), Δt in Lebenstagen. Frisches leuchtet, verblasst schnell, ein Rest bleibt; oft Gelesenes leuchtet stärker.
- **Abruf (Teil weckt Ganzes):** Hinweis-Begriffe verteilen Aktivierung auf Stücke, die sie enthalten; ein Begriff an vielen Stücken verteilt sich dünn (Fächer-Effekt); dazu Rauschen (s = 0,25). Beispiel Gehirn 1 mit „Preise, Nachfrage“: Börse, Arbitrage, Bergbau, Volkswirtschaftslehre, Arbeitsmarkt.
- **Stand:** nach jedem Lauf die 15 hellsten Stücke und 20 hellsten Begriffe (Ereignis `gedaechtnis → arbeitsraum`).

**Verworfen (05.12.): feste Steckbriefe** (Form, Rolle, Akteure, Zeit als Felder je Stück). Jonah: Felder machen das Wissen wieder statisch. Stattdessen findet der Takt Partner über Aktivierung, Begriffsnetz und Zufall, und das Sprachmodell vergleicht zwei Stücke erst im Arbeitsraum frei anhand ihrer Texte (Abbilden, Übertragen).

**Sprachmodell:** über das Claude-Abo mit Claude Code (`claude -p`, Modell haiku, bei Bedarf sonnet oder opus), Datei `src/edgefinder/llm.py`. Jeder automatische Lauf prüft alle 6 Stunden, ob Claude Code auf dem Mac da und angemeldet ist (`data/llm_status.json`).

Offen: Wortformen zusammenführen (Pflanze/Pflanzen).

## Station Arbeitsraum mit Takt (v1 gebaut, v0.23)

Datei `src/edgefinder/stations/arbeitsraum.py`. Läuft nach dem Gedächtnis mit, 2 Takte je Lauf und Gehirn.
1. **Anker:** geordneter Zufall über die Aktivierung (Temperatur 0,5); Markiertes zählt doppelt; oft benutzte Anker leuchten schwächer.
2. **Absatz:** Gedanken treffen sich als Absätze, nicht als ganze Artikel. Vom Anker der Absatz mit den seltensten Begriffen.
3. **Partner aus anderen Welten:** 2 über gemeinsame Begriffe, 1 aus einer anderen Welt des eigenen Lebens (Biografie), 1 Zufall.
4. **Claude vergleicht frei** (Abo über Claude Code, Haiku): Verbindung, Entsprechungen, Übertragung, stärkster Einwand, wie prüfbar. Urteil treffer / ahnung / nichts; „nichts“ ist normal. Höchstens 48 Aufrufe je Gehirn und Tag.
5. **Ergebnis:** Tabelle `gedanken`; Treffer → Ereignis zum Gegenprüfen, Ahnung → Abstellgleis. Beide werden als Weg „gedanke“ selbst wieder Stücke im Gedächtnis.

**v0.24:** Welten nach Inhalt: zwei Stücke gelten als dieselbe Welt, wenn sie einander verlinken, viele gemeinsame Links oder mindestens zwei seltene Links teilen oder eine Wikipedia-Kategorie gemeinsam haben (Kategorien ab jetzt beim Lesen gespeichert). Bei zufälligen Paaren trifft das auf 0,2 % zu; Glarner Alpen × Gotthardpass gilt jetzt als eine Welt. Claude-Limit 200 je Gehirn und Tag, gleichmäßig über den Tag verteilt; bei Abo-Limit eine Stunde Pause.

Noch nicht drin (besprochen, nicht freigegeben): Bedeutungsnähe über ein kleines lokales Modell (Ollama, ~300 MB).

## Ringlinie im 15-Minuten-Lauf (v0.28)

Je Gehirn nach Eingang, Überraschung, Gedächtnis rückwärts: **Datentest → Gegenprüfen → Arbeitsraum**, damit Fertiges zuerst weiterkommt. Claude-Budget je Gehirn und Tag in Töpfen (`stations/budget.py`): Arbeitsraum 120, Gegenprüfen 60, Datentest 20 (Gehirntypen: 40 / 16 / 4).

## Station Gegenprüfen (gebaut, v0.28)

Datei `src/edgefinder/stations/gegenpruefen.py`. Je Lauf ein Gedanke (erst Treffer, dann Ahnungen, neueste zuerst), jeder genau einmal.
1. **Ankläger + Verteidiger** (Haiku, ein Aufruf): Gegenbeweise zuerst, 2–4 Gegenthesen nach Thiel (schlägt an: ja / teilweise / nein), Merkmal für Merkmal mit Gegenstück, Zusatzannahmen, stärkstes Argument dafür, Prüfpunkte.
2. **Abbruchregel**, steht vor dem Richter fest: zentrales Merkmal ohne Gegenstück oder mehr als 2 Zusatzannahmen → passt nicht.
3. **Richter** (Sonnet, anderes Modell als der Erzeuger): blind, Weltnamen ersetzt, Absätze in zufälliger Reihenfolge; passt / teilweise / passt nicht + Wahrscheinlichkeit.
4. **Fangpaare** (15 % der Fälle): zwei zufällige Absätze mit erfundener Verbindung; nimmt der Richter an, zählt das als Fangfehler.
5. **Quoten** im Stationsgedächtnis (`quoten`); sagt der Richter bei 20+ Fällen über 80 % Ja, Warnung im Log.
Ergebnis in Tabelle `pruefungen`; passt → Datentest, teilweise → Abstellgleis, passt nicht → Irrtumsliste. Teilweise anschlagende Gegenthesen werden Prüfpunkte für den Datentest.

## Station Datentest (gebaut, v0.28)

Dateien `stations/datentest.py`, Rechnung `stations/vorlauftest.py`, neue freie Quelle `sources/seitenaufrufe.py` (Wikipedia-Seitenaufrufe je Artikel und Tag, ab 2023).
1. **Erst die Vermutung** (Sonnet): ein Satz „A läuft B voraus“; erst danach Daten (Seitenaufrufe oder Reihen von Gehirn 0), Takt und Versatz. Nicht ehrlich prüfbar → so festgehalten.
2. **Prüfer = Rechnung, kein Gehirntyp:** log-Änderungen je Takt; gemessen wird nur, was A über den eigenen Vorwert von B hinaus erklärt; p-Wert gegen 400 zyklisch verschobene Reihen (Zufallsvermutungen); erste zwei Drittel Entdeckung (p < 0,05, richtige Richtung), letztes Drittel versiegelt und genau einmal geöffnet (p < 0,1, gleiche Richtung, Schrumpfung wird notiert). Suchlauf über andere Versätze nur zur Einordnung.
3. **Ergebnis** in Tabelle `datentests`: bestanden → Vorhersage festgeschrieben, Ereignis zum Lernen; sonst Irrtumsliste mit „wo bricht die Kette“.
Offen: „Schon bekannt?“-Suche (Stufe 1), echte Vorhersagen abwarten und auswerten.

## Nächste Station

Lernen: im Bauplan nur grob beschrieben (welche Variante/welcher Typ Treffer hatte, mehr Zeit geben; Regeln aus der Irrtumsliste). Bleibt offen, bis das Messbuch genug Datentests hat.
