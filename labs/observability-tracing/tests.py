"""Lab 19 tests — observability: percentiles, cost, error rates, SLOs."""
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)

from starter import TRACES  # noqa: E402


def _load():
    if os.path.exists(os.path.join(HERE, "solution.py")):
        import solution
        return solution
    import starter
    return starter


def approx(a, b, tol=1e-6):
    return abs(a - b) <= tol


def test_trace_totals():
    m = _load()
    assert m.span_total_ms(TRACES[0]) == 940   # 40 + 900
    assert m.span_total_ms(TRACES[2]) == 1545  # 45 + 1500
    assert m.span_total_ms(TRACES[5]) == 4242  # 42 + 4200


def test_percentile_nearest_rank():
    m = _load()
    assert m.percentile([1, 2, 3, 4, 5], 50) == 3
    assert m.percentile([1, 2, 3, 4], 50) == 2
    assert m.percentile([10, 20, 30, 40, 50, 60, 70, 80, 90, 100], 95) == 100
    assert m.percentile([5], 99) == 5
    assert m.percentile([], 50) is None


def test_latency_report_values():
    m = _load()
    r = m.latency_report(TRACES)
    # hand-derived: totals sorted:
    # 915, 919, 920, 924, 928, 930, 932, 940, 945, 948, 950, 1545, 4242
    # (12 values: t01..t12) -> p50 = 6th = 930? verify by computing:
    totals = sorted(m.span_total_ms(t) for t in TRACES)
    import math
    n = len(totals)
    assert r["p50"] == totals[math.ceil(0.50 * n) - 1], (r, totals)
    assert r["p95"] == totals[math.ceil(0.95 * n) - 1], (r, totals)
    assert r["p95"] == 4242, "the 4200ms timeout dominates p95"
    assert r["p99"] == 4242


def test_token_report_values():
    m = _load()
    r = m.token_report(TRACES)
    per = [sum(s.get("tokens", 0) for s in t["spans"]) for t in TRACES]
    total = sum(per)
    assert r["total_tokens"] == total
    assert approx(r["est_cost"], total / 1000 * 0.005)
    assert approx(r["per_trace_avg"], total / len(TRACES))


def test_error_rates():
    m = _load()
    r = m.error_report(TRACES)
    assert approx(r["timeout_rate"], 2 / 12), r  # t03, t06
    assert approx(r["retry_rate"], 3 / 12), r     # t02 (ms_retry), t04, t09
    assert r["worst"] == "t06", r                 # 4242ms


def test_slo_check_collects_all_reasons():
    m = _load()
    v = m.slo_check(TRACES, p95_ms=2500, timeout_max=0.10)
    assert v["meets"] is False
    assert len(v["reasons"]) == 2, v["reasons"]  # p95 AND timeout rate
    ok = m.slo_check(TRACES[:1] + TRACES[6:8], p95_ms=2500, timeout_max=0.25)
    assert ok["meets"] is True and ok["reasons"] == []


def test_slo_check_passes_with_generous_bar():
    m = _load()
    v = m.slo_check(TRACES, p95_ms=5000, timeout_max=0.5)
    assert v["meets"] is True, v["reasons"]


def run_all():
    tests = [(n, f) for n, f in sorted(globals().items())
             if n.startswith("test_") and callable(f)]
    passed = 0
    for name, fn in tests:
        try:
            fn()
            print(f"  PASS {name}")
            passed += 1
        except NotImplementedError:
            print(f"  TODO {name} (starter not implemented)")
        except Exception as e:
            print(f"  FAIL {name}: {e}")
    print(f"{passed}/{len(tests)} passed")
    return passed == len(tests)


if __name__ == "__main__":
    sys.exit(0 if run_all() else 1)
