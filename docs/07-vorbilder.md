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
