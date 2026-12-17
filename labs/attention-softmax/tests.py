"""Lab 1 tests — run via labs/run_tests.py, or directly."""
import math
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)


def _load():
    """Load solution if present, else starter (tests against starter will fail
    with NotImplementedError, which is the intended learner experience)."""
    if os.path.exists(os.path.join(HERE, "solution.py")):
        import solution
        return solution
    import starter
    return starter


def approx(a, b, tol=1e-9):
    return abs(a - b) <= tol


def rows_approx(a, b, tol=1e-9):
    return len(a) == len(b) and all(
        len(ra) == len(rb) and all(approx(x, y, tol) for x, y in zip(ra, rb))
        for ra, rb in zip(a, b))


def test_softmax_sums_to_one():
    m = _load()
    out = m.softmax([[1.0, 2.0, 3.0], [0.0, 0.0, 0.0]])
    for row in out:
        assert approx(sum(row), 1.0), "rows must sum to 1"
    assert all(approx(x, 1 / 3, 1e-9) for x in out[1]), "uniform row -> uniform"


def test_softmax_stability_large_inputs():
    m = _load()
    out = m.softmax([[1000.0, 1001.0]])
    assert not any(math.isnan(x) or math.isinf(x) for x in out[0]), "overflowed"
    assert approx(sum(out[0]), 1.0)
    # the ratio should match softmax([0, 1]) = [1/(1+e), e/(1+e)]
    e = math.e
    assert approx(out[0][0], 1 / (1 + e), 1e-9), "stability must not change the math"


def test_softmax_shift_invariance():
    m = _load()
    a = m.softmax([[1.0, 2.0, 3.0]])
    b = m.softmax([[101.0, 102.0, 103.0]])  # same row + 100
    assert rows_approx(a, b, 1e-9), "softmax must be invariant to row shifts"


def test_attention_worked_example():
    m = _load()
    Q = [[1, 0], [0, 1]]
    K = [[1, 0], [0, 2]]
    V = [[1, 2], [3, 4]]
    out = m.scaled_dot_product_attention(Q, K, V)
    expected = [[1.6605, 2.6605], [2.6089, 3.6089]]  # hand-verified (see README)
    assert rows_approx(out, expected, 5e-3), f"got {out}"


def test_causal_mask_shape_and_semantics():
    m = _load()
    mask = m.causal_mask(3)
    assert mask == [[True, False, False],
                    [True, True, False],
                    [True, True, True]], "j <= i everywhere"


def test_masked_attention_attends_only_to_prefix():
    m = _load()
    Q = [[1, 0], [0, 1]]
    K = [[1, 0], [0, 2]]
    V = [[1, 2], [3, 4]]
    mask = m.causal_mask(2)
    out = m.scaled_dot_product_attention(Q, K, V, mask=mask)
    # Row 0 may only attend to token 0 -> output is exactly V[0]
    assert rows_approx([out[0]], [[1, 2]], 1e-9), f"row0 leaked future: {out[0]}"
    # Row 1 attends to both -> same as unmasked row 1
    unmasked = m.scaled_dot_product_attention(Q, K, V)
    assert rows_approx([out[1]], [unmasked[1]], 1e-12)


def test_mask_order_not_renormalized_wrongly():
    """A post-softmax mask would zero weights then renormalize incorrectly:
    the classic bug. Assert prefix-only attention instead."""
    m = _load()
    Q = [[0, 1], [0, 1]]
    K = [[1, 0], [0, 1]]
    V = [[1, 0], [0, 1]]
    mask = [[True, False], [True, True]]
    out = m.scaled_dot_product_attention(Q, K, V, mask=mask)
    # row 0: attends only token 0 (weight 1) -> V[0]
    assert rows_approx([out[0]], [[1, 0]], 1e-9)


def test_shape_mismatch_raises():
    m = _load()
    Q = [[1, 2, 3]]           # d_k = 3
    K = [[1, 2]]               # d_k = 2 -- mismatch
    V = [[1, 2]]
    try:
        m.scaled_dot_product_attention(Q, K, V)
        raise AssertionError("expected ValueError for mismatched dims")
    except ValueError:
        pass


def run_all():
    tests = [(name, fn) for name, fn in sorted(globals().items())
             if name.startswith("test_") and callable(fn)]
    passed = 0
    for name, fn in tests:
        try:
            fn()
            print(f"  PASS {name}")
            passed += 1
        except NotImplementedError:
            print(f"  TODO {name} (starter not implemented)")
        except (AssertionError, Exception) as e:
            print(f"  FAIL {name}: {e}")
    print(f"{passed}/{len(tests)} passed")
    return passed == len(tests)


if __name__ == "__main__":
    sys.exit(0 if run_all() else 1)
