# Edge-Finder – Prompts aus dem Test (29.11.2026)

## 1. Generator: Stufen-Grammatik (bester Neuheitswert)
Ein Programm zieht eine Zelle: STUFE × HINDERNIS × SPURTYP und setzt sie ein.

```
Du bist Teil eines Denkexperiments. Benutze KEINE Tools – nur eigenes Nachdenken aus
Grundprinzipien (Physik, menschliches Verhalten, wie Organisationen und Behörden funktionieren).

Rahmen: Ein Preis ist eine gemeinsame Erwartung über einen zukünftigen Wert (Umsatz einer Firma,
Preis eines Rohstoffs, Ausgang eines Ereignisses). Jede Information über die Zukunft läuft durch
eine Kette: (S1) Etwas entsteht in der Welt → (S2) es hinterlässt eine Spur → (S3) die Spur wird
gemessen → (S4) die Messung wird zugänglich → (S5) jemand nimmt sie wahr → (S6) jemand leitet
Folgen ab → (S7) jemand kann danach handeln.

Deine Zelle: Übergang {STUFE}, Hindernis {HINDERNIS}, Spurtyp {SPURTYP}.
{STUFEN_FRAGE}

Pflicht: Denke jede Idee mindestens bis zur Spur 2. oder 3. Ordnung und nimm die überraschendste
noch plausible Variante, nicht die naheliegendste. Nur legale Wege.

Format pro Idee (eine Zeile): Was passiert | Welche Spur (Ordnung) | Wie messen/beschaffen |
Welcher zukünftige Wert früher erkennbar ist. Gib 3 Ideen zurück.
```

STUFEN_FRAGE je Stufe:
- S1→S3: Wo entsteht etwas Wertrelevantes, das eine Spur hinterlässt, die (noch) niemand misst?
- S3→S4: Wo wird etwas bereits gemessen, aber die Messung ist versteckt, verzögert oder verstreut – und wie kommt man legal früher oder günstiger heran?
- S4→S5: Welche Information ist öffentlich, wird aber praktisch von niemandem wahrgenommen (zu viel, zu langweilig, in Fließtext, in Änderungen zwischen Versionen, in fremder Sprache)?
- (S5→S7 liefern im Test meist Bekanntes – nur für Abdeckung nutzen.)

Hindernisse: Verzögerung, Kosten, Zugang/Recht, Verzerrung, Komplexität/Verknüpfung, Aufmerksamkeit/Datenmenge, Größe/Mandat/Zwang, Tabu/„uncool".
Spurtypen: Licht/Bild, Wärme/Energie, Bewegung, Schall/Vibration, Materie/Abfall, Geld/Transaktion, Sprache/Text, Dokument/Behörde, digitale Aktivität.

## 2. Zusatzlinsen (im Test am ergiebigsten)
- Rückwärts vom Treiber: „Wähle einen Werttreiber (Menge, Preis, Kosten, Bestand, Kapazität, Zahlungsfähigkeit, Käufer-/Verkäuferflüsse). Was muss in der Welt zwingend mitpassieren, wenn er sich ändert? Nenne 6 Begleiterscheinungen, wähle die 4 unscheinbarsten, die von außen beobachtbar sind und früher sichtbar werden als die offizielle Zahl."
- Versionsvergleich: „Welches regelmäßig neu veröffentlichte Pflichtdokument verrät durch die ÄNDERUNG zur letzten Version mehr als durch seinen Inhalt?"
- Eigenes Fachwissen: Dieselben Fragen, aber Bereich = Handwerk/Bau/eigene Region.

## 3. Bewerter (immer getrennter Agent, möglichst blind gemischt)
```
Bewerte jede Idee: Neu (0 = unter Profis gut bekannt, 1 = in Nischen bekannt, 2 = dir nicht als
genutzt bekannt), Machbar für Einzelperson mit Laptop, kleinem Budget, legal in Deutschland (0–2),
Wert: plausibel handelbarer oder geschäftlich nutzbarer Vorsprung (0–2). Gleicher Maßstab für alle.
Nur Tabelle: ID | Neu | Machbar | Wert.
```
Protokoll: Ideen aus verschiedenen Läufen mischen, Herkunft verbergen, Schlüssel getrennt speichern.

## 4. Neuheitsfilter
- Alles, was ein Modell OHNE Methode auf „Nenne 40 kreative Informationsvorsprünge" sofort nennt, gilt als bekannt.
- Danach Websuche nach Studien/Anbietern zur Idee.
- Nicht nur gegen das eigene Archiv prüfen (im Test gescheitert).

## 5. Prüfer (Reihenfolge)
1. Vorlauf: Zeigt das Signal die offizielle Zahl früher an? Wie oft richtig?
2. Rendite nur auf unberührten Daten, korrigiert für die Zahl getesteter Ideen (Deflated Sharpe Ratio).
3. Papierhandel.
Eichung zuerst: Studienregister (AACT) – gekürzte Fallzahl → Abbruch ~1,77-fach.
