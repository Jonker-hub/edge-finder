# Profis: Was sie gemacht haben, was rauskam, was zu uns passt

Stand: 29.11.2026 · Version v0.2

Passung = wie gut der Ansatz zu **unserem** Problem passt: neue Informations-Edges finden, Rohdaten aus vielen Branchen, Prüfung per Daten-Backtest statt Labor.

| Ansatz | Passung | Was wir übernehmen |
|---|---|---|
| Si et al. – Ideation-Execution-Gap | ●●● Warnung | Ideen nie nach „neu klingend“ bewerten, nur nach Ausführung |
| AlphaEvolve (DeepMind) | ●●● | Evolutionsschleife nur dort, wo ein Automat bewertet |
| Reflexion | ●●● | Lektion nach jedem geprüften Ergebnis in Textform |
| ExpeL | ●●● | Fehler/Erfolg-Paare vergleichen → Regeln destillieren |
| Co-Scientist (Google) | ●●○ | Turnier/Debatte nur für die Rangfolge vor dem Test |
| Generative Agents | ●●○ | Abruf nach Aktualität × Wichtigkeit × Relevanz |
| Lauren Tan (poteto) | ●●○ | Korrekturen in feste Checks gießen |
| Karpathy | ●●○ | System-Prompt-Learning, Entropie gegen Kollaps |
| Clune / Stanley | ●○○–●●○ | „Interessant UND lernbar“ als Filter, Neuheitssuche |
| Sakana AI Scientist | Negativbeispiel | Kein End-to-End-Schreiben ohne harte Prüfung |

---

## 1. Si, Hashimoto & Yang – Ideation-Execution-Gap (Stanford)

**Was:** 2024 fanden sie, dass LLM-Forschungsideen von Experten als *neuer* bewertet wurden als menschliche Ideen. 2025 ließen sie 43 Forschende zufällig zugeteilte Ideen umsetzen (je über 100 Stunden, 4-seitiges Paper), blind begutachtet.
**Ergebnis:** Nach der Ausführung verschwand der Vorsprung der KI-Ideen. Eine Folgestudie zu VWL-Forschung (arXiv 2604.03338) schreibt ca. 71 % des Qualitätsabstands der Idee zu, 29 % der Ausführung.
**Kritik:** NLP-Ideen, ein Modell (Claude 3.5 Sonnet), kleine Stichprobe.
**Passung:** Sehr hoch, als Warnung. Unser eigener Blindtest bewertete auch „Neuheit“ ohne Ausführung. Das ist genau der Fehler, den diese Studie zeigt. Ihre eigene Folgerung (arXiv 2601.14525): Bewertung in die Ausführung verlagern.
**Übernahme:** Jede Idee braucht einen automatischen Test auf echten Daten, bevor sie zählt.

## 2. AlphaEvolve (Google DeepMind, Mai 2025)

**Was:** LLM schlägt Code-Änderungen vor, ein **automatischer Bewerter** misst, die besten Varianten werden weiterentwickelt.
**Ergebnisse:** 4×4-Matrixmultiplikation (komplex) mit 48 statt 49 Multiplikationen, erstmals besser als Strassen 1969. Rechenzentrums-Heuristik holt im Schnitt 0,7 % der weltweiten Google-Rechenleistung zurück, über ein Jahr produktiv. Gemini-Kernel 23 % schneller, Training 1 % kürzer. Ablation: Ohne mitentwickelte Prompts geht es langsamer voran.
**Kritik:** Funktioniert nur, wo eine Zahl automatisch und billig berechnet wird. Für offene Fragen ohne Bewerter nicht anwendbar.
**Passung:** Hoch für zwei Teile: (a) Detektor-Code verbessern (Treffer auf bekannten Fällen = Zahl), (b) Signal-Formeln an Backtest-Kennzahl optimieren. Niedrig für die Ideenfindung selbst.

## 3. Reflexion (Shinn et al., NeurIPS 2023)

**Was:** Agent bekommt Rückmeldung (Zahl oder Text), schreibt eine kurze Reflexion „was lief falsch, was nächstes Mal anders“ in ein Episoden-Gedächtnis, nächster Versuch liest das.
**Ergebnisse:** Deutliche Verbesserungen über Programmieren, Entscheidungsaufgaben und Reasoning; im Paper z. B. 91 % pass@1 auf HumanEval gegenüber 80 % für GPT-4 damals.
**Kritik:** Hängt am Feedback-Signal. Wenn das Signal selbst erzeugt ist (KI bewertet sich), kann es Fehler verfestigen.
**Passung:** Sehr hoch, weil wir ein **externes** Signal haben: Ist die vorhergesagte Datenbewegung eingetreten? Ja/Nein ist nicht verhandelbar.

## 4. ExpeL (Zhao et al., AAAI 2024)

**Was:** Drei Stufen: (1) Erfolge und Misserfolge sammeln, (2) Paare „gleiche Aufgabe, einmal gescheitert, einmal geklappt“ vergleichen und daraus allgemeine Einsichten formulieren, (3) bei neuen Aufgaben Einsichten + ähnliche Fälle abrufen.
**Ergebnis:** Leistung steigt stetig mit gesammelter Erfahrung, auch Übertragung auf neue Aufgaben.
**Kritik:** Getestet in überschaubaren Umgebungen (Web-Shopping, Haushalts-Simulation), nicht in verrauschten Märkten.
**Passung:** Sehr hoch. „Erfahrung = Liste der Irrtümer“ ist im Kern ExpeL-Stufe 2.

## 5. Co-Scientist (Google, Nature 19.05.2026)

**Was:** Mehrere Agenten: erzeugen, kritisieren, debattieren, im Elo-Turnier ranken, weiterentwickeln.
**Ergebnisse:** Wirkstoff-Umnutzung für akute myeloische Leukämie, im Labor (in vitro) bestätigt. Leberfibrose: Stanford-Forscher Peltz testete 3 KI-Vorschläge gegen 2 eigene; zwei KI-Kandidaten reduzierten Fibrose, keiner seiner eigenen.
**Kritik:** Biomedizin mit teurer Laborprüfung; die Vorschläge bauen auf viel Literatur, also eher Neukombination bekannten Wissens.
**Passung:** Mittel. Das Turnier ist nützlich, um aus 100 Erklärungen die 5 testwürdigsten zu wählen. Unser Test ist aber billig (Backtest), also lieber mehr testen als länger debattieren.

## 6. Generative Agents (Park et al., UIST 2023)

**Was:** Gedächtnisstrom mit Zeitstempel. Abruf = gewichtete Summe aus Aktualität (Zerfall 0,995 pro Stunde), Wichtigkeit (KI-Rating) und Relevanz (Embedding-Ähnlichkeit). Reflexion, sobald die Summe neuer Wichtigkeit eine Schwelle überschreitet.
**Ergebnis:** Ablation: Beobachtung, Planung und Reflexion tragen jeweils kritisch zur **Glaubwürdigkeit** bei.
**Kritik:** Gemessen wurde Glaubwürdigkeit durch Menschen, nicht Richtigkeit. Spätere Arbeit (arXiv 2605.17625) nennt die Heuristik für wissenschaftliche Genauigkeit unzureichend.
**Passung:** Mittel. Die Abruf-Formel übernehmen, aber „Wichtigkeit“ nicht von der KI schätzen lassen, sondern aus Überraschung und Testergebnis berechnen.

## 7. Lauren Tan (poteto), Karpathy, Poetiq (aus früherer Recherche)

- **Tan:** Wiederkehrende Korrekturen werden zu deterministischen Checks; die meisten Tokens gehen in Verifikation. Passung: hoch für unseren Prüfer.
- **Karpathy:** „System Prompt Learning“ (Lektionen als Text statt Gewichte), Modellkollaps vermeiden durch Entropie. Passung: hoch für das Erfahrungsgedächtnis.
- **Poetiq:** Meta-System erzeugen → kritisieren → verfeinern → verifizieren, Spitze bei ARC-AGI-2. Passung: mittel, ARC hat eindeutige Lösungen, wir nicht.

## 8. Clune (OMNI, OMNI-EPIC) und Stanley (Novelty Search)

**Was:** Ein Sprachmodell als „Modell menschlicher Interessantheit“ wählt Aufgaben, die lernbar **und** interessant sind, statt kleiner Varianten.
**Ergebnis:** Besser als reine Lernfortschritts-Auswahl in offenen Umgebungen.
**Kritik für uns:** „Interessant nach menschlichem Maßstab“ ist genau das, was zu bekannten Mustern führt (LLM-Homogenität).
**Passung:** Teilweise. Den Filter „lernbar“ (= in unseren Daten prüfbar) übernehmen; „interessant“ lieber aus Überraschung in den Daten messen.

## 9. Sakana AI Scientist (Negativbeispiel)

**Was:** Ideen → Experimente → Paper → Review, komplett automatisch, ca. 15 $ pro Paper.
**Unabhängige Prüfung (Beel, Kan, Baumgart 2025):** kritische Mängel, u. a. unzureichende Literaturrecherche, Experimente auf einem einzigen kleinen Datensatz, Reviews ohne Tiefe. Oberflächlich kaum von Menschen zu unterscheiden.
**Lehre:** Glatte Texte täuschen. Ohne harte externe Prüfung entsteht plausibler Unsinn.

## 10. Weitere Labs (v0.3)

- **FunSearch (DeepMind, Nature 2024):** LLM + Bewerter + Inselmodell; die Hälfte der schwächsten Inseln wird regelmäßig gelöscht und mit dem besten Programm einer starken Insel neu gestartet. Übertraf bekannte Bestwerte bei offenen Mathe-Problemen. Passung hoch: Inseln gegen Mustermonotonie.
- **Lila Sciences (Stanley, Lehman, Nov 2026):** These: Skalieren allein macht KI nicht kreativ. „Value of Not Knowing“: Modelle, die ein Gebiet gezielt vergessen, erzeugen Ideen weit außerhalb der Basis; ein nur per Prompt „naives“ Modell weicht kaum ab. Bisher nur qualitative Ergebnisse. „Creative Priming“: aus dem Prozess lernen statt aus fertigen Ergebnissen. Passung hoch, aber echtes Vergessen braucht Training.
- **Sakana RSI Lab / Darwin Gödel Machine (mit Clune, ICLR 2026):** Archiv sich selbst umschreibender Agenten, empirisch statt beweisbar verbessert. Passung mittel: Archiv-Idee ja, Selbstumbau später.
- **Einstellung-Effekt (Bilalić et al. 2008):** Vertraute Lösung senkte Schachmeister auf das Niveau von Spielern drei Standardabweichungen schwächer. Grund, warum Erfahrung allein nicht reicht.

---

## Gesamtbild

Alle erfolgreichen Systeme haben **einen harten, externen Bewerter**: Labor (Co-Scientist), Code-Messung (AlphaEvolve), Testfälle (Reflexion). Die gescheiterten oder überschätzten (Sakana, LLM-Ideen ohne Ausführung) bewerten weich.
Für uns heißt das: Der Daten-Backtest ist das wichtigste Bauteil. Kreativität ohne ihn ist wertlos.

## Quellen

- Si, Hashimoto, Yang 2025, arXiv 2506.20803 (ICLR 2026); Si et al. 2026, arXiv 2601.14525; arXiv 2604.03338
- AlphaEvolve: deepmind.google Blog 14.05.2025
- Shinn et al. 2023, arXiv 2303.11366
- Zhao et al. 2024, arXiv 2308.10144
- Gottweis et al. 2026, Nature; DeepMind-Blog 19.05.2026; IEEE Spectrum
- Park et al. 2023, arXiv 2304.03442
- Zhang, Lehman, Stanley, Clune 2023, arXiv 2306.01711; Faldor et al. 2024, arXiv 2405.15568
- Beel, Kan, Baumgart 2025, arXiv 2502.14297
