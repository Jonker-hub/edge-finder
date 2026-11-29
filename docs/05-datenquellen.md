# Datenquellen: Auswahl für den Start

Stand: 29.11.2026 · v0.3 · System läuft auf dem Mac Mini

Kriterien: kostenlos, maschinell abrufbar, häufig aktualisiert, **schnelles Feedback** (damit die Irrtumsliste schnell wächst), verschiedene Branchen.

| Quelle | Branche | Takt | Zugang | Feedback-Tempo | Haken |
|---|---|---|---|---|---|
| Pegelonline (WSV) | Wasser, Logistik | ca. 15 min | offene REST-API | Tage–Wochen | wenige Messgrößen |
| SMARD (Bundesnetzagentur) | Strom | stündlich | offener Download/API | Stunden–Tage | nur Deutschland |
| ENTSO-E Transparency | Strom Europa | stündlich | API mit kostenlosem Token | Stunden–Tage | Registrierung |
| Wikipedia-Seitenaufrufe | Aufmerksamkeit, alle Themen | täglich | offene API | Tage | nur indirekt |
| Steam Community Market | Spiele-Items (CS2 u. a.) | laufend | öffentliche Endpunkte, ohne Schlüssel | Stunden–Tage | strenges Limit pro IP |
| Roblox-Limiteds (Rolimons, Roblox Economy) | Spiele-Items | laufend | inoffiziell | Stunden–Tage | Roblox selbst liefert keine Preis-Historie; Rolimons-Werte setzt Personal |
| TED (EU-Ausschreibungen) | Staat, Bau, IT | täglich | API | Wochen–Monate | langsam |
| SEC EDGAR | Firmen USA | laufend | offene API | Wochen | viel Text |
| DWD Open Data | Wetter | stündlich | offen | Tage | eher Ursache als Signal |

## Empfehlung Start (3)

1. **Pegelonline**: physische Welt, sauber, kostenlos.
2. **SMARD**: Strom, stündlich, viele Reihen für Entkopplungs- und Vorlauf-Detektoren.
3. **Steam Community Market**: Spielwiese mit schnellem Feedback und Preisen, die Menschen setzen. Ideal, um die Irrtumsliste in Wochen statt Monaten zu füllen. Nur lesen, Limit respektieren (Cache, langsamer Abruf).

Wikipedia-Seitenaufrufe als vierte Quelle, sobald die drei laufen.
