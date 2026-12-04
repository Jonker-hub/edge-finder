"""Station Überraschung für Texte (Gehirne mit Lebenslauf, ab Test 1).

Leitfrage: Was hätte ich nach allem, was ich in dieser Welt bisher erlebt habe, nicht erwartet?

- Welt-Tagebuch: je Welt (Interesse, aus dem ein Lesefaden stammt) die Begriffe, die dort schon vorkamen.
  Anfangs leer. Die Erlebnisse werden in Lebensreihenfolge abgearbeitet, Überraschung gilt also immer
  relativ zu dem, was das Gehirn *damals* wusste.
- Neu: Begriff, der im ganzen Leben noch nie vorkam. Gemessen als Anteil am Artikel.
- Fremd: Begriff, der *typisch* für eine andere Welt ist (dort in mindestens 30 % der Artikel, bei 3+ Artikeln),
  in dieser Welt aber noch nie vorkam, obwohl das Gehirn hier schon mindestens 5 Artikel gelesen hat.
  Allerweltsbegriffe (in mehr als einem Viertel aller Welten) zählen nie. Kandidaten für spätere Mischungen.
- Zufallsfäden: Ein Faden, der mit einem Zufallsartikel beginnt, ist eine eigene Welt („Zufall: <Titel>“).
- Namen: Wörter, die fast immer vor einem weiteren großgeschriebenen Wort stehen (Hans Müller), zählen nicht.
- Gewöhnung: Ein Begriff, der schon als fremd aufgefallen ist, zählt beim nächsten Mal halb so viel.
- Markierung: Ein Erlebnis wird markiert, wenn seine Überraschung zu den stärksten 20 % des bisherigen
  eigenen Lebens gehört. Keine feste Schwelle.
Begriffe: großgeschriebene Wörter ab 4 Buchstaben (im Deutschen fast immer Substantive), ohne Füllwörter.
"""
from __future__ import annotations

import json
import math
import re
from collections import defaultdict

from ..events import EventLog
from ..store import Store

NAME = "ueberraschung"
WORT = re.compile(r"\b[A-ZÄÖÜ][a-zäöüß]{3,}\b")
STOP = set("""
Aber Alle Allem Allen Aller Alles Also Andere Anderen Anderem Anderer Anfang Arten Auch Außerdem Bedeutung Begriff
Beide Beiden Beim Beispiel Besonders Bereits Damit Danach Daher Dabei Dafür Dagegen Damals Dann Darauf Darin Darum
Davon Dazu Denn Deren Deshalb Dessen Diese Diesem Diesen Dieser Dieses Doch Dort Durch Ebenfalls Eine Einem Einen
Einer Eines Einige Einigen Einiger Erst Etwa Etwas Früher Ganz Gegen Genau Gibt Heute Heutzutage Hier Ihre Ihrem
Ihren Ihrer Ihres Immer Insgesamt Jahr Jahre Jahren Jahres Jahrhundert Jahrhunderts Jede Jedem Jeden Jeder Jedes
Jedoch Jetzt Kann Kein Keine Können Lange Manche Manchmal Mehr Meist Meisten Meistens Möglichkeit Name Namen Nach
Neben Noch Nicht Nur Oder Ohne Seit Seine Seinem Seinen Seiner Seines Selbst Sich Sind Sowie Später Teil Teile
Teilen Unter Viele Vielen Vom Weil Weitere Weiteren Wenn Wurde Wurden Wird Zeit Zudem Zwar Zwischen Über Siehe
Literatur Weblinks Einzelnachweise Quelle Quellen Ende Mitte Hälfte Prozent Woche Wochen Monat Monate Tage Tagen
Gemeinsam Gleichzeitig Grund Gründe Hilfe Meter Kilometer Stunden Minuten Euro Million Millionen Milliarden
""".split())


KLEIN = re.compile(r"\b[a-zäöüß]{4,}\b")


def begriffe(text: str, klein: set[str] | None = None) -> set[str]:
    """Großgeschriebene Wörter; was irgendwo auch kleingeschrieben vorkommt (Satzanfang wie „Häufig“), fliegt raus."""
    klein = klein or set()
    return {w for w in WORT.findall(text) if w not in STOP and w.lower() not in klein}


VERSION = 2  # bei Änderung der Regeln wird das ganze Leben neu durchgespielt
NAMENSFOLGE = re.compile(r"\b([A-ZÄÖÜ][a-zäöüß]{3,}) [A-ZÄÖÜ]")


def namen(texte) -> set[str]:
    """Wörter, die in mindestens 90 % ihrer Vorkommen direkt vor einem großgeschriebenen Wort stehen."""
    vor, alle = defaultdict(int), defaultdict(int)
    for tx in texte:
        for w in NAMENSFOLGE.findall(tx):
            vor[w] += 1
        for w in WORT.findall(tx):
            alle[w] += 1
    return {w for w, n in vor.items() if alle[w] >= 2 and n / alle[w] >= 0.9}


def welten_zuordnen(rows):
    """Zufallsfäden bekommen eine eigene Welt, benannt nach ihrem ersten Artikel."""
    out, aktuell = {}, None
    for nr, welt, weg, titel in rows:
        if welt == "zufall":
            if weg == "zufall" or aktuell is None:
                aktuell = f"Zufall: {titel}"
            out[nr] = aktuell
        else:
            out[nr] = welt
            aktuell = None
    return out


class UeberraschungText:
    def __init__(self, store: Store, log: EventLog):
        self.store, self.log = store, log
        db = store.db
        db.executescript("""
        CREATE TABLE IF NOT EXISTS tagebuch (welt TEXT NOT NULL, wort TEXT NOT NULL, n INTEGER NOT NULL, PRIMARY KEY (welt, wort));
        CREATE TABLE IF NOT EXISTS ueberraschungen (
          nr INTEGER PRIMARY KEY AUTOINCREMENT, erlebnis_nr INTEGER NOT NULL, art TEXT NOT NULL, staerke REAL NOT NULL,
          markiert INTEGER NOT NULL, woerter TEXT NOT NULL);
        CREATE INDEX IF NOT EXISTS idx_ue_erl ON ueberraschungen(erlebnis_nr);
        """)

    def _laden(self):
        tb = defaultdict(dict)
        for w, t, n in self.store.db.execute("SELECT welt, wort, n FROM tagebuch"):
            tb[w][t] = n
        glob, welten = defaultdict(int), defaultdict(set)
        for w, d in tb.items():
            for t, n in d.items():
                glob[t] += n
                welten[t].add(w)
        hist = {"neu": [], "fremd": []}
        for art, s in self.store.db.execute("SELECT art, staerke FROM ueberraschungen ORDER BY nr"):
            hist[art].append(s)
        gewohnt = self.store.recall(NAME, "gewohnt", {})
        return tb, glob, welten, hist, gewohnt

    @staticmethod
    def _markiert(wert: float, hist: list[float]) -> bool:
        if len(hist) < 20 or wert <= 0:
            return False
        s = sorted(hist)
        return wert >= s[int(0.8 * (len(s) - 1))]

    def run(self, limit: int | None = None) -> dict:
        db = self.store.db
        if self.store.recall(NAME, "version", 1) != VERSION:
            db.executescript("DELETE FROM tagebuch; DELETE FROM ueberraschungen;")
            for k in ("bis_erlebnis", "gewohnt", "artikel_je_welt"):
                self.store.remember(NAME, k, {} if k != "bis_erlebnis" else 0)
            self.store.remember(NAME, "version", VERSION)
        bis = self.store.recall(NAME, "bis_erlebnis", 0)
        q = "SELECT nr, welt, titel, text, alter_j FROM erlebnisse WHERE nr > ? ORDER BY nr"
        rows = list(db.execute(q + (f" LIMIT {int(limit)}" if limit else ""), (bis,)))
        if not rows:
            return {"geprueft": 0, "markiert": []}
        tb, glob, welten, hist, gewohnt = self._laden()
        klein, texte = set(), []
        for (tx,) in db.execute("SELECT text FROM erlebnisse"):
            klein.update(KLEIN.findall(tx))
            texte.append(tx)
        klein |= {w.lower() for w in namen(texte)}
        weltmap = welten_zuordnen(db.execute("SELECT nr, welt, weg, titel FROM erlebnisse ORDER BY nr"))
        docs = self.store.recall(NAME, "artikel_je_welt", {})
        markiert = []
        for nr, welt, titel, text, alter in rows:
            welt = weltmap.get(nr, welt)
            T = begriffe(text, klein)
            neu = sorted(t for t in T if glob[t] == 0)
            gross = {w for w, n in docs.items() if n >= 5}  # Welten mit Erfahrung
            W = max(4, len(gross))
            erfahren = welt in gross
            n_all = max(1, sum(docs.values()))
            def typisch(t):  # in mindestens einer anderen erfahrenen Welt in 30 %+ der Artikel
                return any(w in gross and tb[w].get(t, 0) / docs[w] >= 0.3 for w in welten[t] if w != welt)
            def allerwelt(t):  # in mehr als einem Viertel der Welten oder in mehr als 5 % aller Artikel
                return len(welten[t] & gross) > W // 4 or (n_all >= 100 and glob[t] > 0.05 * n_all)
            fremd = sorted((t for t in T if erfahren and tb[welt].get(t, 0) == 0 and glob[t] >= 2
                            and not allerwelt(t) and typisch(t)),
                           key=lambda t: -(glob[t] * math.log(W / max(1, len(welten[t] & gross)) + 1)))
            anteil = round(len(neu) / max(1, len(T)), 3)
            st_f = round(sum(0.5 ** gewohnt.get(t, 0) * math.log1p(glob[t]) * math.log(W / max(1, len(welten[t] & gross)) + 1)
                             for t in fremd), 2)
            for art, wert, woerter in (("neu", anteil, neu[:15]), ("fremd", st_f, fremd[:15])):
                m = self._markiert(wert, hist[art])
                hist[art].append(wert)
                extra = ({t: sorted((w for w in welten[t] if w != welt and docs.get(w, 0)),
                                    key=lambda w: -tb[w].get(t, 0) / docs[w])[:3] for t in woerter}
                         if art == "fremd" else {})
                db.execute("INSERT INTO ueberraschungen(erlebnis_nr, art, staerke, markiert, woerter) VALUES(?,?,?,?,?)",
                           (nr, art, wert, int(m), json.dumps({"woerter": woerter, "bekannt_aus": extra}, ensure_ascii=False)))
                if m:
                    markiert.append((nr, art, wert, titel))
                    was = ", ".join(woerter[:5])
                    inhalt = (f"Alter {alter:.1f}: „{titel}“ bringt viel Neues ({anteil:.0%}): {was}" if art == "neu" else
                              f"Alter {alter:.1f}: in „{titel}“ (Welt {welt}) tauchen fremde Begriffe auf: {was}")
                    self.log.emit(NAME, "gedaechtnis", "markiert", inhalt,
                                  daten={"erlebnis": nr, "art": art, "staerke": wert, "welt": welt, "woerter": woerter[:8],
                                         "bekannt_aus": extra})
            for t in fremd:
                gewohnt[t] = gewohnt.get(t, 0) + 1
            for t in T:  # erst jetzt ins Tagebuch: der Artikel ist erlebt
                tb[welt][t] = tb[welt].get(t, 0) + 1
                glob[t] += 1
                welten[t].add(welt)
                db.execute("INSERT INTO tagebuch(welt, wort, n) VALUES(?,?,1) ON CONFLICT(welt, wort) DO UPDATE SET n = n + 1",
                           (welt, t))
            docs[welt] = docs.get(welt, 0) + 1
            bis = nr
        db.commit()
        self.store.remember(NAME, "artikel_je_welt", docs)
        self.store.remember(NAME, "gewohnt", gewohnt)
        self.store.remember(NAME, "bis_erlebnis", bis)
        return {"geprueft": len(rows), "markiert": markiert}
