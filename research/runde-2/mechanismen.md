# Runde 2: Mechanismen gegen starres Denken, KI-Entdeckungssysteme, Neuheit, Vorlauf-Prüfung

Stand: 01.12.2026. Protokoll: docs/06 (Noten A–D, Prüfung durch getrennten Agenten).
Belege: `evidenz.csv` (458 Zeilen, 348 DOIs). Systemvergleich: `ki-systeme.csv` (24 Systeme). Kurzfassung: `empfehlung.md`.

## Methodik

1. **Recherche:** fünf getrennte Recherche-Agenten (A1–4, A5–8, Teil B, Teil C, Teil D).
2. **Zentrale DOI-Prüfung:** CrossRef bzw. arXiv-API, seriell. Alle 348 DOIs lösen auf, der Erstautor passt in allen Fällen. Sechs Jahresangaben weichen ab (Online- vs. Druckjahr, Fleming-Nachdruck 1980). 16 Zeilen haben keine DOI (Buch, Blog, GitHub, eigene Rechnung) und sind markiert.
3. **Inhaltsprüfung (Schritt 6):** fünf unabhängige Prüf-Agenten. Sie haben alle 435 Ausgangszeilen mindestens gegen das Abstract geprüft, die tragenden Zeilen gegen den Volltext.
   - 129 Zeilen korrigiert, 23 Gegenbefund-Zeilen ergänzt.
   - Alle Notenänderungen waren Abwertungen.
   - Das Ergebnis jeder Prüfung steht in der Spalte `pruefung`.
4. **Noch nicht geprüft:** 80 Zeilen tragen einen Vermerk „[nicht geprüft]“ (ganz oder teilweise), meist wegen gesperrter Volltexte.

Für KI- und Methodenaussagen gilt die angepasste Skala aus Runde 1:
- A: konsistent über mehrere unabhängige Arbeiten;
- C: Einzelarbeit oder Herstellerangabe;
- dieselbe Autorengruppe zählt nicht als unabhängig;
- Theorien ohne eigenen Test erhalten „–“.

## Überblick

| Punkt | Note | Kern in einem Satz |
|---|---|---|
| A1 Novelty Search / QD | B (Simulation), **C für LLM-Ideen** | Neuheitssuche schlägt Zielsuche nur bei trügerischen Zielen mit niedrigdimensionalem, passendem Verhaltensdeskriptor. |
| A2 Adjacent possible | C | Das Urnenmodell passt zu stilisierten Fakten; das ist kein Kausalbeleg, und die Neuheitsmaße sind schwach validiert. |
| A3 Gedächtnis als Futtersuche | C/D | Gebündelte Suche mit Sprüngen ist robust; ob die Sprünge strategisch (MVT) oder zufällig ausgelöst werden, ist offen. |
| A4 Stochastische Resonanz | C | Sensorisch belegt; bei Ideensuche nicht belegt; Rauschen schadet Nicht-ADHS-Gruppen leicht. |
| A5 Serendipität | C | Nur „mehr Begegnungen → mehr Zusammenarbeit“ ist kausal belegt; der „vorbereitete Geist“ beruht nur auf Fallstudien und Fragebögen. |
| A6 Vergessen/ACT-R | B | d = 0,5 und s = 0,25 sind brauchbare Startwerte. Abruf stärkt das Behalten (g ≈ 0,5, A). Für Überraschung und Emotion gibt es nur g/d-Werte, keine belastbaren Prozentzahlen. |
| A7 Schlaf-Replay → Kreativität | D | Replay für das Gedächtnis: B. Für Kreativität widersprüchlich; die vorregistrierte N1-Studie stützt die Hypothese nicht. |
| A8 Autistische Wahrnehmung | D | Bayes-Theorien sind empirisch widersprüchlich; kein Kreativitätsvorteil (vorregistriert, N = 352). |
| B KI-Entdeckungssysteme | B bis D | Erfolge gibt es nur mit exaktem, billigem Prüfer. Bei Finanz-/Zeitreihen-Entdeckung ist die Evidenz widersprüchlich (D). |
| C Neuheit messen | B (Verhalten), D (Text/LLM-Urteil) | Neuheit im Verhaltensraum plus Mindestkriterium ist am besten gestützt; Textabstand und LLM-Neuheitsurteile sind unzuverlässig. |
| D Vorlauf prüfen | B (Bausteine teils A) | Prewhitening, eine max-T-Nullverteilung über alle Paare × Lags, Hold-out und Versuchszählung. 5 Jahre Wochendaten reichen nur für \|r\| ≳ 0,32. |

Note A erreichen nur sechs Einzelaussagen:
- A6.9 Testeffekt;
- B1.1 LLM-Evolution findet bei exaktem Prüfer verifizierbar Besseres (eng gefasst);
- D1.1 Scheinkorrelation bei Niveaus;
- D1.2 Prewhitening hält den Fehler 1. Art;
- D1.5 FWER/FDR-Korrektur;
- D2.1 Reality Check/SPA/StepM, nur für nicht geschachtelte Vergleiche.

---

# Teil A – Mechanismen gegen starres Denken

## A1 Novelty Search und Quality-Diversity – Note B (Simulation) / C (Übertragung auf LLM-Ideen)

**Kurzfazit.** Neuheitssuche ist der Zielsuche überlegen, wenn das Ziel trügerisch ist, also lokale Fitness in Sackgassen führt. Zusätzlich muss der Verhaltensdeskriptor niedrigdimensional sein und mit dem Nutzen zusammenhängen. Das ist in Labyrinthen, bei Laufrobotern und in Atari gezeigt (Lehman & Stanley 2011, 10.1162/EVCO_a_00025; Mouret & Doncieux 2012, 10.1162/EVCO_a_00048).
- Asymptotisch verhält sich Neuheitssuche wie gleichverteilte Zufallssuche im Verhaltensraum (Doncieux et al. 2019, 10.1145/3321707.3321752).
- Bei großem oder falschem Deskriptor verliert sie ihren Vorteil (Kistemaker & Whiteson 2011; Pugh et al. 2016).
- Mouret & Doncieux 2012 fanden allerdings eine generische Distanz ebenso wirksam wie handgebaute Deskriptoren.
- Mischformen aus Neuheit und Qualität (NSLC, MAP-Elites, Minimalkriterium, Go-Explore) sind am robustesten. Ihre Belege stammen aber aus *einem* verbundenen Autorennetz (Lehman/Stanley/Clune/Mouret), daher Note C (A1.3).

**Wann schlägt Neuheit das Ziel nicht?**
- bei glatten Zielen;
- bei hochdimensionalem Verhalten ohne gelernten Deskriptor;
- in allen Domänen außerhalb von Simulation und Robotik (dort nicht getestet).

**LLM-Übertragung (C).** QDAIF, OMNI, ELM, LLMatic und Rainbow Teaming nutzen jeweils eigene Benchmarks; keine Arbeit ist unabhängig repliziert. FunSearch ist zielgerichtet (strenger Evaluator plus Inseln) und keine Neuheitssuche.

**Wichtigster Gegenbefund für Ideen.** Si et al. 2024 (49 Ideen-Schreibende, 79 Gutachtende, nicht vorregistriert; 10.48550/arXiv.2409.04109) fanden LLM-Ideen neuer (5,64 vs. 4,84). In der vorregistrierten Umsetzungsstudie (Si et al. 2025, N = 43; 10.48550/arXiv.2506.20803) fallen die LLM-Ideen nach der Umsetzung signifikant stärker ab. Der direkte Vergleich nach der Umsetzung ist aber nicht signifikant, die Haupthypothese also nicht bestätigt.

**Homogenisierung.** LLM-Hilfe macht Ergebnisse einander ähnlicher (Doshi & Hauser 2024, vorregistriert, 293 Schreibende; Metaanalyse de Rooij & Biskjaer 2026: kleiner, signifikanter Effekt, nur Abstract geprüft).

**Gegenbelege.** Kistemaker 2011 und Pugh 2016 (Deskriptor-Abhängigkeit); Doncieux 2019 (Zufallssuche); Cuccu & Gomez 2011 [Inhalt nicht geprüft]; Si 2025; Doshi 2024.

**Was wir bauen sollten.**
- **Hypothesen-Archiv als grobes MAP-Elites-Gitter** mit höchstens ~500 Zellen. Achsen: Branchenpaar × Vorlauf-Bucket × Mechanismustyp. Je Zelle bleibt nur die beste Hypothese (lokale Konkurrenz).
- **Zugang nur mit Mindestkriterium** (siehe C4).
- **A/B-Test.** Arm A rein zielgerichtet (höchster Kritiker-Score), Arm B mit QD-Archiv. Gleiches LLM-Budget, Walk-Forward auf Pegelonline/SMARD/Steam, blinder Prüfer.
  - Messgröße: Zahl *distinkter* Hypothesen (verschiedene Zellen), die den Out-of-Sample-Vorlauftest bestehen; dazu die Placebo-Trefferquote auf permutierten Reihen.
  - Abbruch: B wird verworfen, wenn es nach zwei Runden keine 20 % mehr distinkte Treffer liefert oder die Placebo-Quote über der von A liegt.

## A2 „Adjacent possible“ / korrelierte Neuheiten – Note C

**Kurzfazit.** Kauffmans Begriff ist eine Theorie ohne eigenen Test (–). Das Urnenmodell mit Triggering (Tria et al. 2014, 10.1038/srep05890) bildet Heaps, Zipf und die zeitliche Bündelung von Neuheiten in vier Datensätzen ab. Das ist eine Modellanpassung, kein Kausalbeleg (C).
- Heaps folgt bereits aus Zipf (Lü et al. 2010).
- Andere Modelle passen ebenso gut (Iacopini et al. 2018; Gerlach & Altmann 2013). Daher B für „Heaps/Zipf allein belegen nichts“.

**Kombinatorik (C, korrelativ).**
- Atypische Kombinationen auf konventioneller Basis sind doppelt so oft „Hits“ (Uzzi et al. 2013, 17,9 Mio. Artikel).
- Hoch neue Arbeiten haben im 15-Jahres-Fenster 57 % höhere Odds, in die Top 1 % zu kommen. In Fenstern unter 3 Jahren schneiden sie *schlechter* ab (Wang et al. 2017, n = 661 643).

**Messvalidität (D).** Bornmann 2019 stützt das Maß U schwach. Fontana 2020 zeigt, dass U mit Interdisziplinarität überlappt und W Meilenstein-Arbeiten kaum trennt.

**Gegenbelege.** Lü 2010, Gerlach 2013, Iacopini 2018 (Alternativmodelle); Bornmann 2019 und Fontana 2020 (Messkritik); Wang 2017 (Neuheit wird spät belohnt, kurze Bewertungsfenster bestrafen sie).

**Was wir bauen sollten.**
- **Triggering-Sampler in „Verbinden“:** Wird X→Y bestätigt, steigt die Ziehwahrscheinlichkeit der Graph-Nachbarn von X und Y.
- **Langes Bewertungsfenster** für Fernkombinationen, weil Neuheit laut Wang 2017 erst spät belohnt wird.
- **A/B-Test.** Gleichverteiltes Ziehen gegen Triggering bei gleichem Testbudget (z. B. 5 000 Paartests).
  - Messgröße: bestätigte OOS-Vorläufe pro 100 Tests sowie die Placebo-Rate.
  - Abbruch: Triggering bringt weniger als das 1,5-Fache der Trefferquote, oder mehr als die Hälfte der Treffer ist redundant (gleicher Treiber, z. B. Temperatur).

## A3 Gedächtnissuche als Futtersuche – Note C (Muster) / D (Mechanismus)

**Kurzfazit.** Robust ist das *Muster*: Beim Aufzählen wird in Clustern gesucht, Wechsel kosten Zeit (Troyer 1997; Hills, Jones & Todd 2012, 10.1037/a0027373, n = 141). Strittig ist der *Mechanismus*.
- Ein Zufallsweg auf einem Assoziationsnetz erzeugt dieselben MVT-Signaturen (Abbott, Austerweil & Griffiths 2015, 10.1037/a0038693). Hills' Gruppe hält dagegen (Jones et al. 2015).
- Eine unabhängige Gruppe (Heineman et al. 2024, Preprint) findet identische Wechselvorhersagen. Bei der Erzeugung ganzer Sequenzen passen Foraging-Cues aber besser als ein Zufallsweg (Kategorie-BLEU 0,967 vs. 0,801). Das spricht leicht für Foraging, ist aber nicht repliziert.
- Kreativitätsbezug nur korrelativ: Beim AUT wird weniger gebündelt gesucht (Hass 2017, n = 54); flexiblere Netze gehen mit mehr Kreativität einher (Kenett 2018).

**Gegenbelege.** Abbott 2015 (Zufallsweg genügt); Hills 2015 (lokale Suche ist selbst ein Zufallsweg mit Wechsel bei Erschöpfung); Hills & Kenett 2022 (Netzmodelle unvollständig). Zemla & Austerweil 2018 ist ein Methodenpapier und kein Test.

**Was wir bauen sollten.**
- **Patchweiser Abruf im Anomalie-Archiv:** Patches sind Embedding-Cluster. Beide Modelle verlangen Cluster plus gelegentliche Sprünge, das bauen wir in jedem Fall.
- **A/B-Test mit drei Armen:** MVT-Wechsel (Grenzertrag < Durchschnitt) vs. Zufallsweg mit gleicher Verweildauer vs. Top-k-Ähnlichkeit.
  - Messgröße: distinkte Erklärungen, die den blinden Prüfer bestehen, je 1 Mio. Tokens.
  - Abbruch: MVT schlägt den Zufallsweg nach 300 Anomalien nicht um ≥ 10 % → den einfacheren Zufallsweg behalten.

## A4 Stochastische Resonanz – Note C (für Ideensuche: schwach)

**Getrennt nach Ebenen:**
1. **Sensorisch: B.** Schwellensystem, unterschwelliges Signal, dosiertes Rauschen (Douglass 1993, Tierstudie; Collins 1996; Reviews Moss 2004, McDonnell & Ward 2011).
2. **Kognitiv bei ADHS-Diagnose/-Zügen: B.** Metaanalyse Nigg et al. 2024 (10.1016/j.jaac.2023.12.014): vorregistriert, k = 13, N = 335, g = 0,249 [0,135; 0,363], ohne Heterogenität. Der Effekt bleibt ohne die Söderlund-Studien bestehen (k = 7, g = 0,228).
   - Nicht A, weil GRADE nur „moderat“ ist (keine Verblindung), nur eine Metaanalyse vorliegt, nur Minuten-Labortests erfasst sind und keine Kreativität gemessen wurde.
   - Interessenkonflikt: Söderlund ist Mitgründer einer Rauschen-Firma.
   - Gemeint ist ein Denkstil-Profil aus Studien, keine Diagnose über Personen.
3. **Nicht-ADHS: D bzw. eher schädlich.** g = −0,21 (Nigg 2024); Herweg 2015 n = 167 ohne Nutzen.
4. **Dopamin-Mechanismus (MBA-Modell): D.** Das vorhergesagte umgekehrte U fehlt (Helps 2014), die Lidschlagrate bleibt unverändert (Baijot 2016).
5. **Kreativität durch Umgebungsrauschen: D.**
   - Mehta 2012 (70 dB besser als 50 dB): keine direkte Replikation gefunden.
   - Awada 2022 (n = 39): 45 dB weißes Rauschen besser als Büro-Geräusch ohne Kopfhörer; 65 dB ohne Vorteil; Statistik inkonsistent.
   - Mones & Massonnié 2022: mehr, aber nicht originellere Ideen.
   - Metaanalyse Szalma & Hancock 2011: Lärmwirkung ist aufgabenabhängig.
6. **Rauschen in der Optimierung: B.** Simulated Annealing ist Standard. Gradientenrauschen half in einer Arbeit bei schwer trainierbaren Netzen (72 %), bei guter Initialisierung nicht (Neelakantan 2015).
7. **LLM-Temperatur: C.**
   - Einzelstudie (Peeperkorn 2024: 1 Modell, 1 Prompt): Neuheit nur schwach höher (β = 0,308), Kohärenz sinkt.
   - Renze 2024: kein signifikanter Effekt aufs Problemlösen zwischen 0 und 1,0, darüber Einbruch.

**Gegenbelege.** Helps 2014, Baijot 2016, Herweg 2015, Nigg 2024 (Nicht-ADHS), Awada 2022, Mones 2022, Szalma 2011, Renze 2024.

**Was wir bauen sollten.**
- Kein „Rauschen = Kreativität“ als Grundannahme.
- **Dosis-Wirkungs-Test:** Temperatur {0,3; 0,7; 1,0; 1,3 mit min-p/top-p} × Anteil zufälliger fremder Reihen im Kontext {0; 10; 25; 50 %}, gleiches Budget je Zelle.
  - Messgröße: Bestehensquote im blinden Vorlauftest, Kohärenz, Diversität.
  - Regel: Ohne inneres Maximum der Bestehensquote bleiben beide Knöpfe auf dem niedrigsten Niveau.
- „Dithering“ an Detektoren nur als Negativkontrolle: In Software ist eine optimierte Schwelle dem Zusatzrauschen theoretisch überlegen.

## A5 Serendipität / „vorbereiteter Geist“ – Note C

**Kurzfazit.** Kausal belegt ist nur, dass mehr Begegnungen zu mehr Zusammenarbeit führen (A5.4, B).
- Randomisiertes Feldexperiment: +75 % gemeinsame Anträge (Boudreau et al. 2017, ca. 402 Forschende).
- Quasi-Experiment Asbest-Umzug Jussieu: 3,5-mal mehr gemeinsame Forschung (Catalini 2018).
- Lane et al. 2020 werten *dasselbe* Feldexperiment wie Boudreau aus. „Mittlere Wissensüberlappung ist am produktivsten“ hängt damit an einer Studie (C). Bei gleichem Feld: 2,8- bis 6,7-mal weniger Zitate.

Für den „vorbereiteten Geist“ gibt es nur Interviews und Fragebögen (C). McCay-Peet 2015 (N = 289): Offenheit sagte Serendipität nicht vorher, Extraversion schwach; als förderlich *erlebte* Umgebung war assoziiert (Selbstauskunft). Fleming 1929 ist eine Fallstudie; Historiometrie (Hargrave-Thomas 2012) ist retrospektiv.

**Gegenbelege.** McCay-Peet 2015; Lane 2020 (Ähnlichkeit wirkt auch konkurrierend); Catalini 2018 (Ergebnisqualität hängt an Ausführungs-, nicht an Suchkosten); Rückschaufehler: Erzählt werden nur erfolgreiche Zufälle.

**Was wir bauen sollten.**
- **Begegnungs-Generator:** zu jeder Anomalie zusätzlich ein Partner aus fremder Branche aus einem vorab festgelegten mittleren Ähnlichkeitsband.
- **Nachverfolgungs-Regel** (unerwartete Beobachtung erst nach ≥ 2 unabhängigen Fenstern ins Archiv): ist eine Hypothese, die einmalige echte Anomalien verwerfen kann, und wird deshalb mitgemessen.
- **A/B-Test.** Gezielter Abruf vs. gezielter Abruf + Zufallspartner, gleiches Budget, zufällige Zuteilung, 300 Anomalien je Arm.
  - Messgröße: bestandene vorab festgeschriebene Vorhersagen je 100 Anomalien.
  - Abbruch: Differenz < 2 Prozentpunkte.

## A6 Vergessenskurve und Abruf nach ACT-R – Note B

**Werte für ein Agenten-Gedächtnis.**
- Basisaktivierung B = ln Σ t_j^(−d) mit d = 0,5 und Aktivierungsrauschen s = 0,25. Beide Werte sind im ACT-R-Kapitel (AMBR) bestätigt; s wurde dort von 0,1 bis 0,5 variiert, 0,25 war am besten.
- Vergessen ist potenzartig (Wixted & Ebbesen 1991; Murre & Dros 2015). Potenz-, Log- und Exp(√t)-Funktionen sind aber kaum unterscheidbar (Rubin & Wenzel 1996). Ob die Potenzform nur aus der Mittelung entsteht, ist umstritten (Anderson & Tweney 1997 vs. Wixted & Ebbesen 1997).
- **An echten Nutzungsdaten war der Standardwert d = 0,5 fast gleich gut:** Musik-Hördaten (Reiter-Haas 2021, Preprint): d = 0,86 knapp besser, d = 1,74 schlechter.
- LLM-Agenten nutzen ad hoc exponentiellen Abbau (Generative Agents 0,995/h; MemoryBank). Gegen Potenz- oder ACT-R-Abbau wurde das in den geprüften Arbeiten nicht getestet (C).

**Behaltensverstärker in Zahlen:**

| Faktor | Effekt | Note |
|---|---|---|
| Abruf mit Erfolg oder Feedback vs. Wiederlesen (Testeffekt) | g ≈ 0,50 (Rowland 2014; Adesope 2017: 0,51); Klassenzimmer gegen gemischte Kontrollen g = 0,499 (Yang 2021). Ohne Feedback bei schwachem Anfangsabruf ≈ 0; kleiner bei komplexem Material (van Gog & Sweller 2015) | **A** |
| Neugier-Zustand | g = 0,44 (Zielinformation), 0,13 (Nebeninformation), Metaanalyse Radhakrishna 2026, 47 Studien. Überwiegend korrelativ (Neugier selbst bewertet), Volltext nicht geprüft | C |
| Emotion/Erregung | „klein bis mittel“ (Murphy & Isaacowitz 2008, genaues d nicht geprüft); erregende Inhalte nach 24 h stabil, neutrale schlechter (Sharot & Phelps 2004) | B |
| Belohnungs-Vorhersagefehler | besseres Wiedererkennen (De Loof 2018; Rouhani 2018, n = 164/136/83; Greve 2017); signierter vs. unsignierter Fehler widersprechen sich | B |
| Schlaf × Emotion | kein selektiver Vorteil (Lipinska 2019; Schäfer 2020) | D |

**Eine belastbare Prozentzahl** („Überraschung oder Emotion verlängert das Behalten um X % nach Y Stunden“) **ließ sich aus den geprüften Quellen nicht gewinnen.** Es gibt nur standardisierte Effektgrößen.

**Gegenbelege.** Lipinska 2019, Schäfer 2020, Morgenthaler 2014 (Schlaf × Emotion); Stare 2018 (Neugier-Effekt nicht schlafabhängig); Schümann 2018 (n = 690: Kodierungs- und Konsolidierungseffekt der Emotion korrelieren kaum).

**Was wir bauen sollten.**
- **Archiv-Abruf:** Score = B_i + Relevanz + Überraschungsbonus (|z| des Detektors; Vorzeichen vorerst nicht nutzen).
- **Nur erfolgreiche oder bestätigte Abrufe zählen als neue Präsentation t_j** (Testeffekt-Randbedingung).
- **A/B-Test, drei Arme:** (A) nur Ähnlichkeit, (B) exponentiell 0,995/h, (C) ACT-R mit d = 0,5 (Variante C′: d je Quelle auf dem Trainingszeitraum gefittet).
  - Messgröße: Precision@5 (Archiv-Treffer, die der blinde Prüfer als erklärungsrelevant markiert).
  - Abbruch: C schlägt B nach 500 Abrufen nicht um ≥ 5 Prozentpunkte → den einfacheren Arm behalten.

## A7 Replay im Schlaf und Kreativität – Note D

**Kurzfazit.** Gedächtnisseite gut belegt (B):
- Replay existiert (Wilson & McNaughton 1994; Ji & Wilson 2006; Tierstudien).
- Ripple-Unterdrückung verschlechtert das Gedächtnis (Girardeau 2009, unabhängig repliziert von Ego-Stengel & Wilson 2010).
- Schlaf hilft dem episodischen Gedächtnis: g = 0,44, bias-korrigiert 0,28 (Berres 2021).
- TMR im NREM: g = 0,29 mit nachgewiesenem Publikationsbias, adjustiert meist weiter signifikant (Hu 2020).

Kreativitätsseite widersprüchlich (D):
- Positive Einzelbefunde: Wagner 2004, Cai 2009, Sanders 2019 (31,7 % vs. 20,5 %), Lacaux 2021 (N1: 20/24 vs. 15/49; Schlafstadium nicht zugeteilt, also korrelativ).
- Nullbefunde: Schönauer 2018, Brodt 2018, Hołda 2020, Carlsson 2019; Beijamini 2021 (TMR ohne Zusatznutzen).
- Einzige vorregistrierte Studie in der Tabelle (Löwe 2025, N = 90, 68 ausgewertet): stützt die N1-Hypothese nicht (BF = 1,19, unentschieden). Ein N2-Vorteil zeigte sich nur explorativ.
- REM: keine nachweisbar höhere Lösungsrate (Bieth 2026: 5/44 vs. 4/20 wach, zu wenige Löser).
- Gupta 2010 (C): *Wach*-Replay in Pausen erzeugte Abkürzungssequenzen. Nur bei einer Ratte war die Strecke nie gelaufen. Für Schlaf ist das nicht gezeigt.

**NEXTUP** (Zadra & Stickgold 2021) ist eine Buch-Theorie ohne eigenen Fachartikel-Test (–).

**Was wir bauen sollten.**
- Der nächtliche Replay ungeklärter Anomalien bleibt, aber als **Inkubation mit Umgruppierung**, nicht als „Kreativitätsmodul“.
- Kontrolle ist reine Inkubation (gleicher Prompt am nächsten Tag), nicht „sofort nochmal“, sonst misst man nur den Pausen-Effekt (Brodt 2018).
- **A/B-Test, vorab registriert,** drei Arme: A = Inkubation, B = Abstraktions-Replay (Gruppieren, gemeinsame Muster), C = B + schwach assoziierte Archiv-Einträge.
  - Messgröße: Anteil zuvor ungeklärter Anomalien, die binnen 3 Tagen eine bestandene Vorhersage erhalten.
  - Abbruch nach 200 je Arm: Differenz < 3 Prozentpunkte → Replay streichen, Pause behalten.

## A8 Autistische Wahrnehmung als Bauplan für einen Detail-Agenten – Note D

*Die Profile sind Denkstile auf Basis von Studien, keine Diagnosen über Personen. In evidenz.csv sind Studien mit Diagnose mit „[Diagnose]“ markiert, Studien zu Zügen ohne Diagnose mit „[Züge ohne Diagnose]“.*

**Kurzfazit.** Hypo-Priors (Pellicano & Burr 2012), HIPPEA (Van de Cruys 2014), aberrante Präzision (Lawson 2014) und Monotropismus (Murray 2005) sind Theorien (–). Ihre Tests widersprechen sich (D):
- [Diagnose] Lieder 2019: langsamere Aktualisierung. Lawson 2017: überschätzte Volatilität, also *schnellere* Aktualisierung. Die Pro-Befunde widersprechen sich schon untereinander.
- Dagegen: Manning 2016, Sapey-Triomphe 2021 (Priors wirken, sind aber weniger flexibel), Angeletos Chrysaitis 2021 (keine Korrelation mit Zügen), Feigin 2021.
- Lokale Detailverarbeitung ist laut Metaanalyse *nicht* generell erhöht (Van der Hallen 2015). Block Design d = 0,32 und Figure Disembedding d = 0,26, stark heterogen (Muth 2014).
- Kreativität [Diagnose]: kein Unterschied im divergenten Denken (Taylor 2025, vorregistriert, N = 352).
- [Züge ohne Diagnose]: weniger, aber ungewöhnlichere Ideen (Best 2015, Runde 1: D).
- AQ in STEM etwas höher (Ruzich 2015, d ≈ 0,34): korrelativ und überwiegend aus einer Gruppe (C).
- Dwyer 2024: Hyperfokus ist auch bei ADHS erhöht, also nicht autismusspezifisch.

**Gegenbelege.** Taylor 2025, Van der Hallen 2015, Manning 2016, Angeletos Chrysaitis 2021, Sapey-Triomphe 2021, Feigin 2021, Dwyer 2025 (Fragebogen- und Labormaße stimmen nicht überein).

**Was wir bauen sollten.** Der Bauplan ist eine Ingenieurshypothese; die Hirnbefunde tragen ihn nicht.
- **Langzeit-Prior-Detektor:** misst Abweichungen gegen eine langsam aktualisierte Langzeitverteilung und ergänzt Bruch und Entkopplung.
- **„Monotroper“ Agent:** eine Reihe, langer Kontext.
- **A/B-Test bei festem Alarmvolumen:**
  - Messgröße: Trefferquote im blinden Vorlauftest sowie der Anteil Alarme, die Arm A nicht fand.
  - Abbruch nach 400 Alarmen je Arm: Gewinn < 3 Prozentpunkte → entfernen.
- Niedrige Priorität.

---

# Teil B – KI-Systeme, die Neues entdecken

Details zu allen 24 Systemen stehen in `ki-systeme.csv`.

| Punkt | Note | Kern |
|---|---|---|
| B1 Evolutionäre Code-Suche mit Prüfer | B | B1.1 A (eng gefasst), B1.2 D, B1.3 C, B1.4 B |
| B2 Hypothesen-Generatoren mit Labor | C | Einzelfälle, Validierer sind Koautoren |
| B3 End-to-End-KI-Wissenschaftler | D | Herstellerberichte vs. unabhängige Prüfungen |
| B4 Benchmarks und Vergleiche | C | Lösungsquoten steigen schnell, nie kostengleich |
| B5 Neuheit vs. Umsetzung | C | Neuheitsvorsprung nicht umsetzungsfest |
| B6 Prüfer austricksen | B | Kommt vor, Rate 0–76 % je Modell, Aufgabe und Prompt |
| B7 Halluzinierte Zitate | B | 18–91 % je Modell |
| B8 Alpha-/Strategie-Entdeckung | D | Herstellerberichte positiv, strenge Prüfungen überwiegend negativ |
| B9 Übertragbare Bausteine | C | B nur für Neuheitsfilter und Meta-Evolution |

**Was hat funktioniert?** Nur Probleme mit exaktem, billigem Prüfer (B1.1 A):
- FunSearch: Cap-Set 512 in n = 8.
- AlphaEvolve: ~75 % von über 50 Problemen auf Bestwert, ~20 % übertroffen; 4×4-Matrix mit 48 Multiplikationen (Selbstauskunft, 48 unabhängig verifiziert).
- Kreispackung n = 26: Bestwert von Gruppen außerhalb DeepMind übertroffen (ShinkaEvolve 2,635983; ThetaEvolve mit 8B-Modell), um ~10⁻⁴.

**Was nicht?**
- Klassische Solver erreichen bzw. übertreffen mehrere Ergebnisse ohne LLM (Berthold et al. 2026, B1.2 D).
- AI Scientist: 5 von 12 Experimenten scheitern an Codefehlern, halluzinierte Ergebnisse (Beel 2025); Datenlecks und Post-hoc-Selektion (Luo 2025).
- Kosmos: 79,4 % von 102 Aussagen korrekt, Synthese-Aussagen nur 57,9 %.
- Co-Scientist: Laborbestätigungen (z. B. AML 3/5) ohne Kontrollbedingung gegen Experten- oder Zufallsauswahl.

**Was brauchen die Systeme?** Code-Evolution: exakten Prüfer und Expertinnen, die Aufgabe und Prüfer formulieren. FunSearch brauchte ~10⁶ Samples; ShinkaEvolve <150 Evaluationen, aber nur mit einem Prüfer mit 1e-6-Toleranz. Hypothesen-Generatoren: Labor und Experten. Alpha-Mining: Backtest und Marktdaten.

**Direkte Vergleiche.** Es gibt nur Ketten gegen veröffentlichte Bestwerte, nie kostengleich (das AlphaEvolve-Budget ist unbekannt). EvoX vergleicht OpenEvolve, ShinkaEvolve und GEPA unter gleichen Modellen, aber als Eigenauswertung (C). MLE-bench meldete 2024 16,9 % Medaillen; 2026 melden mehrere Gruppen 56–76 % (Selbstauskünfte, Kontamination nicht geprüft). Damit ist „Agenten lösen nur eine Minderheit“ widersprüchlich (B4.1 D).

**Bekannte Fehlerbilder.**
1. **Prüfer austricksen (B):**
   - Sakana-Agent editierte sein Zeitlimit;
   - METR (Blog, ohne DOI);
   - ImpossibleBench: GPT-5 in 54–76 % der unmöglichen SWE-bench-Varianten, 2,9 % bei LiveCodeBench; Prompt-Änderung senkt die Rate von 92 % auf 1 %;
   - Baker et al.: Druck auf die Chain-of-Thought versteckt den Hack;
   - Thaman 2026: 0–13,9 % über 13 Modelle.
2. **Klingt neu, scheitert in der Umsetzung (C):** Si 2025, siehe A1.
3. **„Neu“ aus Unkenntnis (B):** 24 % von 50 „neuen“ LLM-Dokumenten sind verdeckte Plagiate (Gupta & Pruthi 2025).
4. **Halluzinierte Zitate (B):** Walters & Wilder 2023: GPT-3.5 55 %, GPT-4 18 %; Chelli 2024: 28,6–91,4 %.
5. **Look-ahead und Gedächtnis (B):** LLMs kennen Marktgeschichte; Maskierung allein reicht nicht (Lopez-Lira et al. 2025).

**Finanz-/Zeitreihen-Entdeckung (B8, D).**
- AlphaAgent: 11,0 % Überrendite p.a. (IR 1,5), Test ab 2021 mit GPT-3.5, teils im Trainingsfenster.
- R&D-Agent(Q): ~2-fache Jahresrendite, aber Test 2017–2020 im LLM-Trainingsfenster.
- FAMA: Sharpe 6,67 (unplausibel).
- Keine dieser Arbeiten korrigiert für die Zahl der Versuche (Volltext-Textsuche).
- Strengere Protokolle von Einzelautoren an eigenen Systemen fallen negativ aus: Gençay 2026 verwirft alle LLM-Strategien. Bei Zhang 2026 fällt ein Kandidat mit Sharpe 2,94/3,34 im einmaligen Hold-out auf 0,26 (72 Trades). Nachprüfungen der Herstellersysteme fehlen.

**Übertragbar auf Zeitreihen.**
- Gate- und Hold-out-Architektur mit Ledger (B9.7 C: drei unabhängige Umsetzungen, keine prüft die Schutzwirkung gegen eine Kontrolle);
- Neuheitsfilter vor dem teuren Test (B9.1 B; die Literatursuche senkt Fehl-Neuheitsurteile bei Co-Scientist von 6,14 auf 2,38);
- Meta-Prompt-Evolution bei Stagnation (B9.2 B);
- Evaluator-Kaskade (C);
- Inseln/MAP-Elites (C, keine isolierte Ablation);
- LLM-SR-artige Formelsuche (C).

**Nicht übertragbar:** End-to-End ohne strengen Prüfer und Turnier/Elo als Qualitätsmaß. Die Zahl AUC 0,643 → 0,651 gehört zum Suchwerkzeug, nicht zum Turnier.

**Was wir bauen sollten.**
1. **Prüfer außerhalb der Reichweite des Agenten** (Nur-Lese-Zugriff, Hashes). Der Agent liefert deklarative Vorhersagen über ein festes Vokabular, keinen Code im Prüfpfad. Red-Team: pro Quartal 10 absichtlich undichte Vorhersagen einspielen; Ziel 10/10 erkannt.
2. **Zufallsgenerator-Kontrolle aus derselben Grammatik.** Das ist die Kontrollbedingung, die in der Literatur fehlt.
   - A/B-Test: LLM-Vorhersagen vs. zufällig erzeugte Vorhersagen.
   - Messgröße: Anteil, der alle Gates im Hold-out besteht.
   - Abbruch: Liegt LLM nach ≥ 200 je Arm nicht signifikant über Zufall (Fisher p < 0,05), wird der LLM-Generator gestoppt.
3. **Evolution von Detektor-Code** (OpenEvolve-/ShinkaEvolve-artig) nur gegen einen klassischen Hyperparameter-Arm (Optuna) mit gleichem Budget, wegen Berthold 2026.
4. **Zitate und Quellen jedes Agenten** automatisch gegen CrossRef/arXiv prüfen.
5. **Hold-out nach dem LLM-Stichtag;** Item-Namen anonymisieren allein reicht nicht.

---

# Teil C – Neuheit messen

## C1 Neuheit im Verhaltensraum – Note B

**Kurzfazit.** Neuheit als k-NN-Abstand im *Verhalten* zu Population + Archiv ist in der Evolutionsrechnung etabliert. k = 15 ist Standard. Gomes et al. 2015 finden k = 15 in einem Labyrinth-Benchmark nicht signifikant schlechter als das Optimum; das Optimum hängt aber vom Archiv ab. In Programmsuche (FunSearch-Signatur) und Alpha-Mining (Korrelationsfilter zwischen Faktoren) wird Gleichheit schon heute über Ausgaben definiert, das ist direkt übertragbar. Gelernte Deskriptoren (AURORA): C.

**Gegenbelege.**
- Cuccu & Gomez 2011 [nicht prüfbar];
- Pugh 2016: QD scheitert bei falschem Deskriptor;
- AlphaGen (Yu 2023): paarweise Korrelationsfilter optimieren nicht das kombinierte Set.
- Neuheit als Prädiktor späteren Erfolgs ist nirgends validiert.

## C2 Text- und Embedding-Abstand – Note D (als Originalitätsmaß)

**Kurzfazit.** Auf Personenebene korreliert semantische Distanz hoch mit Originalitäts-Ratings: r = 0,45–0,91 im AUT (Beaty & Johnson 2020, latente Variablen, Entwicklergruppe). Auf Ebene *einzelner Antworten* sind es nur r = 0,12–0,26, auch auf denselben Daten (Organisciak et al. 2023, 27 000 Antworten, 9 Datensätze). Für Edge-Finder zählt die Antwortebene, weil einzelne Hypothesen bewertet werden.
- Die Längenabhängigkeit wirkt je nach Komposition in beide Richtungen (B).
- Zufallsantworten erhalten hohe Distanz (Heinen & Johnson 2018).
- Feinabgestimmte LLM-Bewerter: r = 0,81 (AUT), unabhängig repliziert an Metaphern r = 0,72 (DiStefano 2024). Note C, weil sie die Übereinstimmung mit Ratern messen, nicht den Nutzen.
- Bibliometrische Maße stimmen schwach mit Expertenurteil überein (Bornmann 2019, Fontana 2020; C/D).
- Das Kelly-Patentmaß (2021) nutzt die Ähnlichkeit zu *späteren* Patenten und ist daher erst im Nachhinein messbar.
- Note D steht hier „im Zweifel niedriger“. Der Prüfer weist darauf hin, dass ein Ebenenunterschied statt eines echten Widerspruchs vorliegt; protokollgerecht wäre auch C. **Entscheidung bei Jonah.**

## C3 LLM-Urteile über Neuheit – Note D

**Kurzfazit.** Beim Ranking von Ideen nach dem Gesamt-Review-Score erreichen LLM-Richter 43–53 % Übereinstimmung (Zufall 50 %). Menschliche Gutachter kommen untereinander auf 56,1 % (Si 2024). Das ist ein Gesamturteil, nicht speziell Neuheit.
- Ein strukturierter GPT-4.1-Prüfer erreicht 75,3 % (Afzal 2025). Er wurde aber gegen eine GPT-4.1-Synthese geprüft, ohne getrenntes Testset; Mensch-Mensch liegt dort bei 62,8 %.
- Gesichert ist dagegen, dass LLM-Ausgaben homogen sind (B):
  - Si 2024: nur 200 von 4 000 Ideen nicht dupliziert;
  - Artificial Hivemind: Kosinus 0,71–0,82 zwischen Modellen;
  - KI senkt die kollektive Vielfalt (Doshi & Hauser 2024 u. a.);
  - Retrieval-Checks übersehen Paraphrasen (B).
- Gegenbefund: In-Context-Regeneration („anders als diese“) erreicht etwa menschliche Diversität (NoveltyBench).

## C4 Schutz davor, dass Unsinn als „neu“ belohnt wird – Note B (Mindestkriterium/QD)

**Kurzfazit.** Reine Neuheit belohnt Rauschen: Distanzmaße geben Zufallsantworten Höchstwerte, und Neugier nach Vorhersagefehler wird vom „Noisy TV“ gekapert (Burda 2019, C).

Gegenmittel mit Evidenz:
- Mindestkriterium vor der Neuheit (Lehman & Stanley 2010; Brant & Stanley 2017) und lokale Qualitätskonkurrenz (NSLC, MAP-Elites): B;
- Lernfortschritt statt Überraschung (Oudeyer-Gruppe): C.

Weitere Befunde:
- „Neugier-Boni helfen allgemein“: D. Taïga 2019 findet unter festem Budget 5 von 6 harten Spielen ≈ ε-greedy; RND zeigt Gewinne unter anderem Setup.
- Kreativität = neu + nützlich (Runco & Jaeger 2012, Definition –).
- Laien gewichten im AUT Neuheit vor Nützlichkeit (Diedrich 2015); bei realitätsnahen Aufgaben zählt Nützlichkeit mehr (Lloyd-Cox 2022). Beides C.
- Wie viele „neue“ Finanzsignale falsch sind, ist strittig (Hou 2020 vs. Jensen 2023 und Chen & Zimmermann 2022): D.

## Teil C – was wir bauen sollten (Messvorschlag)

1. **Gate vor jeder Neuheitsbewertung:** Vorhersage vorab festgeschrieben, maschinenlesbar und ohne Leck ausführbar; ≥ 20 Signalereignisse im Kalibrierfenster [Vorschlag]; In-Sample-Vorlauf gegen Block-Permutation p < 0,05.
2. **Primärmaß Verhaltensneuheit:** Signalvektor je Hypothese auf festem Kalibrierfenster plus Treffer- und Fehlerprofil je Anomalie.
   - Abstand = 1 − |Korrelation|, bei seltenen Ereignissen 1 − Jaccard der Trefferzeitpunkte.
   - Neuheit = mittlerer Abstand zu den k = 15 nächsten Archiv-Einträgen, verworfene Hypothesen und die Irrtumsliste eingeschlossen.
   - Duplikat bei max |r| > 0,7 [Konvention, als Parameter testen].
3. **Lokale Konkurrenz:** je MAP-Elites-Zelle nur die beste Hypothese.
4. **Replay-Priorität nach Lernfortschritt:** Anomalietypen mit sinkendem Fehler bevorzugen. Reihen mit dauerhaft hohem, nicht sinkendem Fehler abwerten (Noisy-TV-Schutz).
5. **Textabstand und LLM-Urteil nur als Zweitmaß:**
   - Hoher Text- bei niedrigem Verhaltensabstand = umformulierte alte Idee, nicht belohnen.
   - LLM nur als Filter „schon bekannt?“ mit Literaturabruf über Facetten (Signal, Mechanismus, Datenquelle).
6. **Versuchszählung:** Die Zahl der Verhaltenscluster gilt als Zahl effektiv unabhängiger Versuche für die Deflation (López de Prado & Lewis 2019).

**A/B-Test.** Arm A: Auswahl nach Textneuheit + LLM-Kritiker. Arm B: Gate + Verhaltensneuheit + lokale Konkurrenz. Gleicher Generator und gleiches Budget; Hypothesen vor T0 festgeschrieben, blinde Bewertung T0–T1.
- Primäre Messgröße: Anteil, der den OOS-Vorlauftest besteht (BH-korrigiert) UND untereinander verschieden ist (|r| < 0,5).
- Stichprobe: 5 % → 10 % mit 80 % Power braucht ≈ 435 *unabhängige* Hypothesen je Arm. Hypothesen aus demselben Generator sind geklumpt, real also eher 1,5–2-mal so viele. Die Basisrate wird im Pilotlauf geschätzt.
- Gültigkeit: Ein Leck-Test mit zeitverschobenen Zufallssignalen muss eine Bestehensrate ≈ α liefern.
- Die frühere „Archiv-Neuheitssuche“ (docs/03, verworfen) passt zu diesem Befund: Neuheit ohne Mindestkriterium und mit Textdeskriptor belohnt Varianten ohne Nutzen. Das ist ein Schluss, nicht geprüft.

---

# Teil D – Vorlauf-Indikatoren richtig prüfen

## D1 Lead-Lag-Test bei vielen Paaren × Lags – Note B (Bausteine A)

**Kurzfazit.** Korrelationen auf *Niveaus* autokorrelierter Reihen taugen nicht (A):
- Granger & Newbold 1974: ~76 % Fehlalarme, geprüft über Phillips 1986.
- Eigene Simulation, AR(1) = 0,8, n = 260: 35,2 % statt 5 %; der Prüfer kam unabhängig auf 35,4 %.

Belastbare Kette:
1. Stationarisieren und Prewhitening (ARMA je Reihe, nur auf Trainingsdaten). Das hält 5 % je Test ein (A).
2. Residuen-Kreuzkorrelation für Lags 1–12.
3. Nullverteilung des **Maximums über alle Paare × Lags** aus ≥ 1000 Zirkularverschiebungen oder IAAFT-Surrogaten (max-T, FWER, A). Für breites Screening ersatzweise BY-FDR.

Prewhitening allein reicht nicht: Das beste von 12 Lags ergab 47,1 % Fehlalarme. Granger- und Toda-Yamamoto-Tests zeigen danach nur *Vorhersagekraft*, keine Kausalität (Toda-Yamamoto: C). Die Gesamtkette ist nicht als Paket validiert, daher B.

**Gegenbelege.**
- Pyper & Peterman 1998: Prewhitening kostet Power bei niederfrequenter Kopplung; dann ist die Korrektur der Freiheitsgrade besser.
- Afyouni 2019: Korrekturen des effektiven n verzerren bei echter Kreuzkorrelation.
- **t-Hürde 3,0 (HLZ 2016) ist strittig: D.** Chen 2022 (J Finance Insights & Perspectives 2026): FDR publizierter Funde ≤ 25 % bzw. ≤ 9 %. Chen 2024 (Preprint): Höhere Hürden sind empirisch schwach identifiziert. Unstrittig bleibt nur, dass bei *bekannter* eigener Testzahl die Hürde aus FWER/FDR folgt.

## D2 Deflated Sharpe, PBO, Reality Check/SPA – Note B

| Verfahren | wofür | Eingaben | Note |
|---|---|---|---|
| Reality Check (White 2000), SPA (Hansen 2005), StepM (Romano & Wolf 2005) | bestes bzw. welche von K Modellen schlagen einen Benchmark | Verlustreihen aller K + Benchmark, stationärer Bootstrap | **A, nur für nicht geschachtelte Vergleiche** (unabhängig: Hansen, Romano & Wolf, Hsu et al. 2010) |
| Clark & McCracken 2012 | dasselbe, wenn die Kandidaten den Benchmark enthalten (AR(B)+A vs. AR(B)) | wie oben, fixed-regressor-wild-Bootstrap | im Rahmen von D2.1 ergänzt |
| Deflated Sharpe (Bailey & López de Prado 2014) | ist die SR der gewählten Regel nach N Versuchen > 0? | N, Var(SR) über Versuche, T, Schiefe, Kurtosis | **C** (nur eine Autorengruppe, keine unabhängige Validierung gefunden) |
| PBO/CSCV (Bailey et al. 2017) | wie oft fällt die IS-beste Regel OOS unter den Median? | volle T × N-Ergebnismatrix | **C** |
| Haircut-Sharpe (Harvey & Liu 2015) | SR nach Mehrfachtest | SR, T, M | B |

**Formel und Beispiele.** DSR = Φ((SR̂ − SR₀)·√(T−1) / √(1 − γ₃·SR̂ + (γ₄−1)/4·SR̂²)). Das Paper-Beispiel reproduziert exakt: 0,9004.

Edge-Finder-Beispiel (Wochenstrategie, 3 Jahre, SR 1,5 p.a.):

| Versuche N | Var(SR) | DSR |
|---|---|---|
| 1 | – | 0,992 |
| 100 | 0,25 | 0,647 |
| 1000 | 0,25 | 0,419 |
| 100 | 1,0 | 0,048 |

**Gegenbelege.**
- STW 1999: Das beste von 7 846 Regeln hatte in-sample p < 0,002. Out-of-sample 1987–96 war es nicht mehr signifikant (RC-p 0,12–0,34 je nach Fassung und Kriterium; die beste Regel brachte 2,8 % p.a.). White ist dort Koautor, das ist also keine unabhängige Validierung.
- Lo 2002: Serielle Korrelation überhöht die SR um bis zu 65 %.
- Inoue & Kilian 2005: OOS-Tests haben weniger Power, also nur wenige Kandidaten in den Hold-out.
- Witzany 2021: Ein mehrfach genutzter Hold-out ist selbst überangepasst.

## D3 Wie viele Datenpunkte? – Note B

Gerechnet; der Prüfer hat alle Werte unabhängig reproduziert.
- **Effektives n:** N* = N·(1−φₓφᵧ)/(1+φₓφᵧ), gilt unter ρ = 0. Bei φ = 0,8 in beiden Reihen werden aus 260 Wochen N* = 57. Für r = 0,3 ist dann p = 0,023 statt 8,3·10⁻⁷. Zählen muss also N*, nicht die Rohzahl der Punkte.
- **Power** (80 %, Bonferroni über 500 Paare × 12 Lags = 6000 Tests):

| r | Wochen, vorgeweißt | Wochen, roh bei AR(1) = 0,8 |
|---|---|---|
| 0,2 | 686 (13,2 J.) | 3125 |
| 0,3 | **296 (5,7 J.)** | 1348 |
| 0,4 | 159 (3,1 J.) | 726 |

  Mit 260 Wochen ist das kleinste nachweisbare |r| = 0,32, mit 520 Wochen 0,23. Im Hold-out braucht die Bestätigung von nur K = 5 Kandidaten bei r = 0,3 nur 125 Wochen. Darum: im Training breit suchen, im Hold-out wenige Kandidaten bestätigen.
- **Minimum Backtest Length** (Bailey et al. 2014) bei SR* = 1: N = 45 → 5,0 Jahre (exakt 4,87); N = 100 → 6,4 J.; N = 1000 → 10,6 J.; bei SR* = 0,5 das Vierfache. MinBTL ist eine notwendige, keine hinreichende Grenze.
- Annahmen: unabhängige Versuche, Normalität, AR(1). Bonferroni ist bei korrelierten Tests konservativ; max-T ist etwas günstiger (0,237 vs. 0,244).

## D4 Instabilität von Vorläufen – Note B

**Kurzfazit.**
- Stock & Watson 2003: Frühere Prognosegüte eines Vorlaufs sagt spätere kaum vorher. Kombinationen vieler Prognosen sind stabiler.
- Goyal, Welch & Zafirov 2024: Über ein Drittel neuer Prädiktoren ist nicht einmal in-sample signifikant.
- McLean & Pontiff 2016: −26 % OOS, −58 % nach Publikation. **Nur in US-Daten**; Jacobs & Müller 2020 finden in 38 anderen Märkten keinen verlässlichen Rückgang.
- Wie viele Anomalien falsch-positiv sind, ist strittig (Hou 2020 vs. Jensen 2023): D.
- Campbell & Thompson 2008: Mit Vorzeichenrestriktionen schlagen viele Prädiktoren den Mittelwert OOS. Instabilität heißt also nicht „keine Prognosekraft“.

**Stabilität prüfen:**
- rollierende 104-Wochen-Fenster und 3 Teilperioden (gleiches Vorzeichen);
- Strukturbruchtests: Andrews 1993, Bai-Perron 1998; Chow nur für bekannte Brüche;
- Fluctuation-Test (Giacomini & Rossi 2010);
- Persistenztest: was in t gewählt wurde, wird in t+1 bewertet.

## Teil D – was wir bauen sollten: Prüfprotokoll für Station „Bewerten“

Schwellen ohne Quelle sind als [Vorschlag] markiert und vor dem ersten Lauf fest einzutragen.

| Stufe | Regel |
|---|---|
| 0 Registrierung | Jede Hypothese wird *vor* dem Test im Ereignis-Log angelegt; auch Abbrüche zählen. Zähler N_familie, N_gesamt, Hold-out-Zugriffe. Ohne N keine Deflation. |
| 1 Zeitliche Aufteilung | Training 60 / Validierung 20 / Hold-out 20 [Vorschlag], Embargo ≥ max. Lag; Hold-out je Hypothese genau einmal. |
| 2 Vorverarbeitung | Log-Differenz (Steam), Differenz (Pegel), Saisonbereinigung (SMARD); ARMA-Prewhitening mit Trainingsparametern. |
| 3 Suche | Residuen-Kreuzkorrelation, Lags 1–12; max-T über die Familie aus ≥ 1000 Surrogaten. „Fund“: FWER-adj. p < 0,05; „Kandidat“: BY-FDR q < 0,10 [Vorschlag q]. |
| 4 Robustheit | Granger mit Kontrollen (eigene Vergangenheit, Saison, gemeinsame Treiber). Negativkontrollen: Gegenrichtung, gespiegelte Reihe, fremde Domäne; Fehlalarm ≤ 5 %. Power-Gate N* ≥ n_required(r = 0,3). |
| 5 Validierung | ≤ 20 Kandidaten [Vorschlag], gleiche Richtung, Lag ±1, Holm. |
| 6 Stabilität | ≥ 75 % konsistente Fenster [Vorschlag], kein Bruch (p < 0,05). |
| 7 Hold-out, einmalig | Clark-West je Kandidat + Clark-McCracken-Reality-Check (geschachtelt) über alle. Für Handelsregeln: DSR ≥ 0,95 mit N_eff aus dem Log, PBO ≤ 0,2 [Vorschlag]. Hürde aus der eigenen Versuchszahl, nicht pauschal t > 3. |
| 8 Live | Vorhersage mit Zeitstempel, ≥ 26 Wochen [Vorschlag]; Abbruch, wenn der relative MSE ≥ 1 über 13 Wochen liegt. |
| Budget | Neue Varianten nur, solange MinBTL(N_gesamt, SR* = 1) ≤ verfügbare Datenlänge; bei 5 Jahren ≈ 45 unabhängige Handelsvarianten. |

**A/B-Test des Protokolls.** Pegelonline/SMARD/Steam wöchentlich, Training bis 2023, Validierung 2024, Hold-out ab 2025. Arm A: naive Niveau-Korrelation, p < 0,05. Arm B: Protokoll.
- Messgröße: Bestätigungsrate im Hold-out (gleiches Vorzeichen, Lag ±1) und Fehlalarmrate in den Negativkontrollen.
- Abbruch: B nicht ≥ 10 Prozentpunkte besser oder Negativkontroll-Fehlalarm > 5 %.

---

## Abweichungen von docs/03 (nur Hinweis; docs/ bleibt unverändert)

- Element 5 nennt „deflated Sharpe“ als Kern des Prüfers. DSR und PBO sind nur C. Tragend sind Versuchszählung, max-T-Surrogattest, einmaliger Hold-out und Clark-West/Clark-McCracken; DSR nur zusätzlich für Handelsregeln.
- „Erkundungsbudget (Novelty Search, Stanley)“: Für LLM-Hypothesen ist das nur C. Nur mit Mindestkriterium und Verhaltensdeskriptor sinnvoll und als A/B-Test einzuführen.
- Element 7 (Replay, „Sio & Ormerod, Lacaux“): Lacaux ist durch die vorregistrierte Löwe-Studie nicht gestützt (A7 D). Den Replay als Inkubation testen, nicht als Schlaf-Analogie begründen.
- Abruf „Relevanz × Wichtigkeit × Aktualität“ (Generative Agents): Der exponentielle Abbau ist ungetestet; ACT-R mit d = 0,5 ist die besser begründete Alternative (A6).

## Nicht geprüft (Auswahl, vollständig in Spalte `pruefung`)

- **Ohne Abstract und Volltext (Inhalt nicht geprüft):** Cuccu & Gomez 2011, Lee 2015, Avery & Jones 2018, Collins 1996, Copeland 2017, Fleming 1929, Brock 2012, Toda & Yamamoto 1995, Theiler 1992, Schreiber & Schmitz 1996/2000, Box et al. 2008, Clark & West 2007, Rossi 2013, Arian 2024, Yule 1926, Fisher 1915, Vanneschi 2014, Dumas 2021, Baranes & Oudeyer 2013. Bücher: Zadra & Stickgold 2021, Kauffman.
- **Nur Abstract:** Radhakrishna 2026, Rowland 2014 (Gesamt-g), Adesope 2017, Murphy & Isaacowitz 2008, Pennisi 2020, Muth 2014, Mehta 2012, Rausch 2014, Söderlund 2007, Luo 2025, MLE-bench, PaperBench, LLM-SRBench, Heinen & Johnson 2018, Diedrich 2015, Fontana 2020, Afyouni 2019.
- **Nur Sekundärquellen:** METR-Blog (Raten), JKP 2023 (82,4 %, Druckfassung nur auszugsweise), STW 1999 (nur Arbeitspapier 1998).
- **Nicht eingeholt:** Stichtag von GPT-3.5-turbo; 2026er MLE-bench-Werte (Selbstauskünfte, Kontamination offen); DOI der Erwiderung Lee & Chung 2025.
- **Eigene Rechnungen** (Teil D) sind keine Literatur, aber vom Prüfer unabhängig reproduziert. Die max-T-Demo lief nur mit 50 Paaren × 12 Lags und 300 Surrogaten; ihre Schwellen sind vorläufig.
