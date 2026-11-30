# Protokoll: Systematische Auswertung der Kreativitätsforschung

Stand: 30.11.2026 · v0.4 · Status: geplant

## Warum

Es gibt sehr viele Studien zur Kreativität. Das Problem ist nicht die Menge, sondern die Qualität: Viele Hirnscan-Studien sind klein, und die Befunde widersprechen sich. Wir wollen nicht eine Meinung (Podcast, einzelne Studie), sondern eine Tabelle, in der jede Aussage ihre Beweislage trägt.

## Ziel

Pro Mechanismus beantworten:
1. Was passiert im Gehirn? (Mechanismus)
2. Wie gut ist das belegt? (Note A–D)
3. Was wäre das Gegenstück in der KI?
4. Wie testen wir dieses Gegenstück in unserem System? (A/B-Experiment)

Die Hirnforschung liefert Hypothesen. Ob ein Baustein in die KI kommt, entscheidet am Ende unser eigener Test auf echten Daten.

## Mechanismen (Startliste)

| # | Mechanismus | Beispiel-Belege zum Start |
|---|---|---|
| M1 | Gedächtnis als Rohstoff (Hippocampus, Episoden) | Duff 2013, Madore 2015 |
| M2 | Erzeugen vs. Bewerten (Ruhenetz, Kontrollnetz, Salienz) | Beaty 2018 PNAS, Cogdell-Brooke 2020 Metaanalyse |
| M3 | Semantisches Netz und Abruf | Kenett 2014/2018 |
| M4 | Inkubation, Pause | Sio & Ormerod 2009 |
| M5 | Schlaf (N1, REM, Tiefschlaf) | Wagner 2004, Cai 2009, Lacaux 2021, Landmann 2016 |
| M6 | Stimmung und Aktivierung | Baas et al. 2008 Metaanalyse |
| M7 | Neugier, Dopamin, Vorhersagefehler | Gruber 2014 |
| M8 | Aufmerksamkeit (offen vs. fokussiert, Meditation) | Colzato 2012, Metaanalysen Meditation |
| M9 | Bewegung | Oppezzo & Schwartz 2014 |
| M10 | Expertise und Einstellung-Effekt | Bilalić 2008, Weisberg |
| M11 | Frische Augen, Außenseiter | Jeppesen & Lakhani 2010 |
| M12 | Fünf Gehirntypen getrennt: neurotypisch, Asperger (Autismus-Diagnose), mildes Asperger (autistische Züge ohne Diagnose), ADHS (kombiniert), ADS (vorwiegend unaufmerksam) – Kreativität und Gründungserfolg | Best 2015, Hoogman 2020/2022, Yu & Wiklund 2021, siehe docs/08 |

## Ablauf

1. **Suche:** PubMed, OpenAlex, Semantic Scholar. Zuerst Metaanalysen und systematische Reviews, dann große oder vorregistrierte Studien, dann Replikationen und Gegenbefunde.
2. **Filter:** Mensch, gesund, messbares Kreativitätsmaß; Läsions-, Experimental- und Längsschnittstudien bevorzugt.
3. **Extraktion je Studie:** Aussage, Design, N, Effektgröße, vorregistriert ja/nein, repliziert ja/nein, Gegenbefunde.
4. **Note je Aussage:**
   - A: Metaanalyse mit konsistentem Effekt oder Läsions- und Experimentaldaten übereinstimmend
   - B: mehrere unabhängige Studien, teils repliziert
   - C: Einzelstudie oder nur Korrelation
   - D: widersprüchlich oder nicht repliziert
5. **Übersetzung:** Mechanismus → KI-Baustein → Testplan.
6. **Prüfung:** Ein zweiter, getrennter Agent prüft Zitate und Zahlen gegen die Quellen.

## Ergebnisdateien

- `research/evidenz.csv`: eine Zeile pro Studie
- `research/mechanismen.md`: Zusammenfassung je Mechanismus mit Note
- `docs/01-gehirn-kreativitaet.md` wird danach überarbeitet

## Werkzeug

Variante 1: Claude Science auf dem Mac. Es durchsucht die Literatur, prüft Zitate mit einem eigenen Prüf-Agenten und hält jede Zahl rückverfolgbar.
Variante 2: Claude im Chat mit Websuche, gleiche Tabelle, Prüfung durch einen getrennten Agenten.

### Ablauf in Claude Science

1. Repo auf den Mac klonen (`git clone https://github.com/Jonker-hub/edge-finder` in `~/AI_Applicatons`).
2. Claude Science öffnen, neue Session, Ordner `edge-finder` mit „Read & write“ freigeben.
3. Auto-Review in den Session-Einstellungen einschalten.
4. Startauftrag unten einfügen.
5. Danach `git add research && git commit -m "Evidenz-Auswertung" && git push`. Claude im Chat liest die Ergebnisse und überarbeitet docs/01.

### Startauftrag für Claude Science

> Führe eine systematische Literaturauswertung zur Neurowissenschaft und Psychologie der Kreativität durch, nach dem Protokoll in `docs/06-evidenz-protokoll.md` im Ordner edge-finder. Arbeite die Mechanismen M1 bis M12 ab. Suche je Mechanismus zuerst Metaanalysen und systematische Reviews, dann große oder vorregistrierte Studien, dann Replikationen und Gegenbefunde. Lege `research/evidenz.csv` an mit den Spalten: mechanismus, aussage, studie, jahr, doi, design, n, effektgroesse, vorregistriert, repliziert, gegenbefund, note. Vergib je Aussage eine Note A bis D nach dem Protokoll. Schreibe `research/mechanismen.md` mit einer Zusammenfassung je Mechanismus und je einem Vorschlag, wie man den Mechanismus in einem KI-System nachbauen und testen kann. Markiere alles, was du nicht prüfen konntest.
>
> Teil B: Suche zusätzlich Arbeiten, die einen dieser Mechanismen in einem Rechenmodell oder KI-System nachgebaut und gemessen haben (z. B. Replay, Inkubation, Neugier/Vorhersagefehler, Erkunden vs. Ausnutzen, Inselmodelle). Lege `research/ki-umsetzungen.csv` an mit: mechanismus, arbeit, jahr, doi, was_nachgebaut, messgroesse, ergebnis, note. Gleiche nicht doppelt mit `docs/07-vorbilder.md`.
