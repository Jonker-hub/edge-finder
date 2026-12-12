# Fünf Gehirntypen als Inseln

Stand: 30.11.2026 · v0.5 · Status: Hypothese. **Auswertung M12 (research/mechanismen.md): Gesamtnote D** – Kreativität je Profil widersprüchlich; nur ADHS ↔ Gründungsverhalten erreicht B. Profile sind Testarme, keine Vorbilder.

Idee (Jonah): Nicht nur ein „normales“ Gehirn nachbauen, sondern fünf Typen vergleichen und herausdestillieren, was welcher Typ besser kann. Auslöser: Peter Thiels These, dass viele sehr erfolgreiche Gründer eine milde Form von Asperger haben (ihnen fehle das „Nachahmungs-Gen“).

Wichtig: Wir bauen **Denkstil-Profile** nach, keine Diagnosen und keine Menschen. Jeder Typ wird eine Insel (docs/03) mit eigenen Parametern. Ob ein Profil besser Edges findet, entscheidet der A/B-Test.

## Die fünf Typen

| # | Typ | Fachbegriff heute | Befund Kreativität | KI-Profil (Hypothese) | Beleg |
|---|---|---|---|---|---|
| T1 | Neurotypisch | – | Referenz | ausgewogen Erkunden/Ausnutzen, normales Gewicht auf Konsens und bekannte Muster | – |
| T2 | Asperger | Autismus-Spektrum (Asperger seit DSM-5 kein eigener Begriff mehr) | uneinheitlich, wenig Studien mit Diagnose | sehr niedriges Gewicht auf Konsens, starkes Systematisieren, Detailfokus, wenige aber tiefe Hypothesen, hohe Prüfstrenge | C |
| T3 | Mildes Asperger | autistische Züge unterhalb der Diagnose | weniger Ideen, aber ungewöhnlichere (Best et al. 2015, n = 312) – nicht repliziert, Stolte 2022 und Zabelina 2014 ohne Zusammenhang | gesenktes Konsens-Gewicht, Seltenheits-Bonus | D (korrigiert von B–) |
| T4 | ADHS | ADHS, kombiniertes Erscheinungsbild | mehr divergentes Denken bis zu einer gewissen Symptomstärke (umgekehrtes U); stärker bei Zügen als bei Diagnose | hohes Erkundungsbudget, schnelles Themenwechseln, viele Ideen, lockerer Filter, Neugier-Bonus hoch | B |
| T5 | ADS | ADHS, vorwiegend unaufmerksam | wenig getrennt untersucht; bei Gründern: Unaufmerksamkeit ohne Leistungsvorteil, Impulsivität/Hyperaktivität mit Vorteil (Yu, Wiklund 2021) | breite, „undichte“ Aufmerksamkeit: nimmt Nebenbei-Signale auf, wenig Impuls, langsamer Wechsel | C |

## Belege

- Thiel (Interview mit Tyler Cowen 2015; Zero to One): „Asperger-artige“ soziale Unbeholfenheit als Vorteil, weil weniger Nachahmung. Anekdote, keine Studie.
- Best, Arora, Porter, Doherty 2015, J Autism Dev Disord 45:4064, doi:10.1007/s10803-015-2518-2
- Hoogman et al. 2020, Neurosci Biobehav Rev 119:66, Review: mehr divergentes Denken bei hohen ADHS-Werten ohne Diagnose, nicht bei Diagnose
- Stolte et al. 2022 (Korrektur: nicht Hoogman), Front Psychiatry, doi:10.3389/fpsyt.2022.909202, n = 215: ADHS-Symptome sagen divergentes Denken bis zu einem gewissen Niveau vorher
- Paek, Abdulla, Cramond 2016, Gifted Child Q 60(2): Metaanalyse 89 Studien, Gesamteffekt Psychopathologie–Alltagskreativität nicht von null verschieden, hohe Streuung
- Girard-Joyal & Gauthier 2021, J Atten Disord, doi:10.1177/10870547211060547: ADHS-I vs. ADHS-C getrennt untersucht
- Yu, Wiklund, Pérez-Luño 2021, ETP 45(1):92–117: impulsive/hyperaktive Symptome fördern Unternehmensleistung über unternehmerische Orientierung, Unaufmerksamkeit nicht
- Tran et al. 2025 (Korrektur: Erstautor Tran, Wiklund Mitautor), ETP, doi:10.1177/10422587251392498, Metaanalyse: ADHS hilft eher in der Gründungsphase, schadet eher danach
- Lerner, Verheul, Thurik 2018, Small Bus Econ, N = 9869: positiver Zusammenhang klinisches ADHS – Gründungsabsicht und -handeln

## Testplan

Alle fünf Inseln bekommen dieselben Anomalien. Gemessen wird je Insel: Anzahl Hypothesen, Neuheit, Trefferquote im Backtest, Anteil bestätigter Edges. Erwartung (zu prüfen): T4 viele Ideen, niedrige Quote; T2/T3 wenige Ideen, höhere Neuheit; T1 solide, wenig neu.

## Umsetzung (v0.28, 12.12.2026)

Jeder Typ ist ein eigenes Gehirn im Mehr-Gehirn-System (`src/edgefinder/charaktere/typ-*.json`). Alle starten als **Kopie von Test 1 · Runde 1** (Stand 12.12., gleiches Gedächtnis), haben **dasselbe Claude-Budget** (Arbeitsraum 40, Gegenprüfen 16, Datentest 4 je Tag), lesen 10 Artikel je Lauf (statt 40; bei 8 Gehirnen gleichzeitig drosselt Wikipedia sonst mit 429) und **denselben Prüfer** (Gegenprüfen, Datentest sind kein Gehirntyp). Unterschiede nur in den Stellschrauben ihrer Station:

| Gehirn | Wirkt in | Stellschrauben (gegen Normal) |
|---|---|---|
| typ-1-normal | – | alles wie Runde 1 (Vergleichsarm) |
| typ-2-asperger (Spezialist) | Erinnerung | Vertiefung 12 % statt 4 %, 30–80 Artikel tief; Zufall 2 %; Anker kühl (Temperatur 0,3); Partner über gemeinsame Begriffe ×3, Zufallsgast ×0,5 |
| typ-3-mild-asperger (Querdenker) | Arbeitsraum, Wahl | 2 Zufallsgäste; Gewicht Zufall ×3, Biografie ×2, gemeinsame Begriffe ×0,5 (das Ungewöhnliche gewinnt) |
| typ-4-adhs (Springer) | Arbeitsraum, Sammeln | 3 Takte je Lauf (gleiches Tagesbudget), Anker heiß (Temperatur 1,0), 2 Biografie- + 3 Zufallsplätze; Eingang springt (Neustart 50 %), kurze Vertiefungen |
| typ-5-ads (Streuner) | Eingang, am Anfang | 30 % zufällige Artikel nebenbei, langsamer Wechsel (Neustart 10 %), kaum Vertiefung |
| typ-6-kette | nacheinander | ADS im Eingang → Asperger-Vertiefung → ADHS-Plätze → Querdenker-Gewichte |

**Messbuch:** `python3 -m edgefinder messbuch` (auch nach jedem 15-Minuten-Lauf in `data/messbuch.json`): je Gehirn Takte, Treffer, Ahnungen, Neuheit (Weltenpaar zum ersten Mal), Duplikatquote, Gegenprüfen (passt / teilweise / passt nicht, Abbrüche, Richter-Note), Fangpaare, Datentests und die Filterkaskade Takte → Treffer+Ahnung → passt → bestanden. Endpunkt wie Bauplan v1.4: bestandene Vorlauftests je 100 Takte.
