"""Lab 18 reference solution — the regression gate."""
from starter import GOLDEN


def score_run(golden, run_index):
    wp = 0
    total = 0
    for row in golden:
        _, w, old, new = row
        passed_run = old if run_index == 3 else new
        total += w
        if passed_run:
            wp += w
    return wp, total


def regression_report(golden):
    old_wp, total = score_run(golden, 3)
    new_wp, _ = score_run(golden, 4)
    regressions = [(cid, w) for cid, w, old, new in golden if old and not new]
    fixes = [(cid, w) for cid, w, old, new in golden if not old and new]
    core = [(cid, w) for cid, w in regressions if w == 2]
    return dict(old_rate=old_wp / total, new_rate=new_wp / total,
                regressions=regressions, fixes=fixes,
                core_regressions=core)


def gate_verdict(golden, *, max_core_regressions=0, min_rate_delta=0.0,
                 max_any_regressions=None):
    r = regression_report(golden)
    reasons = []
    if len(r["core_regressions"]) > max_core_regressions:
        reasons.append(
            f"core regressions {len(r['core_regressions'])} > "
            f"{max_core_regressions}: {', '.join(c for c, _ in r['core_regressions'])}")
    delta = r["new_rate"] - r["old_rate"]
    if delta < min_rate_delta:
        reasons.append(
            f"weighted delta {delta:+.3f} below required {min_rate_delta:+.3f}")
    if max_any_regressions is not None and \
            len(r["regressions"]) > max_any_regressions:
        reasons.append(
            f"total regressions {len(r['regressions'])} > {max_any_regressions}")
    return dict(merges=(not reasons), reasons=reasons, **r)


def render_report(report, width=58):
    lines = []
    for cid, w in report["regressions"]:
        lines.append(f"REG {cid} (w{w})")
    for cid, w in report["fixes"]:
        lines.append(f"FIX {cid} (w{w})")
    lines.append(f"old {report['old_rate']:.3f} | new {report['new_rate']:.3f}")
    lines.append(f"CORE REGRESSIONS: {len(report['core_regressions'])}")
    return "\n".join(lines)
