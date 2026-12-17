"""Lab 8 tests — classification judgment, taxonomy, counting, saturation."""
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


def test_obvious_failures_catch():
    m = _load()
    for tid, expected in [(3, "unsupported_answer"),
                          (4, "unsupported_answer"),
                          (6, "unsupported_answer")]:
        t = next(t for t in TRACES if t["id"] == tid)
        cat, reason = m.classify_trace(t)
        assert cat == expected, f"id {tid}: got {cat} ({reason})"
        assert isinstance(reason, str) and len(reason) > 10, "reason must be a sentence"


def test_drift_vs_unsupported_distinction():
    m = _load()
    t = next(t for t in TRACES if t["id"] == 2)
    cat, _ = m.classify_trace(t)
    assert cat == "minor_factual_drift", \
        "id 2 is the drift case: right shape, changed detail — not unsupported"


def test_ok_traces_recognized():
    m = _load()
    ok_ids = [5, 7]
    for tid in ok_ids:
        t = next(t for t in TRACES if t["id"] == tid)
        cat, _ = m.classify_trace(t)
        assert cat == "ok", f"id {tid} should classify ok, got {cat}"


def test_judgment_call_id1_documented():
    m = _load()
    t = next(t for t in TRACES if t["id"] == 1)
    cat, reason = m.classify_trace(t)
    assert cat in ("ok", "minor_factual_drift"), \
        f"id 1 is a judgment call between ok and drift, not {cat}"
    # whichever call is made, the reason must justify it
    assert len(reason) > 15


def test_taxonomy_covers_every_trace():
    m = _load()
    tax = m.build_taxonomy(TRACES)
    counted = sorted(i for ids in tax.values() for i in ids)
    assert counted == [t["id"] for t in TRACES], "every trace classified exactly once"
    for cat in tax:
        assert cat in ("ok", "unsupported_answer", "minor_factual_drift"), cat


def test_count_by_category_sorted():
    m = _load()
    tax = m.build_taxonomy(TRACES)
    counts = m.count_by_category(tax)
    # 3 unsupported, 2 ok (ids 5,7) or 3 ok (if id1 judged ok) — sorted desc:
    items = list(counts.items())
    for a, b in zip(items, items[1:]):
        assert b[1] <= a[1], f"counts must be descending: {counts}"
        if b[1] == a[1]:
            assert a[0] < b[0], f"ties alphabetical: {counts}"


def test_saturation_semantics():
    m = _load()
    tax = m.build_taxonomy(TRACES)
    # With per_pass=5: the first 5 ids of the id-order are batch 1. The
    # reference solution classifies both failure types within ids 1-4, so a
    # 5-trace first batch already saw every category -> saturated.
    assert m.saturation_check(tax, per_pass=5) is True
    # With per_pass=1: only id 1 (an 'ok'-adjacent judgment call) is the first
    # batch; the failure categories first appear later -> not saturated.
    assert m.saturation_check(tax, per_pass=1) is False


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
