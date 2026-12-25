"""Lab 11 tests — decoding strategies on pinned logits.

Fixture: LOGITS = [2.0, 1.0, 0.5, -1.0, -3.0]
softmax at t=1 (hand-computed, independently verified):
  exp(x - 2.0) = [1.0, 0.367879, 0.223130, 0.0497871, 0.00673795]
  normalized:  [0.606968, 0.223291, 0.135433, 0.030219, 0.0040900] (sums to 1)
  cumulative:   [0.606968, 0.830258, 0.965691, 0.995910, 1.000000]
"""
import math
import os
import random
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)

LOGITS = [2.0, 1.0, 0.5, -1.0, -3.0]


def _load():
    if os.path.exists(os.path.join(HERE, "solution.py")):
        import solution
        return solution
    import starter
    return starter


def approx(a, b, tol=1e-9):
    return abs(a - b) <= tol


def dists_equal(a, b, tol=1e-9):
    return len(a) == len(b) and all(approx(x, y, tol) for x, y in zip(a, b))


def sums_to_one(p):
    return approx(sum(p), 1.0, 1e-9)


def test_softmax_fixture_hand_computed():
    m = _load()
    p = m.softmax(LOGITS)
    expected = [0.606968, 0.223291, 0.135433, 0.030219, 0.004090]
    assert dists_equal(p, expected, 1e-5), p
    assert sums_to_one(p)


def test_temperature_extremes():
    m = _load()
    cold = m.temperature(LOGITS, 0.01)
    assert approx(cold[0], 1.0, 1e-6) and all(x < 1e-6 for x in cold[1:]), cold
    hot = m.temperature(LOGITS, 1e6)
    assert all(approx(x, 0.2, 1e-3) for x in hot), hot  # near-uniform
    mid = m.temperature(LOGITS, 2.0)
    assert sums_to_one(mid) and mid[0] < 0.615720, "t>1 must flatten the peak"


def test_temperature_validation():
    m = _load()
    for bad in (0, -0.5):
        try:
            m.temperature(LOGITS, bad)
            raise AssertionError(f"t={bad} must raise ValueError")
        except ValueError:
            pass


def test_top_k_keeps_k_and_renormalizes():
    m = _load()
    p = m.top_k(LOGITS, 2)
    assert sums_to_one(p)
    assert p[2] == 0.0 and p[3] == 0.0 and p[4] == 0.0, p
    ratio = p[0] / p[1]
    base = m.softmax(LOGITS)
    assert approx(ratio, base[0] / base[1], 1e-9), \
        "renormalization must preserve kept-token ratios"


def test_top_k_edge_cases():
    m = _load()
    greedy = m.top_k(LOGITS, 1)
    assert approx(greedy[0], 1.0), greedy  # greedy == argmax one-hot
    try:
        m.top_k(LOGITS, 0)
        raise AssertionError("k=0 must raise ValueError")
    except ValueError:
        pass
    full = m.top_k(LOGITS, 99)
    assert dists_equal(full, m.softmax(LOGITS)), "k>n == no truncation"


def test_top_p_boundary_inclusive():
    m = _load()
    # softmax = [0.606968, 0.223291, 0.135433, ...]; cum(0)=0.606968 < 0.70,
    # cum(1)=0.830258 >= 0.70 -> the boundary-crosser is token 1; kept {0,1}
    p70 = m.top_p(LOGITS, 0.70)
    assert p70[1] > 0.0, f"boundary-crossing token must be KEPT (>= p): {p70}"
    assert p70[2] == 0.0 and p70[3] == 0.0 and p70[4] == 0.0, p70
    assert sums_to_one(p70)
    # p=0.61 < cum(0)=0.606968? No: 0.61 > 0.606968 -> keeps {0, 1} as well;
    # p=0.60 < cum(0) -> keeps exactly {0}
    p60 = m.top_p(LOGITS, 0.60)
    assert p60[0] > 0.0 and p60[1] == 0.0, p60


def test_min_p_relative_cutoff():
    m = _load()
    base = m.softmax(LOGITS)
    p = m.min_p(LOGITS, 0.1)  # cutoff = 0.1 * 0.61572 = 0.061572
    assert p[3] == 0.0 and p[4] == 0.0, p  # 0.0307, 0.0041 < cutoff: dropped
    assert p[0] > 0 and p[1] > 0 and p[2] > 0, p  # all above cutoff: kept
    assert sums_to_one(p)
    # min_ratio=1.0 -> only the argmax survives
    only = m.min_p(LOGITS, 1.0)
    assert approx(only[0], 1.0), only


def test_top_p_adapts_top_k_does_not():
    """The interview point, demonstrated: same p, different kept-set sizes
    on flat vs confident distributions."""
    m = _load()
    flat = [0.0, 0.0, 0.0, 0.0]
    confident = [10.0, 0.0, 0.0, 0.0]
    p_flat = m.top_p(flat, 0.75)
    p_conf = m.top_p(confident, 0.75)
    kept_flat = sum(1 for x in p_flat if x > 0)
    kept_conf = sum(1 for x in p_conf if x > 0)
    assert kept_flat >= 3, f"flat distribution keeps most tokens: {p_flat}"
    assert kept_conf == 1, f"confident distribution keeps only the top: {p_conf}"


def test_sample_deterministic_and_valid():
    m = _load()
    probs = m.softmax(LOGITS)
    rng = random.Random(42)
    draws = [m.sample(probs, rng) for _ in range(500)]
    assert all(0 <= d < len(probs) for d in draws)
    # determinism: same seed -> identical sequence
    rng2 = random.Random(42)
    assert draws == [m.sample(probs, rng2) for _ in range(500)]
    # frequency sanity: empirical order matches the distribution's order
    counts = {i: draws.count(i) for i in range(len(probs))}
    assert counts[0] > counts[1] > counts[2] > counts[4], \
        f"sampling must respect the distribution: {counts}"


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
