# Empfehlung Runde 3: Fünf Änderungen am Bauplan v1.2

Stand 04.12.2026 · Grundlage: `funde.csv` (161 geprüfte Zeilen) und `vergleich.md` · Noten in Klammern · DOIs in `funde.csv`.

**Kernbefund.** Unseren Aufbau (getrennte Welten verbinden, Treffer auswählen, Unsinn aussortieren) gibt es schon mehrfach: LBD, BISON, Analogy Mining, LLM-Ideensysteme. Keines dieser Systeme hat seinen Nutzen gegen einen Zufallsarm *und* an einem prospektiven Endpunkt gezeigt. Wo das geprüft wurde, schrumpfte der Vorteil oder verschwand (S10 C, B13 C, O18 D). Die Runde-2-Reihenfolge (Ledger, Hold-out, Zufallsarm zuerst) bleibt deshalb richtig. Die fünf Änderungen betreffen den Takt und die Sicherungen.

## Die fünf Änderungen in dieser Reihenfolge

1. **Treffpunkt: Nullmodell statt der Zählschwelle „≥ 3 gemeinsame Merkmale“** (Takt Schritt 5, Merkmale).
   - Gezählt wird nur der Überschuss gegenüber permutierten Merkmalen mit gleicher Häufigkeit, als z-Wert. Dazu kommt eine Pflicht-Baseline „Popularität/gemeinsame Nachbarn“ und eine Stoppliste für Allerwelts-Merkmale („Nachfrage“, „Risiko“).
   - Belege: Hetionet, 10.7554/eLife.26726 (L15 C); Hub-Verzerrung, 10.1093/bib/bbac279 (L23 C); Leckage, 10.1609/aaai.v32i1.11573 (L24 B); Scheinbrücken Biologie × Finanzen (B04 C).
   - Für die Zahl 3 gibt es keine Quelle.
   - *A/B:* Schwelle 3 gegen Nullmodell-z gegen Zufall. Endpunkt: bestandene Vorlauftests im Hold-out je 100 Treffpunkte.
2. **Sicherungen umbauen: Richter kalibrieren statt Rituale** (Sicherungen 3–7).
   - (a) Ankläger und Verteidiger werden zu 3–5 unabhängigen Richtern. Ihre Urteile werden als Wahrscheinlichkeiten gemittelt, ohne Debatte (P23 B, P24 B: Debatte nicht besser als Self-Consistency bei gleichem Budget; P02 C: −61 % Fehler durch Mitteln).
   - (b) Jedes Paar in beiden Reihenfolgen und mit vertauschten Weltnamen vorlegen. Der Richter ist ein anderes Modell als der Erzeuger (10.48550/arXiv.2306.05685, P19 B; B24 B).
   - (c) Fangpaare mit periodischen Blöcken hoher Fangquote und Rückmeldung einsetzen; sonst steigt die Verpasserquote (10.1037/0096-3445.136.4.623, P13 B). Dazu kommen Fehler, die *in* echten Paaren versteckt sind (P16 B), und eine Null-Analogie (P21 C).
   - (d) ACH und Pre-mortem bleiben nur als Variante bis zum A/B-Nachweis (P03 D, P08 D). „Gegenteil bedenken“ bleibt (P10 B).
3. **Partnerwahl zweistufig, mit getrennten Rollen** (Takt Schritt 3, Merkmale, Erinnerung).
   - Stufe 1 holt billig etwa 20 Kandidaten über einen Vektor aus Zweck, Mechanismus, Form und Zeit. Stufe 2 macht den Strukturabgleich nur für diese Kandidaten.
   - Belege: MAC/FAC 10.1207/s15516709cog1902_1 (B10 B); Vergleich mit Rollen-Fokus, d = 0,50 (B12 B); Analogy Mining 46 % vs. 37 % Zufall (B13 C).
   - *A/B:* zweistufig gegen das heutige 2 + 1 + 1 bei gleichem Rechenbudget.
4. **Weite-Regler: Distanz randomisieren und nach den Spitzen bewerten** (Arbeitsraum, Lernen).
   - „Je ferner, desto besser“ ist widersprüchlich (B15 D, B16 D, B17 C). Ferne Kombinationen erhöhen vor allem die Streuung (R01 C, R07 D).
   - Der Zufallsgast wird pro Takt zufällig einer von drei Distanzstufen zugeteilt (nah, mittel, fern).
   - Ausgewertet wird die Top-5-%-Vorlaufstärke je Stufe, nicht der Mittelwert. Das Lernen (Station 6) stellt den Regler erst nach diesem Vergleich nach.
5. **Vorab-Urteil gegen Datentest messen; Vielfalt zwischen Agenten messen** (Log, Lernen, Gehirntypen).
   - Je Agent, Gehirntyp und Biografie werden geloggt: Richter-Note, Neuheit, Duplikatquote und später das Datentest-Ergebnis.
   - Grund: KI-Ideen wirken vorab neuer und verlieren bei der Umsetzung (10.48550/arXiv.2506.20803, S07 C). LLM-Richter bewerten Neuheit falsch (S08 C, S06 C). KI senkt die Vielfalt (S23 B, g = −0,86).
   - Damit wird G6 messbar. Auch die Größe des Arbeitsraums wird Variante (3/5/10); die 5 ist nicht belegt (K08 C, K22 B).

## Auf keinen Fall

- **Erfolg über Wiederentdeckung, LLM-Neuheitsurteil oder Elo messen.** Das ist zirkulär und täuschbar: Eine Konstantantwort erreichte 86,5 % Gewinnrate (L19, L21, S08, P21). Es zählt nur der versiegelte Hold-out.
- **Den besten Begriff aus vielen ohne Korrektur nehmen.** Die Google-Trends-Strategie mit „debt“ (+326 %) ist ein Data-Snooping-Fall (10.1038/srep01684, O18 D).
- **Das LLM den fernen Partner selbst wählen lassen** (S15 C). Ein Treffen zweier Welten ist dabei kein Qualitätssignal: LLMs bilden ohnehin 47–64 % Brücken-Ideen (S19 C).
- **GWT/LIDA oder Cogitate als Beleg für den Arbeitsraum anführen** (K03 D, K01/K02 D).
- **Selbstkorrektur oder Debatte ohne externes Signal als Prüfer einsetzen.** Bei CommonsenseQA fiel die Trefferquote durch Selbstkorrektur von 75,8 auf 41,8 (P24 B).

**Beweislage.** Schwach. Keine der fünf Änderungen stützt sich auf eine Note A. Die Änderungen 1 und 4 beruhen überwiegend auf C. Die Änderungen 2, 3 und 5 stützen sich teils auf B, doch der Nutzen im System ist auch dort nur C. Deshalb wird jede Änderung als A/B-Test mit festem Budget eingeführt (G6, G7), nicht als neue Grundannahme.
