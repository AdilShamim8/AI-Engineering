"""Lab 3 tests — demonstrate the leak, then prove the fixes contain it."""
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)

from fixture import make_rows  # noqa: E402


def _load():
    if os.path.exists(os.path.join(HERE, "solution.py")):
        import solution
        return solution
    import starter
    return starter


def test_grouped_split_never_slices_groups():
    m = _load()
    rows = make_rows(n_users=30, tickets_per_user=10)
    test, train = m.split_grouped(rows, "user", test_frac=0.3)
    assert test and train
    test_users = {r["user"] for r in test}
    train_users = {r["user"] for r in train}
    assert not (test_users & train_users), "a user appears in both sides: group leak"


def test_time_split_uses_future_as_test():
    m = _load()
    rows = make_rows()
    test, train = m.split_by_time(rows, "day")
    assert max(r["day"] for r in train) < min(r["day"] for r in test), \
        "temporal split must test only on the future"


def test_time_travel_audit_finds_planted_leaks():
    m = _load()
    row = dict(feature=1.2, safe_feature=0.6, days_open=4.0, label=1)
    decision_time = 100
    available_at = dict(feature=200, safe_feature=50, days_open=999)  # day 999 = post-decision
    leaks = m.find_leaky_feature(row, decision_time, available_at)
    assert set(leaks) == {"feature", "days_open"}, leaks
    assert "safe_feature" not in leaks


def test_the_leak_demo_group_split_drops_accuracy():
    """The pedagogical core: on THIS fixture the leak inflates random-split
    accuracy vs group split. Thresholds are loose — the direction is the lesson."""
    m = _load()
    rows = make_rows()
    test_r, train_r = m.split_random(rows, 0.3, 42)

    def acc(test_rows, train_rows):
        vals = sorted(r["feature"] for r in train_rows)
        n = len(vals)
        med = vals[n // 2] if n % 2 else (vals[n // 2 - 1] + vals[n // 2]) / 2
        return sum(1 for r in test_rows if (r["feature"] > med) == (r["label"] == 1)) / len(test_rows)

    leaky_acc = acc(test_r, train_r)
    test_g, train_g = m.split_grouped(rows, "user", 0.3, 42)
    honest_acc = acc(test_g, train_g)
    # With users sliced across sides, user memorization inflates accuracy.
    assert leaky_acc > honest_acc, (
        f"expected leaky {leaky_acc:.3f} > honest {honest_acc:.3f} on this fixture")
    # And the honest number is the one that predicts production behavior.
    assert honest_acc < 0.95, "group-split accuracy on a weak signal should not be near-perfect"


def test_median_fit_on_train_only():
    m = _load()
    rows = make_rows()
    acc, med = m.eval_with_pipeline(rows, 0.3, 42)
    # train-side median must come from the TRAIN side of the same seed's split
    test_r, train_r = m.split_random(rows, 0.3, 42)
    vals = sorted(r["feature"] for r in train_r)
    n = len(vals)
    expected_med = vals[n // 2] if n % 2 else (vals[n // 2 - 1] + vals[n // 2]) / 2
    assert abs(med - expected_med) < 1e-12, "median must be fit on train rows only"
    assert 0.0 <= acc <= 1.0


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
