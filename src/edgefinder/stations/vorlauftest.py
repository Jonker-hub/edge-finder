"""Rechnung des Datentests: Läuft eine Reihe einer anderen voraus? Ohne Fremdpakete.

Regeln aus dem Bauplan (docs/09, Abschnitt 5, Teil 2):
- Änderungen statt Stände vergleichen (log-Differenzen je Takt).
- Vergleich gegen die eigene Vergangenheit der Zielreihe: gemessen wird, was die führende Reihe über den
  eigenen Vorwert der Zielreihe hinaus erklärt (Rest nach Abzug des eigenen Vorlaufs).
- Vergleich gegen Zufallsvermutungen: p-Wert aus zyklisch verschobenen Reihen (Verschiebung zerstört den Zeitbezug,
  behält aber Form und Schwankung).
- Versiegelter Teil (letztes Drittel) wird genau einmal geöffnet, mit dem vorab festgelegten Versatz.
- Korrektur für mehrere probierte Abstände (Bonferroni) nur für den nachträglichen Suchlauf, der nur protokolliert wird.
"""
from __future__ import annotations

import math
import random

TAKT_S = {"stunde": 3600, "tag": 86400, "woche": 7 * 86400, "monat": 30 * 86400}


def buckets(punkte: list[tuple[int, float]], takt: str, summe: bool) -> dict[int, float]:
    s = TAKT_S[takt]
    acc: dict[int, list[float]] = {}
    for t, v in punkte:
        acc.setdefault(t // s, []).append(v)
    return {k: (sum(v) if summe else sum(v) / len(v)) for k, v in acc.items()}


def aenderungen(x: dict[int, float], y: dict[int, float]) -> tuple[list[float], list[float]]:
    """Gemeinsame, lückenlose Takte → log-Änderungen beider Reihen."""
    ks = sorted(set(x) & set(y))
    dx, dy = [], []
    for a, b in zip(ks, ks[1:]):
        if b != a + 1:
            continue
        dx.append(math.log1p(max(x[b], 0)) - math.log1p(max(x[a], 0)))
        dy.append(math.log1p(max(y[b], 0)) - math.log1p(max(y[a], 0)))
    return dx, dy


def _corr(a: list[float], b: list[float]) -> float:
    n = len(a)
    if n < 3:
        return 0.0
    ma, mb = sum(a) / n, sum(b) / n
    sa = math.sqrt(sum((v - ma) ** 2 for v in a))
    sb = math.sqrt(sum((v - mb) ** 2 for v in b))
    if sa == 0 or sb == 0:
        return 0.0
    return sum((u - ma) * (v - mb) for u, v in zip(a, b)) / (sa * sb)


def _rest(ziel: list[float], vor: list[float]) -> list[float]:
    """Ziel ohne den Teil, den der eigene Vorwert schon erklärt (einfache Regression)."""
    n = len(ziel)
    mv, mz = sum(vor) / n, sum(ziel) / n
    var = sum((v - mv) ** 2 for v in vor)
    b = sum((v - mv) * (z - mz) for v, z in zip(vor, ziel)) / var if var else 0.0
    return [z - mz - b * (v - mv) for v, z in zip(vor, ziel)]


def statistik(dx: list[float], dy: list[float], lag: int) -> float:
    """Korrelation von dx[t] mit dem Rest von dy[t+lag] nach Abzug von dy[t+lag-1]."""
    n = len(dx) - lag
    if n < 4 or lag < 1:
        return 0.0
    ziel = dy[lag:]
    vor = dy[lag - 1:lag - 1 + n]
    return _corr(dx[:n], _rest(ziel, vor))


def p_wert(dx: list[float], dy: list[float], lag: int, r: float, rnd: random.Random, n: int = 400) -> float:
    """Anteil zufällig verschobener Führungsreihen mit mindestens so starkem Zusammenhang in gleicher Richtung."""
    m = len(dx)
    if m < 10:
        return 1.0
    hoeher = 0
    for _ in range(n):
        k = rnd.randint(lag + 2, m - lag - 2) if m - lag - 2 > lag + 2 else 1
        z = statistik(dx[k:] + dx[:k], dy, lag)
        if (z >= r if r >= 0 else z <= r):
            hoeher += 1
    return (hoeher + 1) / (n + 1)


def pruefen(dx: list[float], dy: list[float], lag: int, richtung: int, rnd: random.Random,
            min_n: int = 24) -> dict:
    """Entdeckung (erste 2/3) und versiegelter Teil (letztes 1/3) mit vorab festgelegtem Versatz."""
    n = len(dx)
    grenze = (2 * n) // 3
    e_dx, e_dy, v_dx, v_dy = dx[:grenze], dy[:grenze], dx[grenze:], dy[grenze:]
    if len(v_dx) - lag < min_n // 2 or len(e_dx) - lag < min_n:
        return {"ergebnis": "zu_wenig_daten", "n": n, "bricht": f"nur {n} gemeinsame Takte"}
    r_e = statistik(e_dx, e_dy, lag)
    p_e = p_wert(e_dx, e_dy, lag, r_e, rnd)
    # Suchlauf über andere Versätze, nur zur Einordnung (Bonferroni)
    lags = range(1, min(13, len(e_dx) // 4))
    such = {L: statistik(e_dx, e_dy, L) for L in lags}
    best = max(such, key=lambda L: abs(such[L])) if such else lag
    out = {"n": n, "takte_entdeckung": len(e_dx), "takte_versiegelt": len(v_dx), "versatz": lag,
           "r_entdeckung": round(r_e, 3), "p_entdeckung": round(p_e, 4),
           "bester_versatz": best, "r_bester": round(such.get(best, 0.0), 3), "probierte_versaetze": len(such)}
    if richtung * r_e <= 0 or p_e >= 0.05:
        return {**out, "ergebnis": "durchgefallen",
                "bricht": "Entdeckung: kein Vorlauf über die eigene Vergangenheit hinaus"
                          + (" (falsche Richtung)" if richtung * r_e <= 0 else f" (p = {p_e:.2f})")}
    r_v = statistik(v_dx, v_dy, lag)  # versiegelter Teil: einmal geöffnet
    p_v = p_wert(v_dx, v_dy, lag, r_v, rnd)
    out.update({"r_versiegelt": round(r_v, 3), "p_versiegelt": round(p_v, 4),
                "schrumpfung": round(r_v / r_e, 2) if r_e else None})
    if richtung * r_v <= 0 or p_v >= 0.1:
        return {**out, "ergebnis": "durchgefallen", "bricht": "versiegelter Teil: Vorlauf hält nicht"}
    return {**out, "ergebnis": "bestanden", "bricht": ""}
