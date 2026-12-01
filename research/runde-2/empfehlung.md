# Empfehlung Runde 2: Was wir zuerst bauen und was wir weglassen

Stand 01.12.2026. Grundlage: `mechanismen.md`, `evidenz.csv`, `ki-systeme.csv`. Die Noten stehen in Klammern.

**Kernbefund.** Verlässliche Entdeckungen gibt es nur, wenn ein strenger Prüfer existiert, den der Generator nicht beeinflussen kann (B1.1 A, B6 B). Bei Zeitreihen ist dieser Prüfer verrauscht, und Scheinfunde sind der Normalfall (D1.1 A, B8 D). Deshalb kommt zuerst der Prüfer, dann die Kreativität.

## Fünf Bausteine in dieser Reihenfolge

1. **Registrierung + Ledger + versiegelter Hold-out.**
   - Jede Hypothese wird *vor* dem Test als deklarative Vorhersage ins Ereignis-Log geschrieben, Abbrüche eingeschlossen.
   - Zeitliche Aufteilung mit Embargo; der Hold-out wird je Hypothese genau einmal geöffnet.
   - Der Prüfer liegt außerhalb der Reichweite der Agenten (nur lesen, Hashes).
   - Ohne Versuchszähler ist keine Korrektur möglich (D2, D3). Agenten tricksen Prüfer aus (B6 B).
2. **Vorlauftest mit Mehrfachtest-Kontrolle.**
   - Prewhitening, dann Residuen-Kreuzkorrelation (D1.2 A).
   - Max-T-Nullverteilung aus Surrogaten über alle Paare × Lags (D1.5 A).
   - Negativkontrollen; Clark-West/Clark-McCracken im Hold-out (D2.1 A, nicht geschachtelt).
   - Power-Gate und MinBTL-Budget: Mit 5 Jahren Wochendaten sind nur |r| ≳ 0,32 nachweisbar (D3 B).
3. **Zufallsgenerator-Kontrolle.** Jede LLM-Komponente muss gegen Vorhersagen bestehen, die zufällig aus derselben Grammatik erzeugt werden. Ohne diesen Arm ist kein Erfolg interpretierbar. Diese Kontrolle fehlt in der Literatur zu KI-Alpha-Mining durchgehend (B8 D).
4. **Neuheit im Verhaltensraum + Mindestkriterium + MAP-Elites-Archiv.**
   - Neuheit = k = 15-Abstand der *Signalreihen* zum Archiv, Fehlschläge eingeschlossen. Duplikate werden vor dem teuren Test verworfen.
   - Je Zelle (Branchenpaar × Vorlauf × Mechanismus) bleibt nur die beste Hypothese.
   - Begründung: C1 B, C4.1 B, Neuheitsfilter B9.1 B. Für LLM-Hypothesen selbst gilt nur C (A1), deshalb mit A/B-Test einführen.
5. **Verbinder-Experiment gegen starres Denken.**
   - Gezielter Abruf gegen + Zufallspartner aus fremder Branche (mittleres Ähnlichkeitsband) gegen + Triggering (Nachbarn bestätigter Paare).
   - Die Evidenz ist schwach (A2 C, A5 C). Deshalb als dreiarmiger A/B-Test mit festem Budget und Abbruchregel, nicht als Grundannahme.
   - Danach optional: ACT-R-Abruf mit d = 0,5 im Archiv (A6 B) und Inseln (C).

## Weglassen oder zurückstellen

- **LLM-Neuheitsurteil als Belohnung** (C3 D) und **Textabstand als Hauptmaß** (C2 D). Höchstens als Filter „schon bekannt?“ einsetzen.
- **„Mehr Rauschen / höhere Temperatur = kreativer“** (A4 C/D, Temperatur C). Nur als Dosis-Wirkungs-Test, Startwert niedrig.
- **Schlaf-Analogie (N1/REM) als Begründung für den Replay** (A7 D). Den Replay nur als Inkubation gegen eine Pausen-Kontrolle testen.
- **Detail-Agent nach Autismus-Theorien** (A8 D). Höchstens später als Ingenieurshypothese.
- **End-to-End-„KI-Wissenschaftler“, Turnier/Elo als Qualitätsmaß** (B3 D, B9 C).
- **Pauschale t > 3-Hürde aus der Finanzliteratur** (D1.7 D). Die Hürde folgt aus der eigenen Versuchszahl.
- **Deflated Sharpe/PBO als alleiniges Kriterium** (C, nur eine Autorengruppe). Nur ergänzend für Handelsregeln.
- **MVT-gesteuerte Gedächtnissuche** (A3 D). Ein einfacher Zufallsweg mit Clustern genügt, bis ein A/B-Test etwas anderes zeigt.

## Erster Meilenstein

Bausteine 1–3 auf Pegelonline und SMARD (2015–2026, wöchentlich) gegen den naiven Arm (Niveau-Korrelation, p < 0,05).
- Erfolgskriterium: Bestätigungsrate im Hold-out mindestens 10 Prozentpunkte höher, Negativkontroll-Fehlalarm ≤ 5 %.
- Erst danach kommen die Bausteine 4–5 dazu, jeweils als A/B-Test gegen den Zufallsarm.
