# Mechanismen M1–M12: Beweislage, KI-Baustein, A/B-Test

Stand: 30.11.2026 · Protokoll: docs/06 v0.4 · Datengrundlage: `research/evidenz.csv` (196 Studienzeilen), `research/ki-umsetzungen.csv` (36 Zeilen)

Noten je Aussage: A = Metaanalyse mit konsistentem Effekt oder Läsion + Experiment übereinstimmend · B = mehrere unabhängige Studien, teils repliziert · C = Einzelstudie oder nur Korrelation · D = widersprüchlich oder nicht repliziert. Im Zweifel gilt die schlechtere Note. Die Gesamtnote eines Mechanismus ist die Note seiner Kernaussage.

## Überblick

| # | Mechanismus | Note | Kern in einem Satz |
|---|---|---|---|
| M1 | Gedächtnis als Rohstoff | B | Hippocampus notwendig (Läsion + TMS, aber winzige n). Steigerung durch Episoden-Induktion **nicht belegt** (D: Metaanalyse g = 0,20, nach Bias-Korrektur ≈ 0). |
| M2 | Erzeugen vs. Bewerten | C | Die Arbeitsteilung DMN erzeugt / ECN bewertet ist vor allem korrelativ. Die DMN-Beteiligung ist kausal (B), aber uneinheitlich. |
| M3 | Semantisches Netz und Abruf | C | Netzstruktur und Abruf entfernter Assoziationen sind nur korrelativ und methodenabhängig. |
| M4 | Inkubation, Pause | B | Eine Metaanalyse findet d = 0,29 (gewichtet), heterogen. Eine neuere vorregistrierte Studie findet null. Der Vorteil anspruchsloser Pausen ist nicht repliziert (D). |
| M5 | Schlaf | C | Wagner 2004 und Lacaux 2021 sind nicht unabhängig repliziert. REM ist widersprüchlich (D). „Schlaf > Wach-Pause“ zeigt sich meist nicht. |
| M6 | Stimmung und Aktivierung | B | Positive Stimmung hat einen kleinen Effekt (Baas 2008: r = 0,15). Negative aktivierende Zustände sind widersprüchlich. |
| M7 | Neugier, Dopamin, Vorhersagefehler | B | Neugier → Gedächtnis ist metaanalytisch belegt (g = 0,44 Ziel / 0,13 beiläufig), aber nicht randomisiert. Dopamin → Kreativität: D. |
| M8 | Aufmerksamkeit, Meditation | B | Achtsamkeit d = 0,42 (Kontrollgruppen), stark vom Kontrolltyp abhängig. Open Monitoring → divergentes Denken (Colzato 2012) ist nicht repliziert (D). |
| M9 | Bewegung | B | Gehen d = 0,93 (Metaanalyse), Aktivität g = 0,47. Heterogen, Kleinstudien-Effekte, akute Einzelstudien uneinheitlich. |
| M10 | Expertise, Einstellung-Effekt | B | Der Einstellung-Effekt ist experimentell mehrfach gezeigt, aber ohne Metaanalyse. Hohe Expertise mildert ihn. |
| M11 | Frische Augen, Außenseiter | B | Außenseiter liefern neuere, aber weniger brauchbare Lösungen. Gutachter bestrafen Neuheit (kausal). Ferne Kombinationen: D. |
| M12 | Fünf Denkstil-Profile | D | Kreativität je Profil ist widersprüchlich oder nur in Einzelstudien belegt. Nur ADHS ↔ Gründungsverhalten erreicht B. Thiel = Anekdote. |

**Wichtigste Abweichungen von docs/01 und docs/08** (dort nicht geändert, nur zur Überarbeitung):
- docs/01 Baustein A (●●●): Madore 2015 gilt dort als repliziert. Die Metaanalyse Tomás 2026 und gescheiterte Replikationen widersprechen dem. Die Läsionsbasis ist n = 5.
- docs/01 Baustein C: Sio & Ormerod 2009 gewichtet d = 0,29, nicht 0,36. Neuere Null-Befunde, darunter McDaniel 2025 (vorregistriert).
- docs/08 T3 („B–“): Best 2015 ist nicht bestätigt, Note D. Zitierfehler in docs/08: Die DOI 10.3389/fpsyt.2022.909202 hat Erstautorin **Stolte** (nicht Hoogman). Die DOI 10.1177/10422587251392498 hat Erstautor **Tran** (nicht Wiklund).
- Rückzug: Colzato et al. 2014 (Mindfulness, 10.1007/s12671-014-0352-9) wurde 2025 zurückgezogen (Retraction Note 10.1007/s12671-025-02542-7).

## Methodik und Prüfung

- Suche in PubMed, OpenAlex, Semantic Scholar und CrossRef, Websuche nur ergänzend. Reihenfolge: Metaanalysen und Reviews, dann große oder vorregistrierte Studien, dann Replikationen und Gegenbefunde. Fünf Recherche-Agenten arbeiteten parallel (M1–M3, M4–M6, M7–M9, M10–M12, Teil B).
- Alle 208 DOIs wurden unabhängig per CrossRef bzw. arXiv-API aufgelöst; Erstautor und Jahr stimmen. CrossRef meldet bei sechs Arbeiten einen Rückzug oder eine Korrektur: Colzato 2014 zurückgezogen; Korrekturen bzw. Errata bei Marek 2022, Tomás 2026 (PLOS ONE), Bashmakova 2021, Wang 2019 und Pennisi 2020. Die Inhalte der Korrekturen wurden nur teilweise gelesen.
- Zweiter Schritt (Protokoll Schritt 6): Drei getrennte Prüf-Agenten haben jede Zeile gegen Abstract oder Volltext geprüft. Ergebnis: 45 Zeilen korrigiert (39 in evidenz.csv, 6 in ki-umsetzungen.csv) (z. B. Stolte 2022 n = 215 statt 470), 13 Notenänderungen, alle davon Abwertungen (M1.3, M3.2, M3.4 B→C; M11.2 C→D; M11.5 A→B; 8 KI-Zeilen B→C). Die Korrekturen sind eingearbeitet.
- **Grenzen:** Volltexte konnten nur für einen Teil der Arbeiten gelesen werden, der Rest nur als Abstract. Werte, die im zugänglichen Text fehlen, stehen als „nicht berichtet (Abstract)“ oder „[nicht geprüft: …]“ in der Tabelle. Einige Abstracts stammen aus Websuche-Auszügen (z. B. Davis 2009, Steindorf 2021, Irving 2024). Diese Zahlen sind vorläufig.
- Für die A/B-Tests gilt ein gemeinsamer Fallzahl-Rahmen (Normalnäherung, eigene Rechnung des Recherche-Agenten, vor Start per Pilot festlegen): Bei angenommener Basisrate von 20 % bestätigten Vorhersagen braucht ein Anstieg auf 30 % rund 294 vorab festgeschriebene Vorhersagen je Arm (zweiseitig, α = 0,05, Power 0,8); für 20 % → 27 % rund 575 je Arm (Normalnäherung, eigene Rechnung).

## M1 Gedächtnis als Rohstoff – Note B

### 1) Was passiert im Gehirn / in der Psyche
Neue Ideen werden aus gespeicherten Inhalten zusammengesetzt; der Hippocampus liefert dafür die flexible Verknüpfung von Gedächtnisinhalten. Patienten mit beidseitiger Hippocampus-Schädigung schneiden im Torrance-Test verbal und figural deutlich schlechter ab als gematchte Gesunde (n = 5 vs. 10) (Duff et al. 2013, [10.1002/hipo.22208](https://doi.org/10.1002/hipo.22208)), und auch im konvergenten Verbinden entfernter Wörter (Warren et al. 2016, [10.1002/hipo.22591](https://doi.org/10.1002/hipo.22591)). Eine TMS-Störung eines hippocampal gekoppelten Areals (Gyrus angularis) senkt bei Gesunden die Zahl der Ideen und die Hippocampus-Aktivität (Thakral et al. 2020, [10.1073/pnas.2003535117](https://doi.org/10.1073/pnas.2003535117)). Über Studien hinweg hängt Gedächtnis nur klein mit Kreativität zusammen (r = 0,19, 79 Studien, n = 12.846), und getragen wird das vor allem vom semantischen Abruf, nicht vom episodischen (Gerver et al. 2023, [10.3758/s13423-023-02303-4](https://doi.org/10.3758/s13423-023-02303-4)). Bei semantischer Demenz sinken Menge und Originalität der Ideen; die Ideenmenge hängt mit Grauer Substanz im linken anterioren Hippocampus zusammen (Paulin et al. 2020, [10.1016/j.neuroimage.2020.117073](https://doi.org/10.1016/j.neuroimage.2020.117073)).

### 2) Beweislage und Gegenbefunde
- **Kausal (M1.1, Note B):** Läsions- und Stimulationsdaten zeigen in dieselbe Richtung. Für Note A reicht es nicht: Die Läsionsdaten stammen aus einer sehr kleinen Patientengruppe eines Labors (n = 5), die TMS-Studie ist nicht repliziert, und die Patienten hatten teils auch semantische Defizite. Damit bleibt offen, ob der episodische oder der semantische Anteil zählt.
- **Kausal, aber nicht robust (M1.2, Note D):** Der Startbeleg Madore 2015 (n = 23 je Experiment; d = 0,52 in Experiment 1) hält nicht. Die erste Metaanalyse findet nur einen kleinen Effekt auf die Ideenmenge (g = 0,20), der nach Korrektur für Publikationsbias verschwindet (3PSM: g = 0,06; PET: g = −0,21, n. s.; RoBMA: starke Evidenz für Bias). Auf die Originalität gibt es keinen Effekt (Tomás et al. 2026, [10.3758/s13423-026-02859-x](https://doi.org/10.3758/s13423-026-02859-x)). Eine direkte Replikation scheiterte (Tomás Sánchez et al. 2025, [10.31234/osf.io/bvedh_v1](https://doi.org/10.31234/osf.io/bvedh_v1)) (Preprint), ebenso eine konzeptuelle Replikation (Ahmed et al. 2023, [10.1371/journal.pone.0286305](https://doi.org/10.1371/journal.pone.0286305)) und der Transfer bei Kindern (Tomás et al. 2026, [10.1371/journal.pone.0341294](https://doi.org/10.1371/journal.pone.0341294)). Das positive quantitative Review (Lauro 2024, [10.1016/j.neuropsychologia.2024.108884](https://doi.org/10.1016/j.neuropsychologia.2024.108884)) korrigiert nicht für Bias und wird von der Metaanalyse überholt.
- **Korrelativ (M1.3, Note C; vom Prüf-Agenten von B abgestuft, da nur korrelativ):** Der kleine Gedächtnis-Kreativitäts-Zusammenhang ist metaanalytisch belegt, aber nur korrelativ.
- **Folgerung:** Gedächtnis ist notwendig (Läsion). Dass man Kreativität durch einen kurzen Episoden-Abruf *steigern* kann, ist nicht belegt.

### 3) KI-Gegenstück im Edge-Finder
Anomalie-Archiv als Episodenspeicher: Jede Anomalie wird mit Rohdatenfenster, Kontext (Zeit, Quelle, Nachbarreihen) und späterem Ausgang gespeichert, nicht nur als Zusammenfassung. Vor dem Erklären ruft der Erklär-Agent die k ähnlichsten früheren Episoden ab (Episoden-RAG). Wegen M1.3 kommt ein semantischer Abruf hinzu (Mechanismuswissen, Arm C optional).

### 4) A/B-Test auf echten Daten
- **Arme:** A = Erklär-Agent erhält nur die aktuelle Anomalie mit Kennzahlen. B = zusätzlich 5 abgerufene konkrete frühere Episoden (Rohfenster + Ausgang). Gleiches Modell, gleiches Token-Budget (A wird mit neutralem Füllkontext gleicher Länge aufgefüllt).
- **Daten:** Anomalien aus Pegelonline, SMARD und Steam Community Market. Das Episodenarchiv wird nur aus Daten *vor* dem Anomaliezeitpunkt gebaut (kein Leck).
- **Primäre Messgröße:** Anteil bestätigter, vorab festgeschriebener Vorhersagen im Out-of-Sample-Backtest (Prüfer blind für den Arm).
- **Sekundär:** Neuheit (Embedding-Distanz zu früheren Hypothesen), Anzahl prüfbarer Hypothesen je Anomalie, Token/Kosten je bestätigter Vorhersage, Anteil Hypothesen, die nur eine alte Episode kopieren.
- **Fallzahl/Dauer (grob):** gepaart (dieselbe Anomalie in beiden Armen, McNemar): ca. 340 Anomalien, um +8 Prozentpunkte zu erkennen (Annahme: diskordante Paare 10 % vs. 18 %, α = 0,05, Power 0,8). Ungepaart ca. 450 je Arm (20 % → 28 %). Bei drei Quellen sind das voraussichtlich 4–8 Wochen.
- **Abbruch/Entscheidung:** Zwischenauswertung bei 50 %: Abbruch wegen Aussichtslosigkeit, wenn die obere 95-%-Grenze der Differenz < +3 pp liegt. Übernahme, wenn B ≥ A + 5 pp bei unterer KI-Grenze > 0 und Kosten je bestätigter Vorhersage ≤ 1,5 × A.
- **Vorab-Festschreibung:** Hypothesen, Messgröße, Fallzahl und Entscheidungsregel vor Start mit Zeitstempel (Git-Commit) festschreiben. Angesichts der menschlichen Befundlage (Effekt nach Bias-Korrektur null) ist ein Null-Ergebnis plausibel und muss berichtet werden.

### 5) Nicht geprüft
- Thakral 2020: n und Effektgröße [nicht geprüft: Volltext nur als Abstract abrufbar].
- Madore 2016, Madore 2017, Ahmed 2023, Tomás 2026 (Kinder), Tomás Sánchez 2025: n und Effektgrößen [nicht geprüft: nur Abstract gelesen].
- Gerver 2023: Heterogenität und Publikationsbias [nicht geprüft: nur Abstract].
- Weitere unabhängige Läsionsstudien zu Hippocampus und divergentem Denken: keine gefunden [Suche in PubMed/OpenAlex ohne weitere Treffer].

## M2 Erzeugen vs. Bewerten – Note C

### 1) Was passiert im Gehirn / in der Psyche
Im gängigen Modell erzeugt das Default Mode Network (DMN) Ideen, und das exekutive Kontrollnetz (ECN) bewertet und kombiniert sie. Menschen mit hoher Kreativität zeigen eine stärkere Kopplung von Default-, Salienz- und Kontrollnetz, die sich auf externe Stichproben übertragen ließ (n = 163) (Beaty et al. 2018, [10.1073/pnas.1713532115](https://doi.org/10.1073/pnas.1713532115)). Läsionen im rechten medialen Präfrontalkortex (DMN) stören das Erzeugen entfernter Ideen; Läsionen im linken rostrolateralen Präfrontalkortex (Kontrollnetz) stören das passende Kombinieren (Bendetowicz et al. 2017, [10.1093/brain/awx294](https://doi.org/10.1093/brain/awx294)). Verdecktes Neurofeedback, das die DMN-ECN-Kopplung trainiert, steigerte die Originalität (n = 15 vs. 15) (Luchini et al. 2025, [10.1093/cercor/bhaf065](https://doi.org/10.1093/cercor/bhaf065)). Direkte Stimulation von DMN-Knoten verschlechtert divergentes Denken (Shofty et al. 2022, [10.1038/s41380-021-01403-8](https://doi.org/10.1038/s41380-021-01403-8)); (Bartoli et al. 2024, [10.1093/brain/awae199](https://doi.org/10.1093/brain/awae199)). Anodale tDCS über dem linken lateralen Frontalkortex fördert Kreativität leicht (145 Studien, n = 8.399) (Chan et al. 2025, [10.1016/j.neubiorev.2025.106237](https://doi.org/10.1016/j.neubiorev.2025.106237)).

### 2) Beweislage und Gegenbefunde
- **Arbeitsteilung + Kopplung (M2.1, Note C):** Die Arbeitsteilung „DMN erzeugt, ECN bewertet“ stützt sich auf eine Korrelationsstudie (Beaty 2018), eine Läsionsstudie (Bendetowicz) und ein kleines Neurofeedback-Experiment (n = 30). Keine davon ist unabhängig repliziert. Die ALE-Metaanalysen finden jeweils andere Cluster und keine saubere DMN/ECN-Trennung: Cogdell-Brooke 2020 betont das semantische Kontrollnetz (Cogdell-Brooke et al. 2020, [10.1002/hbm.25170](https://doi.org/10.1002/hbm.25170)), Wu 2015 laterale PFC/Parietal/ACC (Wu et al. 2015, [10.1002/hbm.22801](https://doi.org/10.1002/hbm.22801)), Kuang 2022 IPL/Cuneus/MFG (Kuang et al. 2022, [10.1002/hbm.26029](https://doi.org/10.1002/hbm.26029)).
- **DMN kausal beteiligt (M2.2, Note B):** Zwei unabhängige Stimulationsstudien bei Patienten (Shofty n = 13, davon 9 DMN-stimuliert; Bartoli 13 mit Stereo-EEG, davon 9 stimuliert) zeigen eine kausale Beteiligung. Sie widersprechen sich aber darin, welche Dimension leidet: bei Shofty die Flüssigkeit, bei Bartoli die Originalität. Ein Netzwerk-Mapping von Metaanalyse-Koordinaten, mit Läsionsdaten nur abgeglichen, findet einen gemeinsamen Schaltkreis (negative Konnektivität zum rechten Frontalpol, repliziert mit 691 Personen), und Schäden daran bewirken Ab- *und* Zunahmen der Kreativität (Kutsche et al. 2025, [10.1001/jamanetworkopen.2024.59297](https://doi.org/10.1001/jamanetworkopen.2024.59297)). Das ist kein DMN-vs.-ECN-Bild.
- **tDCS (M2.3, Note B):** Zwei Metaanalysen finden einen kleinen positiven Effekt erregender Stimulation (Chen et al. 2022, [10.31234/osf.io/nza2f](https://doi.org/10.31234/osf.io/nza2f)) (Preprint). Derselbe Ort verbessert aber viele andere Prozesse; der Effekt ist also nicht kreativitätsspezifisch. Effektgrößen [nicht geprüft].
- **Methodik (M2.4, Note B):** Brain-wide-Korrelationen mit typischen Stichproben (~25) sind inflationiert und kaum reproduzierbar (Marek et al. 2022, [10.1038/s41586-022-04492-9](https://doi.org/10.1038/s41586-022-04492-9)). Läsions- und Interventionsdaten wiegen deshalb mehr.
- **Folgerung:** Kausal belegt ist, dass Generator-Areale (DMN) und frontale Kontrolle beitragen. Die saubere Rollenteilung und der Nutzen der *Kopplung* sind nur schwach belegt.

### 3) KI-Gegenstück im Edge-Finder
Erzeuger (Erklär-Agent, DMN-Analog) und Bewerter (ECN-Analog) sind schon getrennt. Neu zu prüfen ist die *Kopplung*: ein interner Kritiker, der Hypothesen vor dem Backtest auf Prüfbarkeit, Plausibilität und Neuheit bewertet und dem Erzeuger Rückmeldung gibt (Erzeugen–Bewerten-Schleife). Der Backtest-Prüfer bleibt davon getrennt und blind, sonst verschmilzt der Bewerter mit der Wahrheitsprüfung.

### 4) A/B-Test auf echten Daten
- **Arme:** A = Erzeuger liefert in einem Durchgang N Hypothesen, ein Kritiker filtert danach (getrennt, ohne Rückmeldung). B = 3 Runden Erzeugen → Kritik → Überarbeiten (gekoppelt). Gleiches Gesamt-Token-Budget, gleiche Zahl eingereichter Vorhersagen je Anomalie.
- **Daten:** dieselben Anomalien aus Pegelonline, SMARD und Steam. Zuweisung randomisiert oder gepaart.
- **Primäre Messgröße:** Anteil bestätigter, vorab festgeschriebener Vorhersagen im Out-of-Sample-Backtest.
- **Sekundär:** Neuheit (Embedding-Distanz), Vielfalt (Anzahl Hypothesen-Cluster), Anteil formal prüfbarer Vorhersagen, Token/Kosten je bestätigter Vorhersage. Kontrollpunkt: Sinkt die Neuheit in B (Kritiker glättet)?
- **Fallzahl/Dauer:** wie M1, gepaart ca. 340 Anomalien für +8 pp, sonst ca. 450 je Arm; 4–8 Wochen.
- **Abbruch/Entscheidung:** Abbruch bei 50 %, wenn die obere 95-%-Grenze < +3 pp liegt. Übernahme von B nur bei ≥ +5 pp (untere Grenze > 0) und ohne Neuheitsverlust > 10 %. Sonst bleibt das einfachere A.
- **Vorab-Festschreibung:** Prompts, Kritiker-Rubrik, Rundenzahl, Messgrößen und Entscheidungsregel vor Start per Git-Commit fixieren.

### 5) Nicht geprüft
- Vorhersagegüte (r) des CPM-Modells in Beaty 2018 und n der externen Stichproben [nicht geprüft: Volltext nur als Abstract].
- Bendetowicz 2017: n [nicht geprüft: Paywall].
- Luchini 2025, Shofty 2022, Bartoli 2024: Effektgrößen [nicht geprüft: nur Abstract bzw. Zahlen nicht extrahiert].
- tDCS-Metaanalysen (Chan 2025, Chen 2022): gepoolte Effektgrößen, Heterogenität, Bias [nicht geprüft: nur Abstract]; Publikationsstatus Chen 2022 [nicht geprüft].
- Unabhängige Replikation der CPM-Vorhersage von Kreativität: keine gefunden.

## M3 Semantisches Netz und Abruf – Note C

### 1) Was passiert im Gehirn / in der Psyche
Ideen entstehen, wenn der Abruf von einem Begriff zu entfernten Begriffen springt; das hängt von der Struktur des semantischen Gedächtnisses ab. Gruppennetze hoch kreativer Personen sind stärker vernetzt und zerfallen weniger in Teile (n = 66 analysiert, 33 + 33) (Kenett et al. 2014, [10.3389/fnhum.2014.00407](https://doi.org/10.3389/fnhum.2014.00407)) und sind robuster gegen das Entfernen von Verbindungen (Kenett et al. 2018, [10.1073/pnas.1717362115](https://doi.org/10.1073/pnas.1717362115)). Wer spontan weit entfernte Wörter nennt, schneidet in Kreativitätstests besser ab (n = 8.914; AUT-Originalität r = 0,32) (Olson et al. 2021, [10.1073/pnas.2022340118](https://doi.org/10.1073/pnas.2022340118)). Metaanalytisch liegt der Zusammenhang zwischen semantischer Distanz und Kreativität bei r = 0,38 (Li et al. 2023, [10.3724/sp.j.1042.2023.00519](https://doi.org/10.3724/sp.j.1042.2023.00519)). Experimentell liefern dünn vernetzte Reizwörter originellere, aber weniger Ideen (Beaty et al. 2022, [10.1080/13546783.2022.2076742](https://doi.org/10.1080/13546783.2022.2076742)).

### 2) Beweislage und Gegenbefunde
- **Netzstruktur (M3.1, Kernaussage, Note C):** Die Belege sind korrelativ, oft gruppenbasiert und hängen an Analyseentscheidungen. Mit individuellen Netzen trat der Zusammenhang nur bei einer von drei Filtermethoden auf (Benedek et al. 2017, [10.1080/13546783.2016.1278034](https://doi.org/10.1080/13546783.2016.1278034)). Die Mediation Konnektivität → Netz → Alltagskreativität ist querschnittlich (Ovando-Tellez et al. 2022, [10.1126/sciadv.abl4294](https://doi.org/10.1126/sciadv.abl4294)). Der Schulvergleich (Montessori vs. Regelschule) ist quasi-experimentell ohne Randomisierung (Denervaud et al. 2021, [10.1038/s41539-021-00113-8](https://doi.org/10.1038/s41539-021-00113-8)).
- **Abruf entfernter Assoziationen (M3.2, Note C; vom Prüf-Agenten von B abgestuft, da nur korrelativ):** Große, teils präregistrierte Studie plus Metaanalyse, aber nur korrelativ und mit sehr hoher Heterogenität (I² = 92 %). Ausgearbeitete Ideen korrelieren negativ mit semantischer Distanz (r = −0,53). Forward Flow sagt Kreativität auch nach Kontrolle für Intelligenz vorher (Gray et al. 2019, [10.1037/amp0000391](https://doi.org/10.1037/amp0000391)).
- **Kausal (M3.3, Note B):** Manipulation der Reizwort-Dichte (4 Studien) und semantische Demenz (Paulin et al. 2020, [10.1016/j.neuroimage.2020.117073](https://doi.org/10.1016/j.neuroimage.2020.117073)) zeigen, dass Wissensstruktur und -menge die Ideenproduktion steuern. Es gibt dabei einen Zielkonflikt zwischen Menge und Originalität.
- **Einschränkung (M3.4, Note C; vom Prüf-Agenten von B abgestuft, da nur korrelativ):** Intelligenz korreliert mit divergentem Denken (r = 0,25; 112 Studien, n = 34.610) (Gerwig et al. 2021, [10.3390/jintelligence9020023](https://doi.org/10.3390/jintelligence9020023)), und Abruffähigkeit erklärt einen eigenen Anteil (Benedek 2017). Dass flexible Netze mit Wissen und Intelligenz konfundiert sind (Li et al. 2024, [10.1016/j.lindif.2024.102426](https://doi.org/10.1016/j.lindif.2024.102426)), konnte ich nicht prüfen (kein Abstract, Paywall).

### 3) KI-Gegenstück im Edge-Finder
Ein Konzeptgraph über Variablen, Märkte und Mechanismen (Knoten aus Archiv, Kartograf und Irrtumsliste; Kanten aus Embedding-Ähnlichkeit und beobachteter Ko-Anomalie). Ein Abrufmodul liefert dem Erklär-Agenten gezielt Konzepte in *mittlerer* semantischer Distanz zur Anomalie als Zutaten, nicht maximal entfernte; so lässt sich der Zielkonflikt Menge/Originalität und die negative Korrelation mit Ausarbeitung abfedern. Messbar wird das über eine DAT-artige Distanz der erzeugten Hypothesen.

### 4) A/B-Test auf echten Daten
- **Arme:** A = Erklär-Agent ohne Zusatzkonzepte (Standardprompt). B = Prompt mit 3 Konzepten aus dem Graphen in mittlerer Distanz (vorab definiertes Perzentilband der Kosinus-Distanz, z. B. 50.–80. Perzentil). Optionaler Arm C = maximal entfernte Konzepte (prüft den Zielkonflikt). Gleiches Token-Budget.
- **Daten:** Anomalien aus Pegelonline, SMARD und Steam; der Graph wird nur aus Daten vor dem Anomaliezeitpunkt gebaut.
- **Primäre Messgröße:** Anteil bestätigter, vorab festgeschriebener Vorhersagen im Out-of-Sample-Backtest.
- **Sekundär:** mittlere semantische Distanz der Hypothesen zur Anomalie und zueinander, Anzahl Hypothesen, Anteil quellenübergreifender Hypothesen (z. B. Strom ↔ Pegel), Token/Kosten je bestätigter Vorhersage.
- **Fallzahl/Dauer:** gepaart ca. 340 Anomalien für +8 pp (bei drei Armen ca. 450 je Vergleich wegen Mehrfachtest-Korrektur); 6–10 Wochen.
- **Abbruch/Entscheidung:** wie M1. Zusätzlich: Steigt in B die Neuheit, aber sinkt die Trefferquote um > 3 pp, wird B nur im Erkundungsbudget eingesetzt, nicht im Hauptpfad.
- **Vorab-Festschreibung:** Distanzband, Embedding-Modell, Graph-Stichtag, Prompts und Entscheidungsregel vor Start per Git-Commit fixieren.

### 5) Nicht geprüft
- Li, Beaty, Luchini, Hu & Kenett 2024: Design, n, Effekte [nicht geprüft: kein Abstract in PubMed/OpenAlex/Semantic Scholar/CrossRef, Volltext Paywall].
- Kenett 2018: n [nicht geprüft: nur Significance-Text abrufbar]; Ovando-Tellez 2022, Benedek 2017, Gray 2019, Beaty 2022: n und Effektgrößen [nicht geprüft: nur Abstract].
- Kritik von Rossiter (2020) an Forward Flow: nur über die Erwiderung von Kenett 2020 auffindbar (10.1037/amp0000700) [nicht geprüft: Kritik nicht gelesen].
- Li 2023 (Metaanalyse, chinesischsprachige Zeitschrift): nur englisches Abstract gelesen.
- Gescheiterte Replikationen zur Netzstruktur-Hypothese: keine expliziten gefunden; Benedek 2017 ist der stärkste methodische Gegenbefund.

## M4 Inkubation, Pause – Note B

### 1) Was passiert im Gehirn / in der Psyche
Wer ein Problem kurz beiseitelegt, löst es danach im Mittel besser. Die einzige Metaanalyse findet über 117 Studien einen gewichteten Random-Effects-Mittelwert von d = 0,29 (95 %-KI 0,21–0,39; ungewichtet 0,36), mit deutlicher Heterogenität und ohne Hinweis auf Publikationsbias ([Sio & Ormerod 2009](https://doi.org/10.1037/a0014212)). Der Effekt ist bei divergenten Aufgaben und nach längerer Vorbereitung größer. Experimente deuten auf unbewusste Weiterverarbeitung (spreading activation) statt bloßes Vergessen hin ([Gilhooly et al. 2013](https://doi.org/10.1080/13546783.2012.749812); [Sio et al. 2016](https://doi.org/10.3758/s13421-016-0684-x)). Eine sofortige Pause wirkte stärker als eine verzögerte ([Gilhooly et al. 2012](https://doi.org/10.3758/s13421-012-0199-z)).

### 2) Beweislage und Gegenbefunde
Der Grundeffekt ist kausal belegt (randomisierte Pausen-Experimente), aber nicht robust. Neuere Studien finden keinen Effekt: [Steindorf et al. 2021](https://doi.org/10.1037/aca0000373) sowie die vorregistrierte Studie [McDaniel et al. 2025](https://doi.org/10.1038/s41598-025-09736-y) (n = 200), die keinen Unterschied zur Kontrolle ohne Pause zeigte. [Kazemian et al. 2024](https://doi.org/10.1177/02762374231217638) (n = 64) fand keinen Unterschied zwischen vier Pausentätigkeiten; ohne Bedingung ohne Pause prüft das nur M4.2 (Art der Tätigkeit), nicht den Pauseneffekt. Die Behauptung, eine *anspruchslose* Pausentätigkeit sei besonders gut ([Baird et al. 2012](https://doi.org/10.1177/0956797612446024)), ist nicht repliziert: [Murray et al. 2024](https://doi.org/10.1037/aca0000420) (N = 443) und Steindorf 2021 scheitern; daher Note D. Dass mehr Gedankenwandern mit mehr Kreativität einhergeht, ist nur **korrelativ** und widersprüchlich: positiv bei [Tan et al. 2015](https://doi.org/10.1080/10400419.2015.1088290) und [Leszczynski et al. 2017](https://doi.org/10.1038/s41598-017-10616-3), null bei [Smeekens & Kane 2016](https://doi.org/10.1037/aca0000046), bei McDaniel 2025 nur mit einem von zwei Maßen. Nach [Irving et al. 2024](https://doi.org/10.1037/aca0000516) hilft Gedankenwandern nur bei mäßig fesselnden Tätigkeiten; nach [Teng & Lien 2022](https://doi.org/10.1371/journal.pone.0267187) zählt eher die Vielfalt als die Menge der Gedanken. Gesamtnote B: eine Metaanalyse mit positivem, aber heterogenem Effekt, dazu neuere Null-Befunde.

### 3) KI-Gegenstück im Edge-Finder
Baustein „Pausen-Warteschlange“: Hat der Erklär-Agent zu einer Anomalie nach einem ersten Durchgang keine prüfbare Hypothese, wird die Episode zurückgestellt. Nach einer festen Wartezeit (z. B. 24 h, mit neuen Daten aus dem Archiv) folgt ein zweiter Versuch mit frischem Kontext: ohne den Gesprächsverlauf des ersten Versuchs, nur mit Anomalie und Irrtumsliste. Das Analogon zur „anspruchslosen Tätigkeit“ ist optional: Der Agent bearbeitet dazwischen andere, nicht verwandte Episoden.

### 4) A/B-Test auf echten Daten
- **Arme:** A = sofortiger zweiter Versuch im selben Kontext (gleiches Token-Budget). B = zweiter Versuch nach 24 h, frischer Kontext. Optionaler Arm C = B plus dazwischen andere Episoden.
- **Daten:** Anomalien aus Pegelonline (Wasserstände) und SMARD (Strom); Steam als Robustheitscheck.
- **Primäre Messgröße:** Anteil bestätigter, vorab festgeschriebener Vorhersagen im Out-of-Sample-Backtest des getrennten Prüfers.
- **Sekundär:** Neuheit der Hypothesen (Embedding-Distanz zum Archiv), Anzahl prüfbarer Hypothesen je Episode, Token-Kosten je bestätigter Vorhersage.
- **Fallzahl/Dauer:** Randomisierung je Episode. Bei erwarteten Trefferquoten von 20 % gegen 30 % braucht man rund 300 Episoden je Arm (α = 0,05, Power 0,8), also ca. 6–10 Wochen Live-Betrieb.
- **Entscheidung:** B wird übernommen, wenn der Unterschied der Trefferquote ≥ 5 Prozentpunkte beträgt und das 95%-KI über 0 liegt, bei Kosten ≤ 1,2 × A. Abbruch bei Nutzlosigkeit nach der Hälfte der Fälle (bedingte Power < 10 %).
- **Vorab-Festschreibung:** Hypothesen, Messgrößen, Analyse und Abbruchregel werden vor Start mit Zeitstempel ins Repo geschrieben. Die Arm-Zuordnung darf der Prüfer nicht sehen.

### 5) Nicht geprüft
- Volltexte von Baird 2012, Steindorf 2021, Irving 2024 und Murray 2024 (Paywall): n und Effektgrößen fehlen, Präregistrierung bei Murray und Irving unklar.
- Moderator-Koeffizienten in Sio & Ormerod 2009 (Pausentätigkeit) nicht extrahiert.
- Keine neuere Metaanalyse zur Inkubation nach 2009 gefunden. Ob es eine gibt, ist nicht geprüft; Semantic Scholar war rate-limitiert.

## M5 Schlaf (N1, REM, Tiefschlaf) – Note C

### 1) Was passiert im Gehirn / in der Psyche
Schlaf nach einer Lernphase kann Gedächtnisinhalte so umbauen, dass eine verborgene Regel bewusst wird. Nach Nachtschlaf fanden mehr als doppelt so viele Probanden die Regel in der Number Reduction Task ([Wagner et al. 2004](https://doi.org/10.1038/nature02223)). Folgestudien derselben Gruppe verorten den Effekt im Tiefschlaf: früher, SWS-reicher Schlaf hilft mehr als später, REM-reicher Schlaf, bei Yordanova allerdings nur für Personen mit implizitem Regelwissen vor dem Schlaf ([Yordanova et al. 2008](https://doi.org/10.1101/lm.897908); [Verleger et al. 2013](https://doi.org/10.5709/acp-0143-8)). Für REM wird eine Lockerung von Assoziationen angenommen ([Cai et al. 2009](https://doi.org/10.1073/pnas.0900271106); [Walker et al. 2002](https://doi.org/10.1016/s0926-6410%2802%2900134-9)). In der Einschlafphase N1 stieg die Einsichtsrate auf 83 % gegenüber 30 % bei Wachbleibenden ([Lacaux et al. 2021](https://doi.org/10.1126/sciadv.abj5866)). Gezielte Hinweise im Schlaf (Duft, Ton) sollen die Aufgabe reaktivieren ([Ritter et al. 2012](https://doi.org/10.1111/j.1365-2869.2012.01006.x); [Konkoly et al. 2026](https://doi.org/10.1093/nc/niaf067)).

### 2) Beweislage und Gegenbefunde
Alle Kernbefunde sind experimentell. Die Gruppen nach Schlafstadium (N1/N2) bei Lacaux sind aber **beobachtet, nicht randomisiert**; das ist ein quasi-kausales Design. Der NRT-Effekt (M5.1, C) stammt überwiegend aus einer Arbeitsgruppe; eine unabhängige direkte Replikation wurde nicht gefunden. Zudem reicht bei der NRT schon 10 min ruhiges Wachsein ([Craig et al. 2018](https://doi.org/10.1016/j.cortex.2018.09.009)). REM als Kreativitätsphase (M5.2) ist widersprüchlich (D): [Landmann et al. 2016](https://doi.org/10.5665/sleep.5556) findet keine Reorganisation, und [Bieth et al. 2026](https://doi.org/10.1038/s42003-026-10354-1) sieht unter REM zwar einen Umbau des semantischen Netzes, aber kein besseres Lösen. Am besten belegt ist die Gegenaussage M5.4 (B): Schlaf bringt bei klassischen Einsichtsaufgaben und offenen Problemen nichts über eine Wach-Pause hinaus ([Brodt et al. 2018](https://doi.org/10.1093/sleep/zsy155); [Schönauer et al. 2018](https://doi.org/10.3389/fnhum.2018.00072); [Hołda et al. 2020](https://doi.org/10.3389/fpsyg.2020.00559)). N1 (M5.3, C) stützt sich auf zwei kleine Studien; [Haar Horowitz et al. 2023](https://doi.org/10.1038/s41598-023-31361-w) hatte rund 12 Personen je Gruppe. Eine Metaanalyse zu Schlaf und Einsicht/Kreativität wurde nicht gefunden. Ein systematisches Review zu Schlafentzug sieht eher Schaden, bei schwacher Studienqualität ([Lim et al. 2024](https://doi.org/10.1080/10400419.2024.2343508)). Gesamtnote C: Die spektakulären Einzelbefunde sind nicht unabhängig repliziert, und die Null-Befunde sind zahlreicher.

### 3) KI-Gegenstück im Edge-Finder
Baustein „Nacht-Replay mit Einschlaf-Modus“: Nachts werden Episoden aus dem Anomalie-Archiv abgespielt. Variante N1: kurzer Durchgang mit erhöhter Sampling-Temperatur und lockeren Assoziationen zwischen Episoden verschiedener Quellen (Pegel × Strom). Er wird nach einer festen Zahl von Schritten abgebrochen, bevor er abdriftet; das entspricht dem Befund „nicht zu tief“. Die Kandidaten gehen am Morgen als normale Hypothesen mit festgeschriebener Vorhersage an den Prüfer. Wegen M5.4 muss der Replay gegen eine bloße Pause (M4) antreten, nicht nur gegen „sofort“.

### 4) A/B-Test auf echten Daten
- **Arme:** A = Pausen-Warteschlange ohne Replay (24 h, frischer Kontext; Kontrolle für M5.4). B = gleiche Pause plus nächtlicher Replay im N1-Modus (hohe Temperatur, kurz, Abbruch nach k Schritten). Optional C = Replay mit niedriger Temperatur (Konsolidierung ohne Lockerung).
- **Daten:** Pegelonline und SMARD (quellenübergreifende Kombinationen), Steam als zweite Domäne.
- **Primäre Messgröße:** Anteil bestätigter, vorab festgeschriebener Vorhersagen im Out-of-Sample-Backtest.
- **Sekundär:** Anteil quellenübergreifender Hypothesen, Neuheit (Distanz zum Archiv), Anteil vom Prüfer verworfener Hypothesen (Fehlalarm), Token-Kosten des Replays.
- **Fallzahl/Dauer:** ca. 300 Episoden je Arm; bei ca. 10 neuen Episoden pro Nacht 8–12 Wochen. Alternativ Backfill auf historischen Daten mit strikt zeitlich getrennter Prüfung.
- **Entscheidung:** B wird übernommen, wenn die Trefferquote ≥ 5 Prozentpunkte über A liegt (95%-KI > 0) und die Fehlalarmquote nicht steigt. Sonst bleibt es bei der reinen Pause (M4).
- **Vorab-Festschreibung:** Temperatur, k, Messgrößen und Analyse werden vor Start im Repo festgelegt; keine Parameterjagd während des Tests.

### 5) Nicht geprüft
- Volltext Wagner 2004 (Paywall): n und Prozentwerte nur als „mehr als doppelt“ (Abstract).
- n bei Cai 2009, Sio 2012, Ritter 2012 und Konkoly 2026 nicht im Abstract; Präregistrierung bei Konkoly 2026 nicht geprüft. (Bieth 2026 vom Prüf-Agenten nachgetragen: n = 84 analysiert, nicht präregistriert.)
- Eine unabhängige direkte Replikation von Lacaux 2021 wurde nicht gefunden. Ob es sie gibt, ist ungeprüft (Suche über OpenAlex-Zitationen und PubMed).
- Keine Metaanalyse Schlaf × Kreativität gefunden; ihr Fehlen ist nicht abschließend geprüft.

## M6 Stimmung und Aktivierung – Note B

### 1) Was passiert im Gehirn / in der Psyche
Positive Stimmung steigert Kreativität leicht gegenüber neutraler Stimmung (r = 0,15). Negative Stimmung unterscheidet sich im Mittel nicht von neutraler ([Baas et al. 2008](https://doi.org/10.1037/a0012815)). Eine zweite, unabhängige Metaanalyse bestätigt das, findet aber starke Abhängigkeit von Vergleichsstimmung und Aufgabe sowie einen kurvilinearen Intensitätseffekt ([Davis 2009](https://doi.org/10.1016/j.obhdp.2008.04.001)). Nach dem Dual-Pathway-Modell wirken aktivierende Stimmungen über zwei Wege: positiv über Flexibilität, negativ über Ausdauer ([De Dreu et al. 2008](https://doi.org/10.1037/0022-3514.94.5.739); [Nijstad et al. 2010](https://doi.org/10.1080/10463281003765323)). Stress wirkt nach umgekehrtem U: Zeitdruck und unkontrollierbarer Stress schaden ([Byron et al. 2010](https://doi.org/10.1037/a0017868); [Huang & Yu 2025](https://doi.org/10.1016/j.neubiorev.2025.106113)).

### 2) Beweislage und Gegenbefunde
M6.1 (B) ist überwiegend kausal belegt, weil die Metaanalysen vor allem Stimmungsinduktions-Experimente enthalten, ist aber klein und moderatorabhängig. Publikationsbias konnte nicht geprüft werden (Volltexte Paywall). Die Kausalrichtung ist nicht nur einseitig: Divergentes Denken hebt selbst die Stimmung ([Akbari Chermahini & Hommel 2011](https://doi.org/10.1007/s00426-011-0358-z)). Korrelative Befunde zu Stimmung und Kreativität lassen sich daher nicht kausal lesen. M6.2 (B): aktivierende positive Stimmungen schlagen deaktivierende positive. Die Theorie dazu stammt aber überwiegend aus einer Arbeitsgruppe. M6.3 ist widersprüchlich (D): Angst senkt Kreativität ([Byron & Khazanchi 2011](https://doi.org/10.1177/0146167210392788)), Ärger geht mit höherer Kreativität einher (r = 0,184), teils getragen von „böswilliger“ Kreativität ([Xing et al. 2024](https://doi.org/10.1080/02699931.2024.2392614)). Der Persistenz-Pfad für Furcht ist also nicht gestützt. M6.4 (B): Zwei Metaanalysen stimmen beim Schaden starken Stresses überein (gesamt d = −0,20; Zeitdruck/physischer Stress d = −0,45). Der Nutzen milden Drucks war bei Huang & Yu 2025 nicht signifikant.

### 3) KI-Gegenstück im Edge-Finder
Baustein „Modus-Regler“ (Analogon, keine Emotion): ein globaler Zustand mit zwei Achsen. Valenz/Weite steuert die Breite der Suche (Temperatur, Anzahl verschiedener Hypothesen-Kategorien). Aktivierung steuert das Rechenbudget je Episode. Der Gegenpol zu Stress ist ein künstlicher Zeitdruck (kleines Token-Budget, kurze Frist). Erwartung aus M6.4: Ein knappes Budget verschlechtert die Hypothesen, ein moderates Budget mit „Wettbewerb“ (Inseln konkurrieren) schadet nicht.

### 4) A/B-Test auf echten Daten
- **Arme:** A = Standard (mittlere Temperatur, normales Budget). B = „aktiviert-weit“ (höhere Temperatur + Pflicht zu ≥ 3 verschiedenen Hypothesen-Kategorien, gleiches Budget). C = „Zeitdruck“ (50 % Budget, harte Frist). C dient zum Test von M6.4, nicht zur Übernahme.
- **Daten:** SMARD und Pegelonline; Steam-Preisanomalien als dritte Domäne.
- **Primäre Messgröße:** Anteil bestätigter, vorab festgeschriebener Vorhersagen im Out-of-Sample-Backtest.
- **Sekundär:** Kategorienvielfalt (Flexibilität), Neuheit, Anzahl Hypothesen je Episode, Token-Kosten je bestätigter Vorhersage.
- **Fallzahl/Dauer:** ca. 300 Episoden je Arm; als Backfill auf Archiv-Episoden in 2–4 Wochen machbar, da kein Warten nötig.
- **Entscheidung:** B wird übernommen, wenn die Trefferquote ≥ 5 Prozentpunkte über A liegt (KI > 0) bei höchstens gleichen Kosten je Treffer. Liegt C ≥ 5 Prozentpunkte unter A, wird eine Mindestbudget-Regel eingeführt.
- **Vorab-Festschreibung:** Temperaturen, Budgets, Kategorienschema und Analyse werden vor Start im Repo festgelegt.

### 5) Nicht geprüft
- Volltexte Baas 2008 und Davis 2009 (Paywall): Publikationsbias, Heterogenität und Subgruppen-Effektgrößen nicht geprüft. Davis-Abstract nur über die Websuche (EconPapers/ERIC) gelesen.
- n bei De Dreu 2008 und Akbari Chermahini & Hommel 2011 nicht im Abstract.
- Keine vorregistrierte Großreplikation zu „positive Stimmung → Kreativität“ gefunden. Ob eine existiert, ist nicht abschließend geprüft.
- Eine eigene Metaanalyse zu Arousal/Aktivierung unabhängig von der Valenz wurde nicht gefunden.

## M7 Neugier, Dopamin, Vorhersagefehler – Note B

### 1) Was passiert im Gehirn / in der Psyche
Neugier auf eine Antwort aktiviert Belohnungsareale (Mittelhirn, Nucleus accumbens) und verbessert das Behalten dieser Antwort ([Gruber et al. 2014](https://doi.org/10.1016/j.neuron.2014.08.060); [Kang et al. 2009](https://doi.org/10.1111/j.1467-9280.2009.02402.x)). Beiläufig gezeigtes Material profitiert ebenfalls, aber nur wenig und nur kurz nach Auslösen der Neugier ([Radhakrishna & Padakannaya 2026](https://doi.org/10.3758/s13423-025-02800-8); [Murphy et al. 2021](https://doi.org/10.1101/lm.052241.120)). Der Effekt hält 12 Stunden und hängt nicht von Schlaf ab ([Stare et al. 2018](https://doi.org/10.1080/17588928.2018.1513399)). Wer vorab eine Vorhersage festlegt, reagiert stärker überrascht auf erwartungswidrige Ergebnisse und lernt sie besser ([Brod et al. 2018](https://doi.org/10.1016/j.learninstruc.2018.01.013); [Brod et al. 2022](https://doi.org/10.3758/s13423-022-02124-x)). Neugier als Persönlichkeitszug korreliert mit Kreativität, stark aber nur in Selbstauskünften ([Schutte & Malouff 2019](https://doi.org/10.1002/jocb.421)).

### 2) Beweislage und Gegenbefunde
Der Neugier-Gedächtnis-Effekt ist robust: Metaanalyse über 47 Studien, g = 0,44 für Zielinformation, g = 0,13 für beiläufige Information ([Radhakrishna & Padakannaya 2026](https://doi.org/10.3758/s13423-025-02800-8)). Er ist aber nicht kausal im strengen Sinn, denn Neugier wird je Frage gemessen, nicht zufällig zugeteilt; daher Note B statt A. Die Hirnkopplung Mittelhirn–Hippocampus ist korrelativ und in Gruber 2014 grenzwertig (Pearson r = 0,432, p = .032, verfehlt α = .025; Spearman r = 0,477, p = .020, erreicht es). Für Neugier → Kreativität gibt es ein Experiment ([Hagtvedt et al. 2019](https://doi.org/10.1016/j.obhdp.2018.10.007)), sonst Korrelationen; mit fremdbeurteilter Kreativität nur r = 0,16 ([Schutte & Malouff 2019](https://doi.org/10.1002/jocb.421)). Die Dopamin-Kreativitäts-These ist schwach (Note D): Die Blinkrate-Befunde ([Chermahini & Hommel 2010](https://doi.org/10.1016/j.cognition.2010.03.007); [Agnoli et al. 2022](https://doi.org/10.1007/s00426-022-01658-y)) stehen auf einem Proxy, der in PET-Studien nicht mit Dopamin-Synthese korreliert ([Sescousse et al. 2018](https://doi.org/10.1111/ejn.13895); [van den Bosch et al. 2023](https://doi.org/10.7554/eLife.83161)). Die Parkinson-Einzelstudie mit besserem divergentem Denken unter Dopamin-Therapie ([Faust-Socher et al. 2014](https://doi.org/10.1002/ana.24181)) hält in der Metaanalyse nicht: d = −0,095 ([Colautti et al. 2026](https://doi.org/10.1007/s10072-026-09234-7)). Ob ein vorzeichenbehafteter Vorhersagefehler deklaratives Lernen treibt, ist nach einer Replikation mit Konfundierungsnachweis offen ([De Loof et al. 2018](https://doi.org/10.1371/journal.pone.0189212); [Gurunandan et al. 2026](https://doi.org/10.3758/s13421-026-01864-8)). Der Vorhersage-Überraschungs-Effekt kommt bisher nur aus einer Arbeitsgruppe (Note C).

### 3) KI-Gegenstück im Edge-Finder
Überraschungs-Priorisierer vor dem Erklär-Agenten: Jede Anomalie bekommt einen Überraschungswert = Abstand zwischen Messwert und der zuvor vom System selbst festgeschriebenen Vorhersage, normiert auf deren Unsicherheit, plus einen Wissenslücken-Wert (wie wenige ähnliche Episoden im Archiv liegen). Der Erklär-Agent bearbeitet zuerst die Episoden mit hohem Wert. Benachbarte Episoden im selben Zeitfenster werden mitgespeichert (Analogie zum beiläufigen Lernen, Effekt aber klein).

### 4) A/B-Test auf echten Daten
- Arme: A = Priorisierung nach reinem Anomalie-z-Score; B = Priorisierung nach Überraschung + Wissenslücke. Gleiches Token-Budget je Arm.
- Daten: Pegelonline (Wasserstände), SMARD (Strom), Steam Community Market; Episoden zufällig auf Arme verteilt, nach Quelle geschichtet.
- Primär: Anteil bestätigter vorab festgeschriebener Vorhersagen im Out-of-Sample-Backtest.
- Sekundär: Neuheit der Hypothesen (Embedding-Abstand zum Archiv), Anzahl Hypothesen, Kosten/Token je bestätigter Vorhersage, Einträge in der Irrtumsliste.
- Fallzahl/Dauer: ca. 300 Vorhersagen je Arm (20 % → 30 %), grob 6–8 Wochen je nach Anomalie-Rate.
- Entscheidung: B wird übernommen, wenn die Differenz im primären Maß ≥ 5 Prozentpunkte und das 95-%-KI über 0 liegt bei nicht höheren Kosten je Bestätigung; Abbruch, wenn B nach 50 % der Fallzahl > 5 Punkte schlechter liegt.
- Vorab-Festschreibung: Hypothese, Messgröße, Fallzahl, Analyseplan und Abbruchregel mit Zeitstempel im Repo ablegen, bevor Daten fließen.

### 5) Nicht geprüft
- Volltext Radhakrishna 2026 (Paywall): Gesamt-N, Heterogenität, Publikationsbias.
- n und Effektgrößen von Kang 2009, Stare 2018, Galli 2018, Murphy 2021, Hagtvedt 2019, Brod 2018/2022, De Loof 2018, Gurunandan 2026 (nur Abstract). Zabelina 2016 vom Prüf-Agenten nachgetragen: n = 100, Schlüsse von den Autoren selbst vorläufig genannt.
- Feist 1998: Offenheits-Effektgröße nicht im Abstract.
- Genetik-Literatur (DRD2, COMT) nur angerissen; keine Metaanalyse gefunden.
- Keine gesunden Probanden mit Dopamin-Gabe und Kreativitätsmaß gefunden.

## M8 Aufmerksamkeit offen vs. fokussiert, Meditation – Note B

### 1) Was passiert im Gehirn / in der Psyche
Achtsamkeitsübungen verbessern Kreativitätsleistungen im Mittel moderat ([Hughes et al. 2023](https://doi.org/10.3758/s13423-023-02327-w)). Von den Achtsamkeitsfacetten sagt nur das Beobachten und Wahrnehmen vieler Reize Kreativität konsistent vorher ([Baas et al. 2014](https://doi.org/10.1177/0146167214535813)). Menschen mit hoher realer kreativer Leistung filtern frühe Sinnesreize durchlässiger ([Zabelina et al. 2015](https://doi.org/10.1016/j.neuropsychologia.2015.01.034)) und zeigen geringere latente Inhibition ([Carson et al. 2003](https://doi.org/10.1037/0022-3514.85.3.499)). Gute Divergenz-Denker im Labor haben dagegen selektive, aber flexible Aufmerksamkeit ([Zabelina et al. 2015](https://doi.org/10.3758/s13421-015-0569-4)).

### 2) Beweislage und Gegenbefunde
Der allgemeine Achtsamkeitseffekt ist experimentell belegt (d = 0,42 in Kontrollgruppen-Studien), wird aber stark vom Kontrolltyp getragen: Wartelisten-Kontrolle d = 1,01, aktive Kontrolle d = 0,47; die Metaanalyse war nicht präregistriert (Note B; [Hughes et al. 2023](https://doi.org/10.3758/s13423-023-02327-w)). Die Zahlen der älteren Metaanalyse [Lebuda et al. 2016](https://doi.org/10.1016/j.paid.2015.09.040) konnte ich nicht lesen. Die spezifische These „offene Meditation fördert divergentes Denken“ stammt aus einem Experiment mit 19 erfahrenen Meditierenden ([Colzato et al. 2012](https://doi.org/10.3389/fpsyg.2012.00116)). Ein RCT mit zweiwöchigem OM-Training fand keinen Effekt ([Bashmakova et al. 2021](https://doi.org/10.3389/fpsyg.2021.663881)), und die Metaanalyse zeigt eher größere Effekte für konvergentes Denken. Eine verwandte Meditation-Kreativitäts-Arbeit desselben Labors ist zurückgezogen ([Colzato et al. 2014](https://doi.org/10.1007/s12671-014-0352-9)); Note D. Durchlässige Aufmerksamkeit ist nur korrelativ belegt (Note C), und die Richtung kehrt sich je nach Kreativitätsmaß um. Die neue LI-Studie nennt als Alternativerklärung schnelles Umorientieren statt Filterschwäche ([Badiola-Lekue et al. 2025](https://doi.org/10.1371/journal.pone.0315158)).

### 3) KI-Gegenstück im Edge-Finder
Zwei Aufmerksamkeitsmodi des Erklär-Agenten: fokussiert = Kontext nur aus der betroffenen Zeitreihe und ihrem Fenster; offen = zusätzlich zeitgleiche Signale aus anderen Quellen (z. B. SMARD-Last bei Pegel-Anomalie) und zufällig gezogene, scheinbar irrelevante Episoden aus dem Archiv. Da der Labor-Befund eher für „flexibel“ als für „durchlässig“ spricht, ist der Modus je Episode wählbar, nicht dauerhaft offen.

### 4) A/B-Test auf echten Daten
- Arme: A = fokussierter Kontext; B = offener Kontext (gleiche Token-Obergrenze, gleiches Modell, gleiche Temperatur).
- Daten: Pegelonline, SMARD, Steam; Episoden geschichtet nach Quelle zufällig zugeteilt.
- Primär: Anteil bestätigter vorab festgeschriebener Vorhersagen im Out-of-Sample-Backtest.
- Sekundär: Neuheit (Anteil Hypothesen mit quellenübergreifendem Mechanismus), Anzahl Hypothesen, Token/Kosten, Anteil Scheinzusammenhänge in der Irrtumsliste.
- Fallzahl/Dauer: ca. 300 Vorhersagen je Arm, 6–8 Wochen.
- Entscheidung: B nur übernehmen, wenn primär ≥ 5 Punkte besser und Irrtumsrate nicht höher; Abbruch bei > 5 Punkten Nachteil nach Halbzeit. Erwartung wegen schwacher Evidenz: eher Nullbefund.
- Vorab-Festschreibung: Analyseplan mit Zeitstempel im Repo vor Start.

### 5) Nicht geprüft
- Lebuda 2016: Abstract und Volltext nicht zugänglich, Effektgröße fehlt.
- Colzato 2012 vom Prüf-Agenten nachgetragen (Volltext): n = 19; OM-Vorteil Flexibilität ηp² = 0,365, Flüssigkeit 0,330, Originalität 0,320.
- Colzato 2014: Rücknahme 2025 (Retraction Note 10.1007/s12671-025-02542-7: 12 Versuchspersonen undeklariert ausgelassen); vom Prüf-Agenten nachgelesen. Die Studie ist in Hughes 2023 enthalten (d = 0,04).
- Henriksen 2020 (thematisches Review) und Lippelt 2014 (Review) nur gesichtet, nicht ausgewertet.
- Keine präregistrierte direkte Replikation von Colzato 2012 gefunden.

## M9 Bewegung – Note B

### 1) Was passiert im Gehirn / in der Psyche
Gehen steigert die Ideenproduktion (divergentes Denken) während des Gehens und kurz danach, nicht aber das Finden der einen richtigen Lösung ([Oppezzo & Schwartz 2014](https://doi.org/10.1037/a0036577); [Thabane et al. 2026](https://doi.org/10.1371/journal.pone.0347878)). Wichtiger als das Gehen selbst scheint die Freiheit der Bewegung: Freies Gehen wirkt, vorgegebene Bahnen nicht, und uneingeschränktes Sitzen hilft ähnlich ([Kuo & Yeh 2016](https://doi.org/10.3389/fpsyg.2016.01580); [Murali & Händel 2022](https://doi.org/10.1007/s00426-021-01636-w)). Erklärt wird das mit Erschöpfung der Top-down-Kontrolle ([Zhou et al. 2017](https://doi.org/10.3389/fpsyg.2017.01546)) bzw. einem breiteren Aufmerksamkeitsfokus (Murali & Händel 2022). Der Effekt ist nicht über Stimmung vermittelt ([Steinberg et al. 1997](https://doi.org/10.1136/bjsm.31.3.240); [Rominger et al. 2020](https://doi.org/10.1038/s41598-020-68632-9)).

### 2) Beweislage und Gegenbefunde
Zwei Metaanalysen finden kausale Effekte: Gehen d = 0,93 (nur RCTs d = 0,82; PROSPERO-registriert; GRADE „moderat“; [Thabane et al. 2026](https://doi.org/10.1371/journal.pone.0347878)), körperliche Aktivität allgemein g = 0,47, chronisch stärker als akut ([Rominger et al. 2022](https://doi.org/10.1186/s40798-022-00444-9)). Gründe gegen Note A: hohe Heterogenität (I² = 82,7 % in der RCT-Analyse), signifikanter Egger-Test bei Rominger 2022 (nach Ausreißer-Trimmung g = 0,39), überwiegend Studierende, kleine Stichproben. Einzelne akute Einheiten wirken uneinheitlich (Note D): 15 Minuten Laufband ohne Effekt ([Frith & Loprinzi 2018](https://doi.org/10.1016/j.physbeh.2018.03.034)), intensive Belastung verschlechterte divergentes Denken ([Colzato et al. 2013](https://doi.org/10.3389/fnhum.2013.00824)), und der Treppen-Effekt auf Originalität ([Matsumoto et al. 2022](https://doi.org/10.3389/fnbeh.2021.834097)) zeigte sich in der Folgestudie nicht ([Kawashima et al. 2024](https://doi.org/10.1038/s41598-023-50282-2)). Alltagsbewegung korreliert mit Kreativität (r = 0,22 metaanalytisch, [Rominger et al. 2022](https://doi.org/10.1186/s40798-022-00444-9); Einzelstudie n = 156: [Rominger et al. 2024](https://doi.org/10.1038/s41598-024-80714-6)), das ist aber nur korrelativ (Note C).

### 3) KI-Gegenstück im Edge-Finder
Ehrlich: Bewegung hat kein direktes KI-Gegenstück; übertragbar ist nur die Hypothese „freie, ungelenkte Bewegung lockert die Top-down-Kontrolle“. Baustein „freier Rundgang“: Vor der Hypothesenbildung navigiert der Erklär-Agent selbstgesteuert durch das Anomalie-Archiv (wählt selbst die nächste Episode), statt eine fest sortierte Liste abzuarbeiten. Für den Entwickler gilt der Befund direkt: Ideensitzungen im Gehen sind eine billige, gut belegte Intervention.

### 4) A/B-Test auf echten Daten
- Arme: A = feste Abfolge (Episoden nach Datum); B = freier Rundgang (Agent wählt 10 Episoden selbst), gleiche Token-Obergrenze.
- Daten: Pegelonline, SMARD, Steam.
- Primär: Anteil bestätigter vorab festgeschriebener Vorhersagen im Out-of-Sample-Backtest.
- Sekundär: Neuheit, Anzahl Hypothesen, Kosten/Token, Breite der genutzten Quellen.
- Fallzahl/Dauer: ca. 300 Vorhersagen je Arm, 6–8 Wochen.
- Entscheidung: B übernehmen bei ≥ 5 Punkten Vorteil (95-%-KI > 0) und Kosten ≤ A; Abbruch bei > 5 Punkten Nachteil zur Halbzeit.
- Vorab-Festschreibung: Analyseplan mit Zeitstempel im Repo vor Start.

### 5) Nicht geprüft
- Oppezzo & Schwartz 2014: Volltext Paywall, n und Effektgrößen fehlen.
- n und Effektgrößen von Murali 2022, Zhou 2017, Kuo 2016, Matsumoto 2022, Rominger 2020/2024 (nur Abstract).
- Welche Einzelstudien in Thabane 2026 eingehen (Überlappung mit Oppezzo nicht geprüft).
- Keine präregistrierte Großreplikation des Geh-Effekts gefunden.

## M10 Expertise und Einstellung-Effekt – Note B

### 1) Was passiert im Gehirn / in der Psyche
Eine vertraute Lösung, die zuerst einfällt, verhindert das Finden einer besseren; das gilt für Laien und Experten ([Luchins 1942](https://doi.org/10.1037/h0093502); [Bilalić et al. 2008](https://doi.org/10.1016/j.cogpsych.2007.02.001)). Der Mechanismus ist Aufmerksamkeitslenkung: Schachexperten sagen, sie suchten weiter, ihr Blick bleibt aber auf Feldern der ersten Lösung ([Bilalić et al. 2008](https://doi.org/10.1016/j.cognition.2008.05.005)). Eine unabhängige Eye-Tracking-Replikation zeigt dasselbe; nur Experten, die den besseren Zug finden, lösen den Blick allmählich ([Sheridan & Reingold 2013](https://doi.org/10.1371/journal.pone.0075796)). Domänenwissen kann in kreativen Aufgaben als mentales Set wirken; dann hilft ein großes Arbeitsgedächtnis nicht mehr ([Ricks et al. 2007](https://doi.org/10.3758/bf03193615)). Funktionale Fixierung entsteht erst mit Wissen über Funktionen: 5-Jährige zeigen sie nicht, 6- bis 7-Jährige schon ([German & Defeyter 2000](https://doi.org/10.3758/bf03213010)).

### 2) Beweislage und Gegenbefunde
Kausal belegt ist der Effekt durch Experimente mit Manipulation der vertrauten Lösung (Schach, Anagramme, Wasserkrüge); Eine Eye-Tracking-Replikation stimmt nur in der Lösungszeit überein (15,3 vs. 13,4 s, t(59) = 3,25), nicht in der Genauigkeit (51,7 % vs. 53,8 %, n. s.) ([Ellis & Reingold 2014](https://doi.org/10.3389/fpsyg.2014.00679)). Es fehlen eine Metaanalyse zum Einstellung-Effekt und Läsionsdaten, daher B statt A. Der Effekt ist formatabhängig: mit echten Krügen statt Papier sinkt das Beharren deutlich ([Vallée-Tourangeau et al. 2011](https://doi.org/10.1080/17470218.2011.605151)). Er ist überwindbar: Training mit der Generic-Parts-Technik steigerte gelöste Aufgaben um 67 % ([McCaffrey 2012](https://doi.org/10.1177/0956797611429580)); Novizen und Experten erkennen eigene Fixierung ([Camarda et al. 2024](https://doi.org/10.1080/10400419.2024.2424620)). Gegenbefunde zur Tension-View: Je höher die Schachexpertise, desto schwächer der Effekt ([Bilalić et al. 2008](https://doi.org/10.1016/j.cogpsych.2007.02.001)); Designer lösen mehr visuelle Einsichtsaufgaben ([Ormerod & Gross 2023](https://doi.org/10.1080/13546783.2023.2177730)); Improvisationsmusiker haben höhere Originalität ([Kleinmintz et al. 2014](https://doi.org/10.1371/journal.pone.0101568)). Diese Expertise-Vergleiche sind quasi-experimentell bzw. korrelativ (keine Zufallszuteilung von Expertise), daher C. Auf Feldebene steigen Spezialisierung und Alter bei erster Erfindung, was Wissen als Voraussetzung zeigt (Foundation-View; korrelativ) ([Jones 2009](https://doi.org/10.1111/j.1467-937x.2008.00531.x)). Fazit: Expertise schadet nicht pauschal; die vertraute erste Lösung schadet, und hohe Expertise mildert das.

### 3) KI-Gegenstück im Edge-Finder
Baustein „Zweite-Lösung-Zwang“ im Erklär-Agenten: Nach der ersten Hypothese wird diese maskiert (aus dem Kontext entfernt, ähnliche Hypothesen per Embedding-Distanz gesperrt), und der Agent muss eine strukturell andere Erklärung erzeugen. Ergänzend ein „Generic-Parts“-Prompt, der die Anomalie in neutrale Bestandteile zerlegt (Zeitreihe, Ort, Zeitpunkt, Korrelate), bevor Erklärungen erlaubt sind.

### 4) A/B-Test auf echten Daten
- Arme: A = Standard-Erklär-Agent (bis zu k Hypothesen frei); B = gleicher Agent mit Maskierung der ersten Hypothese + Generic-Parts-Zerlegung; gleiche Token-Obergrenze.
- Daten: Anomalien aus Pegelonline und SMARD (gleicher Pool, Zufallszuteilung je Anomalie).
- Primäre Messgröße: Anteil bestätigter, vorab festgeschriebener Vorhersagen im Out-of-Sample-Backtest (Prüfer getrennt, blind für Arm).
- Sekundär: Neuheit (Embedding-Distanz zur Irrtumsliste und zu früheren Hypothesen), Anzahl verschiedener Hypothesenklassen, Kosten/Token je bestätigter Vorhersage, Anteil Fälle, in denen die zweite Hypothese die erste schlägt.
- Fallzahl/Dauer: grob ≈ 446 Anomalien je Arm (Basisquote ~20 %, erwartete Differenz 8 Prozentpunkte, α = 0,05, Power 0,8, zweiseitig), ca. 6–8 Wochen.
- Entscheidung: B übernehmen, wenn die primäre Quote nicht schlechter ist (Nicht-Unterlegenheitsgrenze −3 Pp) und Neuheit signifikant höher; Abbruch, wenn Kosten je bestätigter Vorhersage > 1,5-fach.
- Vorab festschreiben: Hypothese, Messgrößen, Fallzahl, Analyse und Grenzen vor dem Start versioniert ablegen.

### 5) Nicht geprüft
- Luchins 1942: kein Abstract/Volltext; n und Effekt nicht geprüft.
- Wiley 1998 (10.3758/bf03211392): vom Prüf-Agenten über PubMed-Abstract (PMID 9701964) geprüft (3 Experimente, adaptierter RAT), n nicht im Abstract. Ricks 2007 hat Wiley als Koautorin und ist keine unabhängige Bestätigung.
- Sio et al. 2015 Metaanalyse (10.1016/j.destud.2015.04.004): kein Abstract/Volltext; gepoolte Effektgröße nicht geprüft.
- Simonton 2000 (10-Jahres-Regel, 10.1006/drev.1999.0504): kein Abstract gelesen.
- Frensch & Sternberg 1989: nur Titel (DOI 10.4324/9781315807768-12 gehört zur Neuauflage 2014), nicht in CSV.
- Ericsson et al. 1993 (10.1037/0033-295x.100.3.363) und Macnamara et al. 2014 (10.1177/0956797614535810): betreffen Leistung, kein Kreativitätsmaß; ausgeschlossen.
- Effektgrößen (d/r) für Bilalić 2008a/b, Ricks 2007, German & Defeyter 2000, Ellis & Reingold 2014: nur Abstract bzw. im Volltext nicht gefunden.

## M11 Frische Augen, Außenseiter – Note B

### 1) Was passiert im Gehirn / in der Psyche
Außenseiter bringen andere Perspektiven und Heuristiken mit; in offenen Wettbewerben stieg die Gewinnwahrscheinlichkeit mit der Distanz zwischen eigenem Fach und Problemfeld ([Jeppesen & Lakhani 2010](https://doi.org/10.1287/orsc.1090.0491)). Der Vorteil hängt vom Suchprozess ab: Ferne profitieren bei fokussierter, aufwendiger Suche, Nahe bei breiter Rekombination ([Acar & van den Ende 2016](https://doi.org/10.1177/0956797616634665)). Im Experiment lieferten Löser aus analogen Märkten deutlich neuartigere, aber weniger sofort brauchbare Lösungen ([Franke et al. 2014](https://doi.org/10.1287/mnsc.2013.1805)). Wirkungsstarke Wissenschaft kombiniert meist konventionelle Basis mit wenigen atypischen Kombinationen ([Uzzi et al. 2013](https://doi.org/10.1126/science.1240474)).

### 2) Beweislage und Gegenbefunde
Die Kernaussage (M11.1) stützt sich auf mehrere unabhängige Felddaten und ein Feldexperiment; die Felddaten sind korrelativ (Selbstselektion der Löser), nur Franke et al. ist kausal. Das gleiche Muster „neuer, aber weniger machbar“ zeigen Nutzer- vs. Profi-Ideen ([Poetz & Schreier 2012](https://doi.org/10.1111/j.1540-5885.2011.00893.x)). Das Atypizitäts-Maß von Uzzi ist umstritten: Es überlappt mit Interdisziplinarität ([Fontana et al. 2020](https://doi.org/10.1016/j.respol.2020.104063)); ferne Interdisziplinarität (Disparität) hängt negativ mit Zitationen zusammen, insgesamt umgekehrtes U ([Yegros-Yegros et al. 2015](https://doi.org/10.1371/journal.pone.0135095)). Dagegen sind fern kombinierende neue Arbeiten langfristig häufiger unter den Top-1 %, aber riskanter (n = 661.643 Artikel; [Wang, Veugelers & Stephan 2017](https://doi.org/10.1016/j.respol.2017.06.006)). M11.2 ist damit widersprüchlich (Note D, vom Prüf-Agenten von C abgestuft). Kausal belegt ist ein Bewertungsbias: Bei randomisierter Zuteilung von 2.130 Gutachter-Antrag-Paaren erhielten hoch neuartige Anträge schlechtere Noten ([Boudreau et al. 2016](https://doi.org/10.1287/mnsc.2015.2285)); Organisationen fördern eher mittlere Neuheit (korrelativ) ([Criscuolo et al. 2017](https://doi.org/10.5465/amj.2014.0861)). Gegenbefund zum Feldwechsel: Je weiter Forschende von ihrer bisherigen Arbeit wegwechseln, desto seltener entstehen Hits (−56 % in der höchsten Pivot-Klasse, korrelativ) ([Hill et al. 2025](https://doi.org/10.1038/s41586-025-09048-1)). Team-Diversität hängt metaanalytisch nur minimal mit Leistung zusammen (|r| < 0,1; Registered Report), etwas stärker bei kreativen Aufgaben ([Wallrich et al. 2024](https://doi.org/10.1007/s10869-024-09977-0)); bei kulturell diversen Teams hilft nur Tiefen-Diversität ([Wang et al. 2019](https://doi.org/10.1002/job.2362); Erratum 10.1002/job.2422, Inhalt nicht geprüft). M11.5 ist rein korrelativ (Note B, vom Prüf-Agenten von A abgestuft).

### 3) KI-Gegenstück im Edge-Finder
Baustein „Außenseiter-Insel“: Eine Erklär-Insel bekommt bewusst fachfremden Kontext (z. B. Erklärungsmuster aus Strommarkt für Pegel-Anomalien oder Steam-Preisdynamik für SMARD), eine zweite bleibt domänennah. Der Prüfer bewertet blind; zusätzlich wird geprüft, ob ein LLM-Bewerter Neuheit bestraft (Gegenstück zu Boudreau 2016).

### 4) A/B-Test auf echten Daten
- Arme: A = domänennahe Insel (nur Domänenkontext); B = Außenseiter-Insel (Kontext aus fernem Datensatz, gleiches Modell, gleiche Token).
- Daten: Pegelonline, SMARD, Steam Community Market; jede Anomalie geht an beide Inseln (gepaartes Design).
- Primär: Anteil bestätigter vorab festgeschriebener Vorhersagen im Out-of-Sample-Backtest.
- Sekundär: Neuheit (Distanz zu bisherigen Hypothesen), Machbarkeit (Anteil prüfbarer Vorhersagen), Varianz der Trefferquote (Erwartung: B höhere Varianz), Kosten/Token; Bewerter-Bias: Korrelation zwischen Neuheit und Bewerter-Score bei blinder vs. offener Bewertung.
- Fallzahl/Dauer: gepaart (McNemar), grob 250–450 Anomalien je nach Anteil diskordanter Paare; Fallzahl nach Pilot (50 Anomalien) festschreiben, ca. 6 Wochen.
- Entscheidung: B als feste Insel, wenn Trefferquote nicht unterlegen (−3 Pp) und Anteil bestätigter neuer Hypothesen höher; sonst nur als Ideenquelle mit separatem Filter.
- Vorab festschreiben: Kontextzuordnung, Neuheitsmaß und Grenzen vor Start.

### 5) Nicht geprüft
- Wang, Veugelers & Stephan 2017 (10.1016/j.respol.2017.06.006) vom Prüf-Agenten nachgelesen (n = 661.643 Artikel): Fern kombinierende neue Arbeiten sind langfristig häufiger Top-1 %, aber riskanter. Das ist ein Gegenbefund zu M11.2, das deshalb auf D abgestuft wurde.
- Stahl et al. 2010 (10.1057/jibs.2009.85): kein Abstract; nicht in CSV.
- Koeffizienten/Effektgrößen für Jeppesen & Lakhani 2010, Franke et al. 2014, Boudreau et al. 2016, Wang et al. 2019: nur Abstract.
- Boudreau & Lakhani Crowdsourcing-Feldexperimente (Boudreau, Lacetera & Lakhani 2011) nicht ausgewertet.

## M12 Fünf Denkstil-Profile – Note D

Profile sind Denkstil-Profile auf Basis von Studien, keine Diagnosen über Personen. Studien mit Diagnose und Studien zu Zügen ohne Diagnose sind getrennt. Alle Befunde sind korrelativ (Gruppenvergleiche oder Korrelationen); kausal ist keiner.

### Note je Profil
| Profil | Kreativität | Gründung/Unternehmenserfolg |
|---|---|---|
| T1 neurotypisch | Referenzgruppe, keine eigene Note | Referenzgruppe, keine eigene Note |
| T2 Asperger (Diagnose) | D | keine Studie gefunden (D) |
| T3 mildes Asperger (Züge ohne Diagnose) | D | keine begutachtete Studie gefunden (D) |
| T4 ADHS kombiniert | D (Diagnose; nur Girard-Joyal 2021, ADHS-C n = 19, trennt Subtypen); C (ADHS-Züge ohne Diagnose, nicht nach Subtyp getrennt) | B (Hyperaktivität/Impulsivität und Diagnose ↔ Gründungsabsicht/-handeln) |
| T5 ADS (vorwiegend unaufmerksam) | C (eine Studie, n = 21) | B für die Symptomdimension Unaufmerksamkeit; ADS-Diagnose nicht getrennt untersucht |

### 1) Was passiert im Gehirn / in der Psyche
Autismus (Diagnose) geht metaanalytisch mit weniger Flüssigkeit und Flexibilität, aber hoher Originalität und Detail einher ([Pennisi et al. 2020](https://doi.org/10.1007/s10339-020-00992-6)). Die größte vorregistrierte Studie (N = 352) fand keinen Unterschied im divergenten Denken; mehr kreative Alltagsleistungen bei Autisten verschwanden nach Kontrolle von ADHS ([Taylor et al. 2025](https://doi.org/10.1037/abn0000910)). Bei autistischen Zügen ohne Diagnose fanden sich weniger, aber ungewöhnlichere Ideen ([Best et al. 2015](https://doi.org/10.1007/s10803-015-2518-2)), was zwei kleinere Folgestudien nicht bestätigten (ASD-Gesamtwert r ≈ 0; Stolte n = 215 für AUT/RAT, Zabelina 2014 n = 100) ([Stolte et al. 2022](https://doi.org/10.3389/fpsyt.2022.909202)). ADHS-Züge ohne Diagnose korrelieren mit divergentem Denken (r = 0,17–0,22; n = 215), mit Plateau im klinischen Bereich ([Stolte et al. 2022](https://doi.org/10.3389/fpsyt.2022.909202)); ein Mechanismuskandidat ist breitere semantische Aktivierung ([White & Shah 2016](https://doi.org/10.1080/10400419.2016.1195655)). Bei Gründern hängen Hyperaktivität/Impulsivität positiv mit Gründungsverhalten zusammen, Unaufmerksamkeit negativ mit Erfolg nach der Gründung ([Tran et al. 2025](https://doi.org/10.1177/10422587251392498)).

### 2) Beweislage und Gegenbefunde
- Asperger (Diagnose), D: Craig & Baron-Cohen fanden weniger, realitätsgebundene Ideen bei Kindern ([Craig & Baron-Cohen 1999](https://doi.org/10.1023/a:1022163403479)); Kasirer et al. fanden mehr kreative Metaphern ([Kasirer et al. 2020](https://doi.org/10.3389/fpsyg.2020.559238)); Taylor et al. 2025 fanden keinen Unterschied. Widersprüchlich.
- Mildes Asperger (Züge), D: Best 2015 ist nicht repliziert; Stolte 2022 und Zabelina 2014 finden keinen Zusammenhang des Gesamtwerts ([Zabelina et al. 2014](https://doi.org/10.3389/fpsyg.2014.01029)); Takeuchi (n = 895) findet Kreativität positiv mit Systemisieren und Empathie, nicht mit der autismustypischen Diskrepanz ([Takeuchi et al. 2014](https://doi.org/10.3389/fpsyg.2014.00921)). Die Einstufung „B–“ in docs/08 ist damit zu hoch.
- ADHS-Züge, C: Das systematische Review (31 Studien) sieht den Vorteil vor allem subklinisch ([Hoogman et al. 2020](https://doi.org/10.1016/j.neubiorev.2020.09.029)); die einzige Metaanalyse findet über ADHS, Angst und Depression keinen Gesamteffekt (r = −0,06, KI [−0,15; 0,02], hohe Heterogenität) ([Paek et al. 2016](https://doi.org/10.1177/0016986216630600)). Nur Korrelation.
- ADHS kombiniert (Diagnose), D: Kleine Gruppenvergleiche finden Vorteile (ADHS-C n = 19: originellere Zeichnungen) ([Girard-Joyal & Gauthier 2021](https://doi.org/10.1177/10870547211060547)); Originalität nur unter Wettbewerb ([Boot et al. 2017](https://doi.org/10.1177/1087054717727352)); das Review sieht bei Diagnose keinen Vorteil. Widersprüchlich.
- ADS (ADHS-I), C: Nur eine Studie trennt ADHS-I (n = 21): kein Vorteil gegenüber Kontrollen. ADS ist mit Diagnose praktisch nicht getrennt untersucht. Auf Zugebene korreliert Unaufmerksamkeit bei Stolte 2022 (n = 215, explorativ) mit dem AUT zu r = 0,16–0,22, Hyperaktivität/Impulsivität nur zu 0,09–0,17. Unaufmerksamkeits-Züge sind also nicht kreativitätsneutral.
- Gründung ADHS, B: Diagnose ↔ Absicht und Handeln (N = 9.869) ([Lerner et al. 2018](https://doi.org/10.1007/s11187-018-0061-1)); Züge ↔ Absicht (n = 10.104) ([Verheul et al. 2015](https://doi.org/10.1007/s11187-015-9642-4)); H/I → Leistung über unternehmerische Orientierung, Unaufmerksamkeit nicht ([Yu et al. 2019](https://doi.org/10.1177/1042258719892987)); Replikation nur für Hyperaktivität ([Wismans et al. 2020](https://doi.org/10.1111/apps.12247)). Gegenbefund: Im 28-Jahres-Längsschnitt (n = 4.128) kein direkter Effekt, sondern gegensätzliche Effekte nach Geschlecht und Intelligenz ([Tran et al. 2026](https://doi.org/10.1111/apps.70113)). Nicht A, weil Effektgrößen/Heterogenität der Metaanalyse nicht geprüft und der Längsschnitt widerspricht.
- Asperger/mildes Asperger und Gründung, D: keine begutachtete quantitative Studie gefunden. Thiels These (Zero to One 2014; Cowen-Interview 2015) ist eine Anekdote, keine Studie.
- Zitierkorrekturen für docs/08: „Hoogman et al. 2022“ (10.3389/fpsyt.2022.909202) hat Erstautorin Stolte; „Wiklund et al. 2025“ (10.1177/10422587251392498) hat Erstautor Tran; Yu et al. ist bei CrossRef 2019 (Online-Erscheinen) datiert.

### 3) KI-Gegenstück im Edge-Finder
Jedes Profil wird eine Insel (gleiches Modell, verschiedene Parameter), abgeleitet nur aus belegten Merkmalen:
- T1 neurotypisch: Standardparameter (Temperatur 0,7, k = 5 Hypothesen, normales Konsens-Gewicht).
- T2 Asperger-Profil: wenige, detailreiche Hypothesen (k = 2), hohe Prüfstrenge, niedriges Gewicht auf populäre Erklärungen. Belegbasis schwach (D) – Profil ist ein Testarm, kein Vorbild.
- T3 mildes Asperger: Strafterm für häufige Ideen (Seltenheits-Bonus), k = 3. Belegbasis D.
- T4 ADHS-C: hohes Erkundungsbudget, Temperatur 1,0, k = 10, breitere semantische Suche (Abruf ferner Embeddings), lockerer Vorfilter.
- T5 ADS: breite Aufnahme von Nebensignalen (mehr Kontext-Kanäle), langsamer Themenwechsel, k = 5, keine Impulsivitäts-Parameter.

### 4) A/B/n-Test auf echten Daten
- Arme: T1–T5 als fünf Inseln; jede Anomalie geht an alle fünf (Within-Design, docs/08 Testplan).
- Daten: Pegelonline, SMARD, Steam Community Market.
- Primär: Anteil bestätigter vorab festgeschriebener Vorhersagen im Out-of-Sample-Backtest, je Insel.
- Sekundär: Anzahl Hypothesen, Neuheit (Distanz zu Archiv), Varianz der Trefferquote, Kosten/Token je bestätigter Vorhersage, Anteil einzigartiger bestätigter Edges (nur eine Insel fand sie).
- Fallzahl/Dauer: ≥ 400 Anomalien (Cochran-Q, danach paarweise McNemar mit Holm-Korrektur gegen T1), ca. 8–10 Wochen.
- Entscheidung: Eine Insel bleibt, wenn sie gegenüber T1 nicht unterlegen ist (−3 Pp) UND ≥ 10 % einzigartige bestätigte Edges liefert; Abbruch einer Insel bei Kosten > 2× T1 ohne einzigartige Treffer.
- Vorab festschreiben: Parametersätze, Messgrößen, Fallzahl, Korrekturverfahren vor Start. Ergebnisse sagen nichts über Menschen aus.

### 5) Nicht geprüft
- White & Shah 2006 (10.1016/j.paid.2005.11.007) und 2011 (10.1016/j.paid.2010.12.015): kein Abstract gelesen; 2011 nicht in CSV.
- Liu et al. 2011 (Asperger-Kinder, 10.1016/j.rasd.2010.04.011): kein Abstract; nicht in CSV.
- Shirokova et al. 2022 (Quasi-Replikation Yu, 10.1016/j.jbvi.2022.e00312), Wiklund et al. 2016 (10.1016/j.jbvi.2016.07.001): kein Abstract; nicht in CSV.
- Tran et al. 2025 Metaanalyse: Effektgrößen, Heterogenität, Publikationsbias nicht geprüft (Volltext gesperrt).
- Pennisi et al. 2020: gepoolte Effektgrößen nicht geprüft (nur Abstract).
- Zabelina et al. 2014 vom Prüf-Agenten nachgetragen: n = 100; AQ β = 0,06–0,14, alle n. s.
- Konferenz-Abstract Frontiers of Entrepreneurship Research 2020 (autistische Züge, mTurk n = 288): Autoren/DOI nicht ermittelt.
- Thiel: Primärquelle (Buch/Interview) nicht eingesehen.

## Teil B: KI-Umsetzungen – Was davon übernehmbar ist

Daten: `research/ki-umsetzungen.csv`. Ausgeschlossen sind Arbeiten aus docs/07 (CLARION, Kajić, DABUS, Hassabis 2017, Tadros 2022, GS-3, Artificial Brain, arXiv 2604.03480). Noten für KI-Belege: A = mehrere unabhängige Arbeiten oder Benchmarks konsistent · B = mehrere unabhängige, teils repliziert · C = Einzelarbeit oder ein Benchmark · D = widersprüchlich. Keine Zeile erreicht A. M9 (Bewegung) hat kein sinnvolles KI-Gegenstück und wurde nicht gesucht.

### Gedächtnis und Bewertung

#### M1 Episodisches Gedächtnis (C)
Episodische Puffer beschleunigen Lernen ([Pritzel 2017](https://doi.org/10.48550/arXiv.1703.01988)), aber LLM-Agenten kopieren ähnliche Episoden fast wörtlich und pflanzen alte Fehler fort ([Xiong 2026, ACL](https://doi.org/10.18653/v1/2026.acl-long.27)). Für Edge-Finder direkt übernehmbar: Episoden im Anomalie-Archiv nur mit Prüfer-Label (Treffer/Irrtum) abrufbar machen. A/B-Test: Erklär-Agent mit Abruf aller Episoden vs. nur geprüfter Episoden; Messgröße = Trefferquote der vorab festgeschriebenen Vorhersagen im Out-of-Sample.

#### M2 Erzeugen vs. Bewerten (B)
Konsistent über mehrere Gruppen: Selbstkritik desselben Modells hilft bei Reasoning kaum ([Huang 2024](https://doi.org/10.48550/arXiv.2310.01798); [Stechly 2023](https://doi.org/10.48550/arXiv.2310.12397)); der Gewinn entsteht durch viele Kandidaten plus externen Prüfer ([Cobbe 2021](https://doi.org/10.48550/arXiv.2110.14168)). Self-Refine ([Madaan 2023](https://doi.org/10.48550/arXiv.2303.17651)) ist dazu widersprüchlich. Bestätigt die bestehende Trennung Erklär-Agent/Prüfer. A/B-Test: k=1 vs. k=10 Hypothesen je Anomalie, Auswahl nur durch Backtest; Messgröße = Out-of-Sample-Treffer je API-Dollar.

#### M3 Semantischer Abruf (D)
Foraging-Modelle passen zu menschlicher Gedächtnissuche ([Hills 2012](https://doi.org/10.1037/a0027373)), aber ein ungerichteter Random Walk erklärt dieselben Daten ([Abbott 2015](https://doi.org/10.1037/a0038693)). Übernehmbar nur als Abrufregel: Embedding-Nachbarschaft verlassen, wenn ein Cluster erschöpft ist. A/B-Test: Abruf top-k-ähnlich vs. „Patch-Wechsel“ nach n Treffern im selben Cluster; Messgröße = Anteil Hypothesen mit neuer Datenquelle, die den Backtest bestehen.

#### M4 Inkubation (C)
Direkte KI-Nachbauten sind selten und klein ([Cheng 2013](https://doi.org/10.2316/p.2013.807-025), Neun-Punkte-Problem, ohne Zahl). Nächster technischer Verwandter ist Offline-Vorrechnen ([Lin 2025](https://doi.org/10.48550/arXiv.2504.13171), Preprint: ~5x weniger Testzeit-Rechnung), dessen Wirksamkeit mit der Vorhersagbarkeit späterer Fragen korreliert (Korrelation). A/B-Test: ungeklärte Anomalie sofort erneut erklären vs. nach 24 h mit neuen Daten; Messgröße = Trefferquote.

#### M5 Replay (B)
Priorisiertes Replay schlägt uniformes Replay in 41/49 Atari-Spielen ([Schaul 2016](https://doi.org/10.48550/arXiv.1511.05952)); Replay-Effekte hängen aber stark von Puffergröße und Algorithmus ab ([Fedus 2020](https://doi.org/10.48550/arXiv.2007.06700); großer Puffer kann schaden: [Zhang & Sutton 2017](https://doi.org/10.48550/arXiv.1712.01275)). [Mattar & Daw 2018](https://doi.org/10.1038/s41593-018-0232-z) liefert die Priorisierungsregel (Nutzen = Gain × Need). Für Edge-Finder: nächtlicher Replay priorisiert nach Größe des Vorhersagefehlers, nicht zufällig. A/B-Test: Replay uniform vs. nach Vorhersagefehler priorisiert, gleiches Token-Budget; Messgröße = neue bestandene Hypothesen pro Nacht. Für LLM-Agenten fehlt ein direkter Replay-Beleg [nicht geprüft].

### Antrieb und Aufmerksamkeit

#### M6 Aktivierung (B, Nulleffekt)
Temperatur ist laut einer Arbeit kein starker Kreativitätsregler ([Peeperkorn 2024](https://doi.org/10.48550/arXiv.2405.00492)); [Renze 2024](https://doi.org/10.18653/v1/2024.findings-emnlp.432) misst nur Problemlöse-Genauigkeit (kein Kreativitätsmaß) und stützt das nur indirekt (Note C). EmotionPrompt ([Li 2023](https://doi.org/10.48550/arXiv.2307.11760)) ist ein unreplizierter Preprint. Nicht priorisieren; höchstens Temperatur als billiger Kontrollarm. A/B-Test: T=0,7 vs. T=1,2 bei sonst gleichem Generator; Messgröße = Backtest-Trefferquote und Anteil inkohärenter Hypothesen.

#### M7 Neugier (B)
Vorhersagefehler als Bonus wirkt in spärlich belohnten Umgebungen ([Pathak 2017](https://doi.org/10.48550/arXiv.1705.05363); [Burda RND 2019](https://doi.org/10.48550/arXiv.1810.12894)), scheitert aber an Rauschen ('noisy TV', Volltext von [Burda 2019](https://doi.org/10.48550/arXiv.1808.04355)) und bringt im einheitlichen Vergleich kaum mehr als ε-greedy ([Taïga 2020](https://doi.org/10.48550/arXiv.2109.11052)). Go-Explore ([Ecoffet 2021](https://doi.org/10.1038/s41586-020-03157-9)) zeigt: Archiv + Rückkehr schlägt reinen Bonus. Für Edge-Finder: Überraschung nur gegen ein Modell messen, das stochastisches Rauschen der Quelle kennt (z. B. Residuen nach Saison-/Wettermodell bei Pegel- und Stromdaten). A/B-Test: Anomalie-Auswahl nach Roh-Überraschung vs. nach lernbarer Überraschung (RND-artig, Rauschen herausgerechnet); Messgröße = Anteil Anomalien, deren Hypothese den Backtest besteht.

#### M8 Explore/Exploit-Regler (C)
Agent57 ([Badia 2020](https://doi.org/10.48550/arXiv.2003.13350)) regelt Erkunden/Ausnutzen adaptiv per Bandit und schlägt den Menschen in allen 57 Atari-Spielen; Einzelbeleg. Direkt übernehmbar als Regler für das Erkundungsbudget: Bandit wählt je Nacht den Anteil explorativer Hypothesen nach bisheriger Trefferquote. A/B-Test: fester Erkundungsanteil 20 % vs. Bandit-Regler; Messgröße = kumulierte bestandene Hypothesen über 8 Wochen.

#### M9 Bewegung
Keine sinnvolle KI-Entsprechung gesucht; ausgelassen.

### Vielfalt

#### M10 Einstellung und Homogenisierung (B)
Mehrere unabhängige Gruppen zeigen: Alignment senkt Ausgabe-Diversität ([Kirk 2024](https://doi.org/10.48550/arXiv.2310.06452); [West & Potts 2025](https://doi.org/10.48550/arXiv.2505.00047)), LLM-Hilfe homogenisiert menschliche Ideen ([Doshi & Hauser 2024](https://doi.org/10.1126/sciadv.adn5290); [Anderson 2024](https://doi.org/10.1145/3635636.3656204)) und verschiedene LLMs ähneln einander ([Wenger & Kenett 2026, PNAS Nexus](https://doi.org/10.1093/pnasnexus/pgag042)). Gegenbefund: Prompting (CoT) holt viel Diversität zurück ([Meincke 2024](https://doi.org/10.48550/arXiv.2402.01727)). Für Edge-Finder: eine Insel mit lokalem Basismodell (nicht Instruct) als Ideengeber. A/B-Test: Instruct- vs. Basismodell als Generator, gleicher Prüfer; Messgröße = Anzahl unterschiedlicher bestandener Hypothesen (Cluster) statt Gesamtzahl.

#### M11 Inseln und Quality-Diversity (B)
Inselmodelle brauchen seltene, nicht zu häufige Migration ([Skolicki & De Jong 2005](https://doi.org/10.1145/1068009.1068219)); mäßig vernetzte Agenten schlagen stark vernetzte langfristig ([Lazer & Friedman 2007](https://doi.org/10.2189/asqu.52.4.667)). MAP-Elites liefert diverse gute Lösungen ([Mouret & Clune 2015](https://doi.org/10.48550/arXiv.1504.04909); [Cully 2015](https://doi.org/10.1038/nature14422)); beide Arbeiten teilen die Autoren Mouret und Clune, sind also nicht unabhängig (Note C). Gegenbefunde: 'Diversität schlägt Können' ist landschaftsabhängig ([Hong & Page 2004](https://doi.org/10.1073/pnas.0403723101) vs. [Grim 2019](https://doi.org/10.1086/701070)), reine Neuheitssuche versagt in großen Räumen ([Cuccu & Gomez 2011](https://doi.org/10.1007/978-3-642-20525-5_24)) – passt zum eigenen verworfenen out_novelty-Versuch – und LLM-Debatte schlägt Self-Consistency nicht zuverlässig ([Smit 2024](https://doi.org/10.48550/arXiv.2311.17371)). A/B-Test: 4 Inseln mit Austausch alle 1 vs. alle 7 Nächte; Messgröße = Diversität (Cluster) und Trefferquote der bestandenen Hypothesen. Zusätzlich MAP-Elites-Archiv: Raster aus Datenquelle × Zeitskala, je Zelle beste geprüfte Hypothese.

#### M12 Personas (C)
Rollen-Diskussion ([Lu 2024](https://doi.org/10.48550/arXiv.2405.06373), COLM 2024 laut Autorenangabe) und Multi-Persona ([Wang 2024](https://doi.org/10.18653/v1/2024.naacl-long.15), nur GPT-4) verbessern Kreativmaße; Personas in System-Prompts verbessern Faktenleistung nicht und wirken zufällig ([Zheng 2024, Findings EMNLP](https://doi.org/10.18653/v1/2024.findings-emnlp.888)). Personas sind billig, aber Belege schwach; mit M10 (Modelle ähneln einander) sind echte Unterschiede (Modell, Gedächtnis, Datenzugriff) wahrscheinlich wirksamer als Prompt-Rollen. A/B-Test: 4 Inseln mit Persona-Prompts vs. 4 Inseln mit unterschiedlichem Gedächtnis/Modell; Messgröße = Cluster-Diversität bestandener Hypothesen.

### Nicht geprüft
- Zahlen, die nur im Volltext stehen (Cobbe, Huang, Pathak, Badia-Ablation, Rainbow-Ablation, Lu 2024, Naeini 2023): nicht gelesen, nur Abstracts.
- Cuccu & Gomez 2011: Abstract vom Verlag gesperrt; nur Semantic-Scholar-TLDR gelesen.
- Doshi & Hauser 2024: Zahlen aus arXiv-Fassung 2312.00506, nicht aus der Science-Advances-Fassung abgeglichen.
- Venues: vom Prüf-Agenten nachgetragen: Zheng = Findings of EMNLP 2024, Lu = COLM 2024 (nur Autorenangabe), Li 2023 v1 als Kurzfassung beim Workshop LLM@IJCAI'23.
- arXiv-DOIs (10.48550): über arXiv-API (Titel/Jahr) und Semantic Scholar abgeglichen, nicht über DataCite (Domain nicht freigegeben).
- Unabhängige Replikationen von NEC, Go-Explore, Agent57, EmotionPrompt, sleep-time compute: nicht gesucht/gefunden.
- Direkter Beleg, dass Replay in LLM-Agenten hilft oder nicht hilft: keine Arbeit gefunden.
- Ausgelassen (bewusst, ca.-Grenze 35): Naeini et al. 2023 (Einstellung in LLMs, doi:10.48550/arXiv.2306.11167, keine Zahl im Abstract), PBT (Jaderberg 2017), Verbalized Sampling (Zhang 2025, +1,6–2,1x Diversität), Bellemare 2016, Schmidhuber 2010 (Theorie ohne Messung), Grokking.
