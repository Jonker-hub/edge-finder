# Wer hat schon Kreativität oder Gehirn mit KI nachgebaut?

Stand: 30.11.2026 · v0.4

Ergänzt docs/02 (Profis für KI-Forschungsagenten). Hier geht es um Versuche, die ausdrücklich **menschliche Kreativität oder das Gehirn** nachbilden.

## Übersicht

| Wer | Was | Belegt durch | Passung |
|---|---|---|---|
| Hélie & Sun 2010, CLARION / EII | Rechenmodell der 4 Phasen Vorbereitung, Inkubation, Einsicht, Prüfung; explizites + implizites Wissen parallel | Simulation trifft menschliche Versuchsdaten | mittel: bestätigt Inkubation als eigenen Prozess, aber nur kleine Rätsel |
| Kajić, Eliasmith 2017 | Neuronenmodell löst Remote-Associates-Test | menschliche Antwortmuster nachgebildet; Ergebnis: ein Prozess erzeugt, ein zweiter filtert | mittel: bestätigt Erzeugen/Filtern-Trennung |
| Thaler, Creativity Machine / DABUS | Rauschen im Netz erzeugt Ideen, ein „Mentor“ bewertet | Patentstreit, kaum unabhängige Prüfung; Kritik: Mensch wählt aus, wenige von Hand gesetzte Konzepte | niedrig, Warnbeispiel |
| DeepMind (Hassabis et al. 2017) | Experience Replay in DQN nach dem Vorbild des Hippocampus | DQN auf Atari | hoch: Replay ist Standard |
| Tadros, Bazhenov 2022 (Nature Comms) | Schlafphase für Netze: Offline-Phase mit Rauschen und Hebb-Lernen | weniger katastrophales Vergessen, alte Aufgaben kehren zurück | mittel: Prinzip passt, wirkt auf Gewichte, wir arbeiten mit Text-Gedächtnis |
| Chávez-Autor 2025, „Generative System 3“ | DMN = Ideen, Exekutivnetz = Bewertung, System 3 = Regler zwischen Erkunden und Fokus (Dopamin-Analog) | nur Konzept, kein Test | mittel: Idee „Regler“ übernehmen |
| „The Artificial Brain“ 2026 (Preprint) | kleine Modelle als Sinnesrinden, Konfliktdetektor als ACC, großes Modell als PFC nur bei Bedarf, Episoden-Gedächtnis, Schlaf-Feintuning | nur Entwurf | mittel: sehr ähnlich zu uns, aber ohne Ergebnisse |
| LLM-Gehirn-Abgleich 2026 (arXiv 2604.03480) | Vergleich von LLM-Repräsentationen mit Gehirn bei kreativen Aufgaben | Übereinstimmung mit Ruhenetz steigt mit Modellgröße und Originalität | niedrig für den Bau, interessant als Hintergrund |


## Historische und aktuelle Versuche im Detail (v0.5)

| Jahr | Projekt | Was nachgebaut | Wie | Ergebnis | Geklappt? | Lehre für uns |
|---|---|---|---|---|---|---|
| 1976 | AM (Lenat) | mathematische Entdeckung | Heuristiken erzeugen neue Begriffe, „Interessantheit“ bewertet sie | fand Primzahlen, Goldbach-Vermutung; Kritik (Ritchie & Hanna 1984): Ergebnisse überinterpretiert | teils | scheiterte daran, **neue** Heuristiken zu finden – genau unsere Irrtumsliste→Regel-Stufe |
| 1979 | BACON (Langley, Simon) | Entdeckung von Naturgesetzen aus Daten | Suche nach Konstanten und Verhältnissen in Messreihen | fand Kepler III, Ohm, ideales Gas, Coulomb wieder | ja, eng | Daten→Gesetz funktioniert, aber nur mit vorsortierten, sauberen Variablen |
| 1981– | EMI (Cope) | Stil großer Komponisten | Musik zerlegen, Muster finden, neu kombinieren | Publikum hielt EMI-Bach teils für echten Bach | ja für Stil, nein für Neues | Neukombination erzeugt Stil, keine neue Richtung |
| 1988 | Copycat (Hofstadter, Mitchell) | menschliche Analogiebildung | viele kleine parallele Prozesse; „Temperatur“ misst Ordnung und steuert Zufall rückgekoppelt | menschenähnliche Antworten in Buchstaben-Analogien | ja, Mikrowelt | Temperatur als Rückkopplung = unser Regler; parallele Suche mit Tiefe nach Aussicht = Inseln |
| 2010 | CLARION/EII (Hélie & Sun) | 4 Phasen inkl. Inkubation | explizites + implizites Wissen parallel | trifft menschliche Versuchsdaten | ja, Rätsel | Inkubation als eigener Prozess |
| 2017 | Spiking-RAT (Eliasmith-Labor) | Wortassoziation | Neuronenmodell | Erzeugen + Filtern nötig | ja, Rätsel | bestätigt Trennung |
| 2017 | DQN-Replay (DeepMind) | Hippocampus-Replay | Erfahrungen speichern, offline neu durchspielen | Standard in RL | ja | Replay lohnt |
| 2019– | DABUS (Thaler) | „Erfinder-Maschine“ | Rauschen + Mentor | Patentstreit; Mensch wählt aus | nein (umstritten) | Mensch im Loop ≠ Maschine kreativ |
| 2022 | Schlaf-Replay (Tadros, Bazhenov) | Schlaf | Offline-Phase mit Rauschen, Hebb-Lernen | weniger Vergessen | ja | Nachtlauf |
| 2024 | Doshi & Hauser (Science Advances) | LLM als Ideengeber für Menschen | Experiment mit Kurzgeschichten | einzeln kreativer, gemeinsam ähnlicher | teils | Homogenisierung → Inseln, frische Augen |
| 2025 | AlphaEvolve, Co-Scientist | wissenschaftliche Entdeckung | erzeugen + harter Prüfer | neue Mathe-Rekorde, Laborbefunde | ja | harter Prüfer entscheidet |
| 2025 | Generative System 3 | DMN + Exekutiv + Regler | nur Konzept | – | offen | Regler-Idee |
| 2026 | Lila „Value of Not Knowing“ | Außenseiter-Blick | Modelle vergessen gezielt | Ideen weit außerhalb, nur qualitativ | erste Hinweise | naive Insel |

**Muster:** Es klappt in engen Welten mit klarem Bewerter (BACON, Copycat, AlphaEvolve). Es scheitert oder wird überschätzt, wo Menschen die Ausgabe deuten (AM, DABUS) oder wo nur Stil kopiert wird (EMI). Allgemeine menschenähnliche Kreativität hat niemand gebaut.

Quellen: Langley 1979 IJCAI; Lenat & Brown 1984 AI Journal; Ritchie & Hanna 1984 AI 23(3):249; Mitchell & Hofstadter 1990 (Copycat Temperatur), escholarship.org/uc/item/67q1n5nz; Hofstadter „Sounds like Bach“; Doshi & Hauser 2024 Sci Adv 10:eadn5290.


## Fertige Tools und Code-Projekte: „Gehirn aus LLMs“ (v0.6)

### Gemessen und veröffentlicht

| Projekt | Was | Gehirn-Vorbild | Ergebnis | Code | Passt zu Element |
|---|---|---|---|---|---|
| MAP (Microsoft Research, Nature Communications 2025) | Planung aus mehreren LLM-Modulen: Zerleger, Akteur, Monitor, Vorhersager, Bewerter, Orchestrator | Teilregionen des präfrontalen Kortex (z. B. ACC = Konflikt-Monitor) | deutlich besser als CoT, Debatte, Tree-of-Thought; Turm von Hanoi 74 % statt ~11 % zero-shot; klappt auch mit kleineren Modellen | Paper offen | 4 Erklären + 5 Prüfen |
| HippoRAG (Ohio State, NeurIPS 2024) | Langzeitgedächtnis: LLM baut Wissensgraph, Personalized PageRank findet Verbindungen | Hippocampus-Index-Theorie | besser bei Mehrschritt-Fragen; 10–20× billiger, 6–13× schneller als iteratives Suchen | github.com/OSU-NLP-Group/HippoRAG | 3 Anomalie-Archiv (Verbindungen über Branchen) |
| Letta Sleep-time Agents (Letta/MemGPT, UC Berkeley 2025) | Hauptagent + Schlaf-Agent teilen Gedächtnis; Schlaf-Agent ordnet im Hintergrund um | Schlaf / Konsolidierung | ~5× weniger Rechenaufwand bei gleicher Genauigkeit | github.com/letta-ai/sleep-time-compute | 7 Nachtlauf |
| Generative Agents (Stanford 2023) | Gedächtnisstrom + Reflexion | episodisches Gedächtnis | glaubwürdigeres Verhalten (nicht Richtigkeit) | offen | 6 Abruf-Formel |
| Thousand Brains / Monty (Numenta-Stiftung) | sensomotorisches Lernen wie im Neokortex | kortikale Säulen | frühes Stadium, Objekterkennung | MIT, github.com/thousandbrainsproject/tbp.monty | kaum (kein LLM, Robotik) |

### Hobby- und Indie-Projekte (keine Messungen, nur Ideenquelle)

- Agent-Brain-Hub: 13 Hirnregionen als Gedächtnis für Agenten, Wach/Schlaf-Schleifen, Live-Visualisierung, MCP-Anschluss.
- DMN-Agent: Dreifach-Netz (Ruhenetz, Exekutivnetz, Salienz), Schlaf-Konsolidierung.
- Lethe (Rust): Kortex, Hippocampus, Hirnstamm und Ruhenetz als kooperierende Prozesse, bemerkt Dinge selbst.
- ACMS / Agent Brain: Wahrnehmung, Vorhersage, Traum-Konsolidierung.
- Bionic Brain Chain: 5 Regionen-Agenten als Kette mit Faktenprüfer.

**Fazit:** Bausteine gibt es fertig (Gedächtnis, Schlaf, Planungs-Module). Ein System, das diese Bausteine für **Kreativität und neue Ideen** kombiniert und an echten Ergebnissen misst, gibt es nicht.

## Neuer Hirnbefund für docs/01

Luchini, Beaty et al. 2025 (Cerebral Cortex): Mit verdecktem Neurofeedback wurde die Kopplung zwischen Ruhenetz (mediale Stirn) und Kontrollnetz (seitliche Stirn) trainiert. Ergebnis: erster kausaler Beleg, dass diese Kopplung die kreative Leistung steigert. Stichprobe klein (n = 15 in der Hauptgruppe). Beweislage für Baustein B steigt damit von „nur Korrelation“ auf „erste kausale Hinweise“.

## Was niemand gemacht hat (unsere Lücke)

Alle Gehirn-Nachbauten der Kreativität sind entweder kleine Rätselmodelle (CLARION, Kajić) oder Konzepte ohne Test (GS-3, Artificial Brain). Die erfolgreichen KI-Systeme (AlphaEvolve, Co-Scientist) haben einen harten Prüfer, berufen sich aber kaum auf das Gehirn.
Unsere Kombination ist offen: Gehirn-inspirierte Bausteine, **jeder einzeln per A/B-Test auf echten Daten geprüft**.

## Was wir übernehmen

1. **Regler zwischen Erkunden und Fokus** (GS-3, Dopamin-Analog): Das Erkundungsbudget ist nicht fest, sondern steigt, wenn die Trefferquote sinkt oder alle Inseln ähnliche Erklärungen liefern.
2. **Erzeugen und Filtern als getrennte Prozesse** (Kajić, CLARION): bestätigt E2.
3. **Inkubation als paralleler, impliziter Prozess** (CLARION): Nachtlauf arbeitet unabhängig vom Tagesbetrieb.
4. **Replay** (DeepMind, Tadros): bestätigt Element 7.
5. **Warnung** (DABUS, Konzeptpapiere): Gehirn-Begriffe auf KI kleben beweist nichts. Nur der Test zählt.

## Quellen

- Hélie & Sun 2010, Psychol. Rev. 117(3):994–1024, doi:10.1037/a0019532
- Kajić et al. 2017, Front. Psychol. 8:99, doi:10.3389/fpsyg.2017.00099
- Walsh, Nature 2022 (Kritik an DABUS), cgi.cse.unsw.edu.au/~tw/naturemigw2022.pdf
- Hassabis et al. 2017, Neuron, doi:10.1016/j.neuron.2017.06.011
- Tadros et al. 2022, Nat. Commun., doi:10.1038/s41467-022-34938-7
- Chávez-Autor 2025, Front. AI, doi:10.3389/frai.2025.1654716
- Luchini et al. 2025, Cereb. Cortex 35(4):bhaf065, doi:10.1093/cercor/bhaf065
- arXiv 2604.03480 (LLM-Gehirn-Abgleich bei kreativem Denken)
