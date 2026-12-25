"""Lab 17 tests — judge calibration: confusion, TPR/TNR, ship decision, CI."""
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)

from starter import FIXTURE  # noqa: E402


def _load():
    if os.path.exists(os.path.join(HERE, "solution.py")):
        import solution
        return solution
    import starter
    return starter


def approx(a, b, tol=1e-9):
    return abs(a - b) <= tol


def test_confusion_counts_hand_verified():
    m = _load()
    cm = m.confusion_pairs(FIXTURE)
    # hand-count from the fixture: 12 TP, 3 FN, 7 FP, 15 TN (37 pairs)
    assert cm == dict(tp=12, fp=7, fn=3, tn=15), cm
    assert sum(cm.values()) == len(FIXTURE)


def test_tpr_tnr_values():
    m = _load()
    cm = m.confusion_pairs(FIXTURE)
    t = m.tpr(**cm)
    n = m.tnr(**cm)
    assert approx(t, 12 / 15), t      # caught 12 of 15 real failures
    assert approx(n, 15 / 22), n      # passed 15 of 22 real passes


def test_undefined_rates_return_none_not_zero():
    m = _load()
    # no real failures: tpr is UNDEFINED (not 0.0 — 0.0 would silently
    # read as "caught nothing" when there was nothing to catch)
    assert m.tpr(0, 2, 0, 10) is None
    assert m.tnr(3, 0, 2, 0) is None


def test_ship_decision_fixture():
    m = _load()
    v = m.calibration_verdict(FIXTURE)
    # tpr = 0.80 >= 0.75, tnr = 0.6818 < 0.75 -> does NOT ship, reason named
    assert v["ships"] is False, v
    assert any("tnr" in r for r in v["reasons"]), v["reasons"]
    assert not any("tpr" in r for r in v["reasons"]), \
        "tpr meets the bar; only tnr may be flagged"


def test_ship_decision_perfect_judge():
    m = _load()
    perfect = [(True, True)] * 10 + [(False, False)] * 10
    v = m.calibration_verdict(perfect)
    assert v["ships"] is True and v["reasons"] == [], v


def test_ship_decision_lazy_judge():
    """The never-flags judge: tpr=0 catches nothing — the '100% pass rate'
    pathology the evals methodology warns about."""
    m = _load()
    lazy = [(False, True)] * 5 + [(False, False)] * 15
    v = m.calibration_verdict(lazy)
    assert v["ships"] is False
    assert any("tpr" in r for r in v["reasons"]), v


def test_undefined_never_ships():
    m = _load()
    v = m.calibration_verdict([(True, False)] * 5 + [(False, False)] * 5)
    assert v["ships"] is False
    assert any("undefined" in r for r in v["reasons"]), v


def test_bootstrap_ci_deterministic_and_sane():
    m = _load()
    lo, hi = m.bootstrap_ci(FIXTURE, "tpr", n_boot=400, seed=42)
    lo2, hi2 = m.bootstrap_ci(FIXTURE, "tpr", n_boot=400, seed=42)
    assert (lo, hi) == (lo2, hi2), "bootstrap must be seed-deterministic"
    assert lo <= 12 / 15 <= hi, (lo, hi)  # CI brackets the point estimate
    lo3, hi3 = m.bootstrap_ci(FIXTURE, "tpr", n_boot=400, seed=7)
    assert (lo, hi) != (lo3, hi3), "different seed moves the resamples"
    # a wider n shrinks nothing structurally, but a degenerate all-one-class
    # draw must skip, not crash:
    lo4, hi4 = m.bootstrap_ci([(True, True)] * 4, "tnr", n_boot=10, seed=1)
    assert lo4 is None and hi4 is None, "all-failure pairs: tnr undefined"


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
