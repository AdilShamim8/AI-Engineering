"""Lab 2 tests — metrics from scratch, verified against sklearn when available,
with hand-computed fallbacks that keep the lab dependency-free."""
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)


def _load():
    if os.path.exists(os.path.join(HERE, "solution.py")):
        import solution
        return solution
    import starter
    return starter


def approx(a, b, tol=1e-9):
    return abs(a - b) <= tol


def test_confusion_matrix_from_deep_dive_example():
    m = _load()
    y_true = [1] * 100 + [0] * 400          # 100 urgent, 400 normal
    # TP=60, FN=40, FP=30, TN=370 (the deep-dive 6 matrix)
    y_pred = ([1] * 60 + [0] * 40) + ([1] * 30 + [0] * 370)
    cm = m.confusion_matrix(y_true, y_pred, positive=1)
    assert cm == dict(tp=60, fp=30, fn=40, tn=370), cm


def test_metrics_hand_computed():
    m = _load()
    p, r, f = m.precision(60, 30, 40, 370), m.recall(60, 30, 40, 370), m.f1(60, 30, 40, 370)
    assert approx(p, 60 / 90), p
    assert approx(r, 60 / 100), r
    assert approx(f, 2 * p * r / (p + r)), f
    assert approx(f, 0.6316, 1e-4), f  # 0.632 to 3dp, as quoted in deep-dive 6


def test_f1_harmonic_not_arithmetic():
    m = _load()
    # P=0.9, R=0.1: arithmetic mean 0.5, harmonic must be ~0.18
    p, r = 0.9, 0.1
    f = m.f1(90, 10, 810, 90)  # a matrix realizing P=.9, R=.1
    assert approx(m.precision(90, 10, 810, 90), p, 1e-9)
    assert approx(m.recall(90, 10, 810, 90), r, 1e-9)
    assert f < 0.20, f"harmonic mean must collapse: got {f}"


def test_zero_denominator_behaviors():
    m = _load()
    # predict nothing positive: precision denom 0 -> 0.0, recall denom tp+fn>0
    assert m.precision(0, 0, 5, 10) == 0.0
    # no positives at all: recall denom 0 -> 0.0; f1 must not crash
    assert m.recall(0, 0, 0, 10) == 0.0
    assert m.f1(0, 0, 0, 10) == 0.0


def test_against_sklearn_if_available():
    try:
        from sklearn.metrics import precision_score, recall_score, f1_score
    except ImportError:
        return  # dependency-free fallback: hand checks above cover this case
    m = _load()
    y_true = [1] * 100 + [0] * 400
    y_pred = ([1] * 60 + [0] * 40) + ([1] * 30 + [0] * 370)
    p, r, f = m.precision(60, 30, 40, 370), m.recall(60, 30, 40, 370), m.f1(60, 30, 40, 370)
    assert approx(p, precision_score(y_true, y_pred))
    assert approx(r, recall_score(y_true, y_pred))
    assert approx(f, f1_score(y_true, y_pred))


def test_recall_at_k_retrieval():
    m = _load()
    ranked = ["a", "b", "c", "d", "e"]
    gold = {"b", "d"}
    assert approx(m.recall_at_k(ranked, gold, 5), 1.0)
    assert approx(m.recall_at_k(ranked, gold, 2), 0.5)   # only b in top-2
    assert approx(m.recall_at_k(ranked, gold, 4), 1.0)  # b and d both in top-4
    assert m.recall_at_k(ranked, gold, 0) == 0.0


def test_precision_at_k_retrieval():
    m = _load()
    ranked = ["a", "b", "c", "d", "e"]
    gold = {"b", "d"}
    assert approx(m.precision_at_k(ranked, gold, 2), 0.5)   # b hit, a miss
    assert approx(m.precision_at_k(ranked, gold, 4), 0.5)     # b,d hit; a,c miss
    assert m.precision_at_k(ranked, gold, 0) == 0.0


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
