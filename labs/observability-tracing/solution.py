"""Lab 19 reference solution — trace analysis, percentiles, cost, SLOs."""
import math

from starter import PRICE_PER_1K, TRACES


def span_total_ms(trace):
    return sum(s["ms"] for s in trace["spans"])


def percentile(values, p):
    if not values:
        return None
    vals = sorted(values)
    n = len(vals)
    rank = max(1, math.ceil(p / 100 * n))
    return vals[rank - 1]


def latency_report(traces):
    totals = [span_total_ms(t) for t in traces]
    return dict(p50=percentile(totals, 50), p95=percentile(totals, 95),
                p99=percentile(totals, 99))


def token_report(traces):
    per_trace = [sum(s.get("tokens", 0) for s in t["spans"]) for t in traces]
    total = sum(per_trace)
    return dict(total_tokens=total,
                est_cost=round(total / 1000 * PRICE_PER_1K, 6),
                per_trace_avg=total / len(traces))


def error_report(traces):
    timeouts = sum(1 for t in traces
                   if any(s["status"] == "timeout" for s in t["spans"]))
    retries = sum(1 for t in traces if any(
        s["status"] == "retry_then_ok" or "ms_retry" in s
        for s in t["spans"]))
    worst = max(traces, key=span_total_ms)["trace_id"]
    return dict(timeout_rate=timeouts / len(traces),
                retry_rate=retries / len(traces), worst=worst)


def slo_check(traces, *, p95_ms=2500, timeout_max=0.25):
    lat = latency_report(traces)
    err = error_report(traces)
    reasons = []
    if lat["p95"] > p95_ms:
        reasons.append(f"p95 {lat['p95']}ms above {p95_ms}ms")
    if err["timeout_rate"] > timeout_max:
        reasons.append(
            f"timeout rate {err['timeout_rate']:.2f} above {timeout_max:.2f}")
    return dict(meets=(not reasons), reasons=reasons, **lat, **err)
