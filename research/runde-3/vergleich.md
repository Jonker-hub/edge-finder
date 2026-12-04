# Runde 3 – Vergleich: Wer hat etwas Ähnliches gebaut oder getestet?

Stand 04.12.2026 · Grundlage: `funde.csv` (161 Zeilen, 7 Recherche-Agenten, 14 Doppel-Einträge zusammengeführt) · jede Zeile von einem getrennten Prüf-Agenten gegen Abstract/Volltext geprüft (63 bestätigt, 97 korrigiert, 1 nur Metadaten) · alle DOIs zweimal abgeglichen (CrossRef/arXiv-API).
Noten in Klammern, IDs verweisen auf `funde.csv` (dort DOI, Design, N, Effekt, Vorregistrierung, Prüfvermerk).

**Gesamtbild.** Noten: A 1 · B 25 · C 116 · D 19. Die einzige A (L17) gilt für einen Wirkstoff (Baricitinib), nicht für die Methode, die ihn gefunden hat. Fast alle Systeme, die unserem Aufbau ähneln, belegen ihren Nutzen nur mit Eigenbericht oder rückblickender „Wiederentdeckung“ (C). Belastbar (B) sind vor allem **Warnungen**: Abruf läuft über Oberfläche statt Struktur, Prüfer übersehen seltene Fehler, LLM-Richter sind täuschbar, KI-Ideen verlieren beim Umsetzen. Die Prüfer stuften 9 Noten herab und keine herauf.

| Richtung | IDs | A | B | C | D |
|---|---|---|---|---|---|
| 1 Literaturbasierte Entdeckung | L01–L24 | 1 | 2 | 20 | 1 |
| 2+3 Bisoziation, Analogie-Maschinen | B01–B25 | 0 | 7 | 11 | 3 |
| 4 Kognitive Architekturen | K01–K25 | 0 | 1 | 19 | 5 |
| 5 Firmen, Organisationen, Quant | O01–O25 | 0 | 2 | 16 | 3 |
| 6 Sprachmodell-Ideenfindung | S01–S25 | 0 | 4 | 20 | 1 |
| 7 Prüf-Mechaniken | P01–P25 | 0 | 9 | 13 | 3 |
| 8 (eigene) Rekombination, Neuheitsmaße | R01–R25 | 0 | 0 | 17 | 3 |

---

## 1 Literaturbasierte Entdeckung (Swanson, Arrowsmith, Wissensgraphen)

**Kurzfazit.** Unser Grundprinzip (zwei getrennte Welten über Zwischenbegriffe verbinden) ist seit Swanson 1986 im Einsatz (L01 C). Prospektiv bestätigt sind nur Einzelfälle: Fischöl/Raynaud in einem kleinen RCT (L02 C), Magnesium/Migräne mit widersprüchlichen RCTs (L04 D, Metaanalyse L05 B), Baricitinib aus einem Wissensgraphen (L16 C für die Methode, L17 A für den Wirkstoff). Ein Nenner fehlt überall: Keine Arbeit gibt an, wie viele der erzeugten Hypothesen falsch waren. Fast alle Evaluationen sind Zeitschnitt-Wiederentdeckungen (L08, L13, L15, L19–L21; C).

**Besser gelöst als bei uns.**
- *Sicherungen/Merkmale:* Hetionet misst jeden Pfad gegen ein gradtreu permutiertes Netz und zählt nur den Überschuss über das Nullmodell (L15 C). Unser Treffpunkt „≥ 3 gemeinsame Merkmale“ hat kein Nullmodell.
- *Merkmale:* Typfilter (UMLS-Semantiktypen, Relationsmuster) sortieren Unsinn vor dem Ranking aus (L08, L10, L11; C).
- *Log:* Die Filterkaskade wird mit Zählung je Stufe dokumentiert, z. B. 378 → 47 → 6 → 1 Kandidat (L16 C).
- *Gehirntypen:* Ein Konsens mehrerer Ranking-Verfahren schlug jede Einzelpipeline (L18 C).

**Übernehmen.**
1. Nullmodell für den Treffpunkt: Merkmale mit erhaltener Häufigkeit permutieren, Überschuss zählen (L15, L23).
2. Pflicht-Baseline „Popularität/gemeinsame Nachbarn“ und Leck-Prüfung: Allerwelts-Merkmale erzeugen Scheintreffer (L23 C, L24 B, L20 C).
3. Rangfusion der Denk-Agenten statt Einzelurteil (L18 C), als A/B-Test.

**Warnung.** Rückblickende Wiederentdeckung und „wird später gemeinsam erwähnt“ messen Verhalten der Forschenden, nicht Wahrheit (L19, L21 C). Ein Einzeltreffer wie Baricitinib belegt die Methode nicht (Survivorship, L16).

## 2+3 Bisoziation und Analogie-Maschinen (BISON, SME, MAC/FAC, Analogy Mining, Copycat, Blending)

**Kurzfazit.** BISON hat unseren Aufbau fast wörtlich gebaut (Bisoziations-Netze, Brückenbegriffe), aber nur retrospektiv und von der eigenen Gruppe evaluiert (B01–B03 C). Der einzige Versuch Biologie × Finanzen fand keine sinnvolle Brücke; die Treffer waren Methoden- oder Metaphernvokabular (B04 C). Robust ist ein Befund aus der Psychologie: Abgerufen wird über Oberfläche, geurteilt über Struktur (B10 B, B11 B). Struktur-Abruf gelingt erst, wenn Rollen explizit kodiert sind (B12 B, Metaanalyse d = 0,50; B13 C). „Je ferner, desto besser“ ist widersprüchlich (B15 D, B16 D, B17 C). LLM-Analogien brechen bei kontrafaktischen Varianten ein (B24 B, B25 B gegen B23 D).

**Besser gelöst als bei uns.**
- *Erinnerung/Arbeitsraum:* MAC/FAC arbeitet zweistufig, mit billigem Vektor-Vorfilter und teurem Strukturabgleich nur für die Kandidaten (B10 B).
- *Merkmale:* Analogy Mining kodiert Zweck und Mechanismus als getrennte Vektoren. Anteil guter Ideen: 46 % mit Analogie, 37 % mit Zufall, 30 % mit TF-IDF (B13 C, 38 Crowdworker).
- *Überraschung:* Ausreißer-Dokumente enthalten 70 bis über 90 % der Brückenbegriffe. Geprüft wurde das gegen 1.000 gleich große Zufallsmengen (B03 C).
- *Sicherungen:* Kontrafaktische Kontrollen (fiktives Alphabet, vertauschte Bezeichner) trennen echtes Abbilden von Assoziation (B24, B25 B).

**Übernehmen.**
1. Zweistufiger Abruf mit Rollen-Kodierung (Zweck ≠ Mechanismus) statt einstufigem Merkmalsvergleich.
2. Kontrafaktische Fangpaare für den Abbild-Schritt: dieselbe Analogie mit vertauschten Weltnamen vorlegen und Konsistenz verlangen.
3. Stoppliste für Methodenvokabular („Risiko“, „Modell“, „Nachfrage“) als Merkmale (B04).

**Warnung.** Viele Beispiele im Arbeitsraum fixieren. Die eigene frühere Idee fixiert sogar stärker als eine fremde (B19 B, B20 B). Ferne Analogien führten im Team eher zum Vertiefen als zum Sprung (B18 C).

## 4 Kognitive Architekturen mit gemeinsamem Arbeitsraum (GWT/LIDA, ACT-R/RAT, CLARION, Blackboard)

**Kurzfazit.** Ein enger gemeinsamer Arbeitsraum half in einer Deep-Learning-Aufgabe deutlich (ARI 0,915 mit 5 Plätzen vs. 0,276 ohne). Die Kurve ist aber nicht monoton: 2 Plätze 0,154, 10 Plätze 0,351 (K08 C). Eine zweite Gruppe fand den Vorteil ebenfalls nur bei kleinem Speicher (K09 C). Die biologische Vorlage GNWT hat den vorregistrierten Mehrlabor-Test nur teilweise bestanden (K03 D). Deshalb stufte der Prüfer auch K01 und K02 auf D herab. LIDA, Hearsay-II und LLM-Blackboards sind Eigenberichte ohne Ablation „mit vs. ohne Arbeitsraum“ (K05, K17, K19, K20 C). RAT-Modelle mit Aktivierungsausbreitung passen menschliche Schwierigkeit nachträglich gut an (K14, K15 C). Beiläufig eingeblendete Assoziate helfen Menschen aber nicht (K16 C).

**Besser gelöst als bei uns.**
- *Arbeitsraum/Takt:* In K08 entscheidet eine Top-k-Konkurrenz nach Aktivierung, wer schreiben darf. Unsere Partnerregel 2 + 1 + 1 ist fest.
- *Arbeitsraum:* Erzeugen und Filtern sind zwei getrennte Prozesse. Erst der Filter bringt die Passung an Menschen (K14). Die Treffer-Regel misst den Abstand zum stärksten Konkurrenten (K13 C).
- *Log/Arbeitsraum:* Ein Aufräum-Agent entfernt Doppeltes vor dem nächsten Durchlauf (K19 C).

**Übernehmen.**
1. Größe des Arbeitsraums als Variante (3/5/10), Zugang per Top-k nach ACT-R-Aktivierung.
2. Den Zufallsgast aktiv prüfen („passt er zum Anker?“), statt ihn nur einzublenden (K16).
3. Doppelte vor jedem Takt entfernen.

**Warnung.** Die 5 Plätze sind nicht belegt: Die Kapazität liegt bei etwa 3–5 (K22 B), ob fest oder variabel ist strittig (K23 D, K24 D). GWT/LIDA taugen nicht als Beleg, dass unser Arbeitsraum funktioniert. Laut K21 (C) bringen Multi-Agenten-Systeme auf Benchmarks oft nur minimale Gewinne.

## 5 Firmen, Organisationen, Quant-Fonds (InnoCentive, analoge Märkte, Cross-Industry, TRIZ, IDEO, Alpha-Fabriken)

**Kurzfazit.** Firmen holen fernes Wissen auf zwei Wegen: offene Ausschreibung mit Selbstselektion (InnoCentive, O01 C, korrelativ) oder gezielte Suche in Märkten mit gleichem Grundproblem (O02 C). O02 ist das einzige Experiment: Lösungen aus analogen Märkten waren neuer, aber schlechter direkt nutzbar. Der Unterschied zwischen nahen und fernen Analogmärkten war nur schwach (p = 0,09). Für Cross-Industry, IDEO, TRIZ und die 15-%/20-%-Programme gibt es nur Fallstudien oder Quasi-Experimente (O07, O08, O14 C). Bei Quant-Fonds ist der Datentest der Unsinnsfilter. Publizierte Signale verlieren out-of-sample 26 % und nach Veröffentlichung 58 % (O22 B). Ob die meisten Faktoren falsch sind, ist umstritten (O23 D, O24 D gegen O25 B). Die Google-Trends-Strategie mit „+326 %“ beruht auf dem besten Begriff aus vielen, ohne Korrektur (O18 D).

**Besser gelöst als bei uns.**
- *Merkmale:* Partner werden über das gleiche Grundproblem gesucht, nicht über gleiche Wörter (O02, O07).
- *Sicherungen:* Die Bewertung ist blind für die Herkunft der Idee (O01, O02). Bei uns kennt der Richter die beiden Welten.
- *Datentest:* Schrumpfung nach Veröffentlichung und außerhalb der Stichprobe wird erwartet und eingepreist (O22). Getestet wird gegen die Eigenvergangenheit der Zielreihe (O19 C).

**Übernehmen.**
1. Herkunftsblinder Richter.
2. Eigenvergangenheits-Baseline im Vorlauftest.
3. Erwartete Schrumpfung einplanen: eine Hold-out-Stärke unter etwa der Hälfte der Entdeckungsstärke ist normal und kein Fehler.

**Warnung.** Bestes-aus-vielen ohne Mehrfachtest-Korrektur (O18). Massenproduktion von Formel-Signalen ist nur als Eigenbericht belegt (O17 C). Erfolgreiche Ideengeber wiederholen sich (O05 C); Lernen darf nicht nur Nähe zu früheren Treffern belohnen.

## 6 Sprachmodell-Systeme zur Ideenfindung (SciMON, ResearchAgent, Scideator, MOOSE-Chem u. a.)

**Kurzfazit.** Viele Systeme holen absichtlich fernes Wissen: über Zitationsnachbarn (S01), Entitäten (S02), Facetten mit Distanzstufen (S03), Inspirationsabruf (S14) oder Graphpfade (S18). Belegt ist das nur mit Eigenbericht, Wiederentdeckung oder LLM-Richtern (C). In einer großen blinden Expertenstudie (nicht vorregistriert) wirkten KI-Ideen vorab neuer (5,64 vs. 4,84). Bei der Machbarkeit gab es keinen signifikanten Unterschied (S05 D). Nach der Umsetzung verloren die KI-Ideen deutlich, z. B. Neuheit −1,05 und Gesamt −1,98, Menschen-Ideen kaum (S07 C; vorregistriert, Haupthypothese mangels Power nicht bestätigt). LLM-Richter erkennen Neuheit schlecht (S08 C; S06 C: 53,3 % Übereinstimmung mit Experten). Nur ca. 5 % von 4.000 LLM-Ideen waren keine Duplikate (S06 C). Mit KI-Hilfe sinkt die Vielfalt der Ideen; in der Metaanalyse g = −0,86, allerdings aus nur 6 Beobachtungen (S23 B). Die gezielte Partnerwahl per Wissensgraph schlug in einer großen Expertenstudie keine Zufallspaare (S10 C).

**Besser gelöst als bei uns.**
- *Merkmale/Arbeitsraum:* Scideator stuft Partner ausdrücklich nach Distanz (S03 C).
- *Sicherungen:* Neuheit wird über Facetten statt über Wortlaut geprüft (S04 C).
- *Datentest/Log:* Si et al. vergleichen das Vorab-Urteil mit dem Ergebnis nach der Umsetzung (S07). Das entspricht unserem G3, ist dort aber gemessen.

**Übernehmen.**
1. Ein Zufallspaar als Pflicht-Kontrollarm (S10).
2. Vorab-Note gegen Datentest loggen, je Agent und Gehirntyp (S07).
3. Duplikatquote und Vielfalt zwischen den Agenten als Pflichtmetrik (S06, S21, S23).

**Warnung.** Brücken zwischen zwei Welten sind für LLMs der Normalfall: 47–64 % Brücken-Ideen gegenüber 12 % bei Menschen (S19 C). Ein Treffen zweier Gedanken (G11) ist also kein Qualitätssignal. Das LLM soll den fernen Partner nicht selbst wählen (S15 C, S10). Eingebaute Plagiatfilter übersahen in 24 % von 50 Dokumenten übernommene Ideen (S09 C).

## 7 Prüf-Mechaniken (ACH, Red Team, Pre-mortem, Fangfälle, KI-Richter)

**Kurzfazit.** Unsere sieben Sicherungen gibt es fast alle schon, aber unterschiedlich gut belegt.
- *Schwach belegt:* ACH half nur Unerfahrenen (P01 C) und kann Inkonsistenz erhöhen (P03 D). Die oft zitierten „+30 %“ beim Pre-mortem lassen sich aus der Originalstudie nicht ableiten (P08 D). Das einzige Pre-mortem-Experiment misst nur Zuversicht (P09 C).
- *Besser belegt:* „Gegenteil bedenken“ (P10 B) und Devil's Advocacy gegenüber reinem Expertenurteil (P07 B, Metaanalyse).
- *Lockvögel:* Gutachter fanden nur 17–39 % der eingebauten großen Fehler (P16 B; P17, P18 B).
- *Seltene Fangfälle:* Sie werden besonders oft übersehen; der Prävalenz-Effekt ist eine Kriteriumsverschiebung (P13 B).
- *LLM-Richter:* GPT-4 blieb nach Positionstausch nur in 65 % konsistent (P19 B). Eine Konstantantwort erreichte 86,5 % Gewinnrate (P21 C).
- *Debatte und Selbstkorrektur:* Debatte schlägt Self-Consistency bei gleichem Budget nicht verlässlich (P23 B, P24 B; P22 D). Selbstkorrektur ohne externes Signal kann schaden, z. B. CommonsenseQA 75,8 → 41,8 (P24 B).

**Besser gelöst als bei uns.**
- *Sicherungen 5/7:* Die Gepäckkontrolle nutzt eine Fangfall-Bibliothek mit Schwierigkeitsstufen und wertet aggregiert aus (P12 C). Gegen den Prävalenz-Effekt helfen kurze Blöcke mit hoher Zielquote und Rückmeldung (P13 B, P14 C).
- *Sicherungen 4:* LLM-Richter werden mit Kontrollfällen geprüft: Reihenfolge tauschen, identisches Paar muss „gleich“ ergeben, Aufblähung darf nicht gewinnen (P19).
- *Gehirntypen:* Mehrere unabhängige Wahrscheinlichkeitsurteile kohärent machen und mitteln senkte den Fehler um 61 % (P02 C); ACH brachte in derselben Studie nichts.

**Übernehmen.**
1. Fangpaar-Kalibrierung mit periodischen Blöcken hoher Fangquote. Fehler auch *innerhalb* echter Paare verstecken.
2. Richter-Hygiene: Positionstausch, anderes Modell als Erzeuger, Null-Antwort als Fangfall.
3. Unabhängige Mehrfachurteile mitteln, statt Ankläger und Verteidiger debattieren zu lassen.

**Warnung.** ACH (Sicherung 3) und Pre-mortem (Sicherung 6) nicht als belegt führen. Blindbegutachtung verbesserte die Fehlerfindung im Experiment nicht (P17 B). Eine hohe Annahmequote eines LLM-Richters ist kein Gütesiegel.

## 8 (eigene Richtung) Rekombination und Neuheitsmaße (Fleming, Uzzi, Wang, Shi & Evans)

**Kurzfazit.** Fast alles hier sind Korrelationen auf Zitationsdaten, deshalb höchstens C. Wiederkehrend über unabhängige Gruppen: Neue, ferne Kombinationen haben **höhere Varianz**, also mehr Fehlschläge und mehr Durchbrüche (R01 C, R07 D). „Konventioneller Kern + atypischer Rand“ geht mit mehr Zitaten einher (R03 D, R09 C). Die Maße selbst sind umstritten: Atypik überlappt mit Interdisziplinarität und hängt vom Nullmodell und vom Fach ab (R04–R06 C). Der berühmte Rückgang der Disruption ist vermutlich teils ein Messartefakt (R13 D, R14, R15 C). Überraschung als Vorhersagefehler eines Kombinationsmodells: Die überraschendsten Kontextkombinationen waren etwa 4× so oft Hits (R10 C). Kausal ist nur die Bewertungsseite belegt: Gutachter werteten hochneue Anträge ab (R17 C, Feldexperiment, eine Gruppe). Bei Zeitschriften wurde Neues dagegen bevorzugt (R16 C).

**Besser gelöst als bei uns.**
- *Merkmale:* Atypik wird als z-Wert gegen ein Nullmodell gemessen und als Profil bewertet (Median-z = Kern, Minimum-z = Rand), nicht als Zählschwelle (R09 C). Für eine feste Schwelle von 3 fanden wir keine Quelle.
- *Überraschung:* Überraschung = Vorhersagefehler eines gelernten Kombinationsmodells (R10). Das ist unser Welt-Tagebuch, nur operationalisiert.
- *Sicherungen:* Kennzahlen werden an synthetischen bzw. Zufallsnetzen geprüft, bevor man ihnen glaubt (R14, R15).

**Übernehmen.**
1. „Querdenker“-Maß als z-Profil gegen ein Nullmodell, per A/B-Test gegen „≥ 3 Merkmale“.
2. Ferne Arme nach dem oberen Rand bewerten (z. B. Top-5-%-Vorlaufstärke), nicht nach dem Mittelwert.
3. Richter-Score gegen Neuheit loggen, um eine Abwertung des Neuen zu erkennen (R17).

**Warnung.** Neuheitsmaße wie Uzzi-Atypik oder Wang-W nicht als Erfolgsmaß übernehmen (D). Sie gelten nur, wenn sie gegen unseren Datentest validiert sind.

---

## Quer über alle Richtungen

**Wo wir schon weiter sind.**
- Kein gefundenes System hat einen versiegelten Hold-out mit Mehrfachtest-Korrektur auf echten Zeitreihen als Pflicht-Endpunkt. LBD-, Analogie- und LLM-Systeme enden bei Wiederentdeckung oder menschlicher bzw. LLM-Bewertung. Unser G3 plus Ledger aus Runde 2 ist die Stelle, an der wir strenger sind als die Literatur.
- Auch der Zufallsarm fehlt fast überall. Wo er geprüft wurde (S10, B13, O18), schrumpfte der Vorteil oder verschwand.

**Wo die anderen besser sind.**
1. Nullmodelle statt Zählschwellen (L15, R09, B03).
2. Zweistufiger Abruf mit Rollen-Kodierung (B10, B13).
3. Kalibrierte Richter mit Positionstausch und Fangfall-Bibliothek (P13, P19).
4. Messung des Abstands zwischen Vorab-Urteil und späterem Ergebnis (S07).

**Was in keiner Richtung geprüft wurde.** Die fünf Gehirntypen als Agentenprofile. Es gibt nur indirekte Hinweise:
- Rangfusion verschiedener Verfahren schlägt Einzelverfahren (L18 C).
- Mitteln unabhängiger Urteile senkt den Fehler (P02 C).
- Personas erhöhen die Vielfalt von LLM-Ideen nur teilweise (S21 B).

Ob die Profile etwas bringen, zeigt nur unser eigener A/B-Test (G6).

## Nicht geprüft (Auswahl; vollständig in Spalte `pruefung`)

- Nur Metadaten, kein Inhalt: L06 Arrowsmith 1997; L03 Swanson 1988.
- Zahlen nicht prüfbar, weil der Volltext gesperrt ist:
  - Abstract fehlt oder ist nur ein Fragment: P06 Schweiger 1986, P11 Chapman & Johnson.
  - Effektgrößen fehlen: P07 Schwenk 1990.
  - Nur aus Sekundärquellen: P09 Veinott 2010 (N = 178, −25/−14 Punkte).
  - Weitere Volltexte nicht gelesen: K11 Hélie & Sun 2010, B09 SME 1989, R03 Uzzi 2013.
- Nur aus Websuche-Auszügen: Jacobs & Müller 2020 in O22. Die Zahlen sind entfernt und als [nicht geprüft] markiert.
- Gegen Preprints statt Verlagsfassungen geprüft: L21, R15, S18.
- Ersetzt: Boyack & Klavans 2014 (Uzzi-Replikation) ist nicht prüfbar und wurde durch Bradley 2020 (R04) ersetzt.
- Nicht gefunden: ACT-R-Einsichtsmodell von Fum/Stocco; RCTs zu TRIZ; Studien direkt zu 3M-15 % bzw. Google-20 %.
- Vorregistrierung: bei den meisten Zeilen nicht in Registern geprüft.
