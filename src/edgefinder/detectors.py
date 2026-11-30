"""Die Detektoren der Station Überraschung (Salienz-Analog).

Reine Funktionen auf Listen von (ts, value). Keine Fremdpakete.
1. Bruch: neuer Wert oder neue Änderung passt nicht zur eigenen Geschichte (robuster z-Wert).
2. Entkopplung: zwei sonst gekoppelte Reihen laufen plötzlich auseinander.
3. Neuer Vorlauf: eine Reihe läuft der anderen neuerdings zeitlich voraus.
4. Textneuheit: vorbereitet, aktiv erst mit einer Textquelle.
"""
from __future__ import annotations

import math
from statistics import median

H = 3600


def robust_z(x: float, sample: list[float]) -> float | None:
    """(x - Median) / (1,4826 · MAD). None, wenn die Stichprobe zu klein oder konstant ist."""
    if len(sample) < 12:
        return None
    m = median(sample)
    mad = median(abs(v - m) for v in sample)
    if mad == 0:
        spread = (max(sample) - min(sample)) or 0
        if spread == 0:
            return None
        mad = spread / 20  # Notbehelf bei sehr ruhigen Reihen
    return (x - m) / (1.4826 * mad)


def to_hourly(points: list[tuple[int, float]]) -> dict[int, float]:
    """Mittelwert je voller Stunde."""
    acc: dict[int, list[float]] = {}
    for t, v in points:
        acc.setdefault(t // H * H, []).append(v)
    return {t: sum(vs) / len(vs) for t, vs in acc.items()}


def detect_break(points: list[tuple[int, float]], seasonal: str = "none", horizon_h: int = 24) -> dict | None:
    """Prüft den neuesten Wert auf zwei Arten und meldet den stärkeren Ausschlag.

    niveau:   neuester Stundenwert vs. vergleichbare frühere Stunden
              (weekly: gleiche Wochenstunde, daily: gleiche Tagesstunde, none: letzte 14 Tage)
    änderung: Änderung über `horizon_h` Stunden vs. alle früheren Änderungen gleicher Länge
    """
    hourly = to_hourly(points)
    if len(hourly) < 48:
        return None
    ts = sorted(hourly)
    t_last, x = ts[-1], hourly[ts[-1]]
    hist = [t for t in ts if t <= t_last - horizon_h * H]  # die letzten Stunden nicht als Normal zählen

    if seasonal == "weekly":
        ref = [hourly[t] for t in hist if (t_last - t) % (7 * 24 * H) == 0]
        if len(ref) < 12:  # zu wenig Wochen: gleiche Tagesstunde
            ref = [hourly[t] for t in hist if (t_last - t) % (24 * H) == 0]
    elif seasonal == "daily":
        ref = [hourly[t] for t in hist if (t_last - t) % (24 * H) == 0]
    else:
        ref = [hourly[t] for t in hist if t >= t_last - 14 * 24 * H]
    z_level = robust_z(x, ref)

    diffs = [hourly[t] - hourly[t - horizon_h * H] for t in ts if (t - horizon_h * H) in hourly]
    z_change = robust_z(diffs[-1], diffs[:-horizon_h]) if len(diffs) > horizon_h + 12 else None

    trend_h = 7 * 24
    tdiffs = [hourly[t] - hourly[t - trend_h * H] for t in ts if (t - trend_h * H) in hourly]
    z_trend = robust_z(tdiffs[-1], tdiffs[:-24]) if len(tdiffs) > 24 + 12 else None

    cands = [(abs(z), z, kind) for z, kind in ((z_level, "niveau"), (z_change, "änderung"), (z_trend, "trend_7_tage"))
             if z is not None]
    if not cands:
        return None
    _, z, kind = max(cands)
    return {"z": round(z, 2), "art": kind, "ts": t_last, "wert": x,
            "z_niveau": None if z_level is None else round(z_level, 2),
            "z_änderung": None if z_change is None else round(z_change, 2),
            "z_trend": None if z_trend is None else round(z_trend, 2)}


def _corr(a: list[float], b: list[float]) -> float | None:
    n = len(a)
    if n < 8:
        return None
    ma, mb = sum(a) / n, sum(b) / n
    sa = math.sqrt(sum((x - ma) ** 2 for x in a))
    sb = math.sqrt(sum((y - mb) ** 2 for y in b))
    if sa == 0 or sb == 0:
        return None
    return sum((x - ma) * (y - mb) for x, y in zip(a, b)) / (sa * sb)


def _aligned_diffs(pa, pb, lag_h: int = 0, step_h: int = 1) -> tuple[list[int], list[float], list[float]]:
    """Änderungen über step_h Stunden beider Reihen auf gemeinsamen Zeitpunkten; b um lag_h Stunden verschoben."""
    ha, hb = to_hourly(pa), to_hourly(pb)
    ts, da, db = [], [], []
    st = step_h * H
    for t in sorted(ha):
        tb = t + lag_h * H
        if t - st in ha and tb in hb and tb - st in hb:
            ts.append(t)
            da.append(ha[t] - ha[t - st])
            db.append(hb[tb] - hb[tb - st])
    return ts, da, db


def _sd(x: list[float]) -> float:
    if len(x) < 2:
        return 0.0
    m = sum(x) / len(x)
    return math.sqrt(sum((v - m) ** 2 for v in x) / len(x))


def detect_decoupling(pa, pb, recent_h: int = 72, long_h: int = 30 * 24, min_long: float = 0.5,
                      drop: float = 0.6, step_h: int = 3, min_activity: float = 0.5) -> dict | None:
    """step_h: Änderungen über mehrere Stunden, damit Messrauschen nicht dominiert.
    min_activity: kurzes Fenster braucht mindestens diesen Anteil der üblichen Schwankung, sonst ist es nur Ruhe."""
    ts, da, db = _aligned_diffs(pa, pb, step_h=step_h)
    if len(ts) < 48:
        return None
    t_end = ts[-1]
    rec = [i for i, t in enumerate(ts) if t > t_end - recent_h * H]
    lng = [i for i, t in enumerate(ts) if t_end - long_h * H < t <= t_end - recent_h * H]
    if len(rec) < 24 or len(lng) < 72:
        return None
    r_long = _corr([da[i] for i in lng], [db[i] for i in lng])
    r_rec = _corr([da[i] for i in rec], [db[i] for i in rec])
    if r_long is None or r_rec is None:
        return None
    gap = r_rec - r_long
    act_a = _sd([da[i] for i in rec]) / (_sd([da[i] for i in lng]) or 1e-9)
    act_b = _sd([db[i] for i in rec]) / (_sd([db[i] for i in lng]) or 1e-9)
    active = min(act_a, act_b) >= min_activity
    hit = abs(r_long) >= min_long and abs(gap) >= drop and active
    return {"treffer": hit, "r_lang": round(r_long, 2), "r_kurz": round(r_rec, 2), "abstand": round(gap, 2),
            "ts": t_end, "n_kurz": len(rec), "n_lang": len(lng),
            "aktivitaet": round(min(act_a, act_b), 2), "schritt_h": step_h}


def detect_new_lead(pa, pb, max_lag_h: int = 24, recent_h: int = 7 * 24, long_h: int = 30 * 24,
                    min_recent: float = 0.6, max_long: float = 0.3) -> dict | None:
    """Läuft a neuerdings b voraus? Bester Vorlauf im kurzen Fenster, verglichen mit demselben Vorlauf vorher."""
    best = None
    for lag in range(1, max_lag_h + 1):
        ts, da, db = _aligned_diffs(pa, pb, lag)
        if len(ts) < 72:
            continue
        t_end = ts[-1]
        rec = [i for i, t in enumerate(ts) if t > t_end - recent_h * H]
        lng = [i for i, t in enumerate(ts) if t_end - long_h * H < t <= t_end - recent_h * H]
        if len(rec) < 48 or len(lng) < 72:
            continue
        r_rec = _corr([da[i] for i in rec], [db[i] for i in rec])
        r_long = _corr([da[i] for i in lng], [db[i] for i in lng])
        if r_rec is None or r_long is None:
            continue
        if best is None or abs(r_rec) > abs(best["r_kurz"]):
            best = {"vorlauf_h": lag, "r_kurz": round(r_rec, 2), "r_lang": round(r_long, 2), "ts": t_end}
    if best is None:
        return None
    best["treffer"] = abs(best["r_kurz"]) >= min_recent and abs(best["r_lang"]) < max_long
    return best


def detect_text_novelty(*_args, **_kwargs) -> None:
    """Platzhalter: aktiv, sobald eine Textquelle (z. B. Ausschreibungen, Register) angeschlossen ist."""
    return None


SCALE = {"bruch": 10.0, "entkopplung": 1.2, "vorlauf": 10.0}


def priority(score: float, recent_count: int, scale: float = 10.0) -> float:
    """Überraschungs-Priorisierer (research M7): stark und selten = hohe Priorität (0..1)."""
    strength = min(1.0, abs(score) / scale)
    novelty = 1.0 / (1.0 + recent_count)
    return round(strength * (0.4 + 0.6 * novelty), 3)
