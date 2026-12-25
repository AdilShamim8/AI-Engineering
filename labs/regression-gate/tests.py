"""Lab 18 tests — the regression gate: weighted scoring, verdicts, rendering."""
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)

from starter import GOLDEN  # noqa: E402


def _load():
    if os.path.exists(os.path.join(HERE, "solution.py")):
        import solution
        return solution
    import starter
    return starter


def approx(a, b, tol=1e-9):
    return abs(a - b) <= tol


def test_weighted_scores():
    m = _load()
    wp, total = m.score_run(GOLDEN, 3)
    # old: 10 core (8+2broken? no: old has 10 core pass, 8 secondary pass,
    # 2 secondary fail) -> 10*2 + 8*1 = 28 of total 10*2+10*1=30
    assert (wp, total) == (28, 30), (wp, total)
    wp2, total2 = m.score_run(GOLDEN, 4)
    # new: 8 core pass, 8 secondary pass + 2 secondary fixed = 16+18=... :
    # 8*2 + 10*1 = 26 of 30
    assert (wp2, total2) == (26, 30), (wp2, total2)


def test_rates_and_counts():
    m = _load()
    r = m.regression_report(GOLDEN)
    assert approx(r["old_rate"], 28 / 30), r["old_rate"]
    assert approx(r["new_rate"], 26 / 30), r["new_rate"]
    assert r["regressions"] == [("q009", 2), ("q010", 2)]
    assert r["fixes"] == [("q019", 1), ("q020", 1)]
    assert r["core_regressions"] == [("q009", 2), ("q010", 2)]


def test_gate_blocks_core_regressions():
    """The headline case: unweighted, the change is neutral (2 fixes vs
    2 regressions); weighted, it LOSES 4 points and breaks 2 core cases.
    The gate must block."""
    m = _load()
    v = m.gate_verdict(GOLDEN)
    assert v["merges"] is False, v
    assert any("core" in r for r in v["reasons"]), v["reasons"]


def test_gate_allows_clean_improvement():
    m = _load()
    improved = [("q001", 2, True, True)] * 8 + \
               [("q009", 2, True, True), ("q010", 2, True, True)] + \
               [("q011", 1, False, True), ("q012", 1, False, True)] + \
               [("q013", 1, True, True)] * 7
    v = m.gate_verdict(improved)
    assert v["merges"] is True and v["reasons"] == [], v["reasons"]


def test_gate_min_rate_delta_rule():
    m = _load()
    tiny_gain = [("q001", 2, True, True), ("q002", 1, False, True)]
    v = m.gate_verdict(tiny_gain, min_rate_delta=0.5)
    assert v["merges"] is False
    assert any("delta" in r for r in v["reasons"]), v["reasons"]


def test_gate_any_regression_cap():
    m = _load()
    cap = m.gate_verdict(GOLDEN, max_core_regressions=2, max_any_regressions=1)
    assert cap["merges"] is False, "2 regressions > cap 1"
    assert any("total regressions" in r for r in cap["reasons"]), cap["reasons"]


def test_render_deterministic_exact():
    m = _load()
    r = m.regression_report(GOLDEN)
    out = m.render_report(r)
    expected = ("REG q009 (w2)\nREG q010 (w2)\nFIX q019 (w1)\nFIX q020 (w1)\n"
                "old 0.933 | new 0.867\nCORE REGRESSIONS: 2")
    assert out == expected, f"got:\n{out}"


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
