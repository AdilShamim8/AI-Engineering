"""Lab 17 reference solution — judge calibration math."""
import math
import random

from starter import FIXTURE


def confusion_pairs(pairs):
    tp = fp = fn = tn = 0
    for judge, human in pairs:
        if judge and human:
            tp += 1
        elif judge and not human:
            fp += 1
        elif not judge and human:
            fn += 1
        else:
            tn += 1
    return dict(tp=tp, fp=fp, fn=fn, tn=tn)


def tpr(tp, fp, fn, tn):
    denom = tp + fn
    if denom == 0:
        return None
    return tp / denom


def tnr(tp, fp, fn, tn):
    denom = tn + fp
    if denom == 0:
        return None
    return tn / denom


def calibration_verdict(pairs, min_tpr=0.75, min_tnr=0.75):
    cm = confusion_pairs(pairs)
    t = tpr(**cm)
    n = tnr(**cm)
    reasons = []
    if t is None or n is None:
        if t is None:
            reasons.append("tpr undefined (no real failures labeled)")
        if n is None:
            reasons.append("tnr undefined (no real passes labeled)")
        return dict(tp=cm["tp"], fp=cm["fp"], fn=cm["fn"], tn=cm["tn"],
                    tpr=t, tnr=n, ships=False, reasons=reasons)
    if t < min_tpr:
        reasons.append(f"tpr {t:.2f} below {min_tpr}: misses real failures")
    if n < min_tnr:
        reasons.append(f"tnr {n:.2f} below {min_tnr}: false alarms on good answers")
    return dict(tp=cm["tp"], fp=cm["fp"], fn=cm["fn"], tn=cm["tn"],
                tpr=t, tnr=n, ships=(not reasons), reasons=reasons)


def bootstrap_ci(pairs, metric, n_boot=1000, seed=42, frac=0.8):
    rng = random.Random(seed)
    vals = []
    n = max(2, math.ceil(len(pairs) * frac))
    for _ in range(n_boot):
        sample = [pairs[rng.randrange(len(pairs))] for _ in range(n)]
        cm = confusion_pairs(sample)
        m = tpr(**cm) if metric == "tpr" else tnr(**cm)
        if m is not None:
            vals.append(m)
    if not vals:
        return (None, None)
    vals.sort()
    def pct(p):
        return vals[min(len(vals) - 1, int(p * len(vals)))]
    return (pct(0.05), pct(0.95))
