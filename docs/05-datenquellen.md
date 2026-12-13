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

## Texte von echten Menschen: geprüft am 13.12.2026 (v0.29)

Wunsch Jonah: mehr offene Plattformen mit echten Menschen, auch spezielle Fachbereiche, z. B. 4chan.

**Läuft (frei, ohne Schlüssel, ohne Anmeldung):**

| Quelle | Was | Zugang | Code |
|---|---|---|---|
| 4chan live | 22 jugendfreie Fach-Boards (sci, his, biz, diy, lit, g, out, ck, tg, sp, trv, fit, adv, wsr …), kein /pol/, /b/ oder NSFW | offizielle Lese-API a.4cdn.org, 1 Anfrage/s über alle Prozesse | `sources/gemeinschaften.py` |
| 4chan-Archiv vor KI | Beiträge bis 31.12.2021 (Boards g, his, fit, k, tv, co, vr) | Desuarchive, FoolFuuka-JSON-API | dto. |
| PubMed | Abstracts Medizin und Biologie | NCBI E-Utilities, frei bis 3 Anfragen/s | dto. |
| Discourse-Fachforen (17) | u. a. Home Assistant (Haustechnik), iNaturalist (Natur), ethresear.ch, Ethereum Magicians, Uniswap-Governance (Krypto/Finanzen), Datamethods (Medizin-Statistik), Stan (Statistik), Arduino (Elektronik), Level1Techs (Hardware), Hugging Face (KI), NixOS, Obsidian | `search.json` öffentlich | `sources/vielfalt.py` |

**Geprüft, aber nicht frei oder zu wenig Nutzen (Stand 13.12.):**

| Quelle | Ergebnis |
|---|---|
| archived.moe | 403 (Cloudflare) |
| 4plebs (Archiv /tg/, /sp/ …) | Such-API antwortet 422 |
| warosu (Archiv /biz/, /sci/, /ck/) | 429, nur HTML |
| Lobsters | keine Such-API als JSON (nur Tag-Listen) |
| Tildes | keine API, nur HTML |
| mbin/kbin (fedia.io, kbin.earth) | geht, liefert aber fast nur gespiegelte Lemmy-Beiträge (Lemmy läuft schon) |
| Bogleheads (phpBB, Finanzen) | Suche 403 für Gäste; RSS nur die neuesten Beiträge, nicht suchbar |
| LKML / lore.kernel.org | geht, aber fast nur Code-Patches |
| Europe PMC | keine Antwort (Zeitüberschreitung); PubMed deckt das ab |
| CourtListener (Urteile USA) | braucht inzwischen einen Token (401/403) |
| EPO OPS (Patente) | braucht Schlüssel (403); Google Patents ohne offene API |
| Gutenberg (gutendex) | Zeitüberschreitung bzw. leer |
| Habr (Russland) | API 400 |
| Usenet (Internet Archive) | nur als große mbox-Archive, keine Suche je Beitrag |
| Wikipedia-Diskussionsseiten | ginge, belastet aber dieselbe Wikipedia, die bei 8 Gehirnen schon drosselt (429); später |
