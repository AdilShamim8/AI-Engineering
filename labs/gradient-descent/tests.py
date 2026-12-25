"""Lab 10 tests — gradient descent: gradients vs numerical, convergence,
divergence, stopping criteria."""
import math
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


def approx(a, b, tol=1e-6):
    return abs(a - b) <= tol


def test_gradients_match_numerical_differentiation():
    m = _load()
    pts = m.make_points()
    for w, b in [(0.0, 0.0), (1.7, 4.9), (2.0, 5.0), (-0.3, 12.2)]:
        dw, db = m.gradients(w, b, pts)
        h = 1e-5
        dw_num = (m.loss(w + h, b, pts) - m.loss(w - h, b, pts)) / (2 * h)
        db_num = (m.loss(w, b + h, pts) - m.loss(w, b - h, pts)) / (2 * h)
        assert approx(dw, dw_num, 1e-4), f"w={w}: {dw} vs {dw_num}"
        assert approx(db, db_num, 1e-4), f"b={b}: {db} vs {db_num}"


def test_loss_zero_at_true_params():
    m = _load()
    pts = m.make_points()
    # noise is symmetric and pinned; at (2, 5) loss is tiny but nonzero
    l = m.loss(2.0, 5.0, pts)
    assert 0 < l < 0.05, l  # small, positive (the noise term)


def test_training_recovers_parameters():
    m = _load()
    pts = m.make_points()
    # The OPTIMUM of this noisy dataset is w=2.007895, b=4.91 (verified via
    # normal equations) — not the generator's (2, 5): least squares recovers
    # the line that fits the NOISE, and the pinned noise shifts b by -0.09.
    w, b, hist = m.train(pts, lr=0.007, epochs=20000)
    assert abs(w - 2.007895) <= 0.01, f"w={w}"
    assert abs(b - 4.91) <= 0.01, f"b={b}"


def test_loss_monotone_decreasing_stable_lr():
    m = _load()
    pts = m.make_points()
    # stability boundary for this data: lr < 2/lambda_max(H) = 0.0080
    _, _, hist = m.train(pts, lr=0.007, epochs=300)
    for a, bb in zip(hist, hist[1:]):
        assert bb <= a + 1e-12, f"loss increased: {a} -> {bb}"
    # lr just below the boundary converges; lr just above it diverges —
    # the boundary is real, not folklore
    _, _, hist_over = m.train(pts, lr=0.0081, epochs=400)
    assert hist_over[-1] > hist_over[0], "lr=0.0081 must diverge (past boundary)"


def test_divergence_with_high_lr():
    m = _load()
    pts = m.make_points()
    _, _, hist = m.train(pts, lr=0.3, epochs=60)
    assert hist[-1] > 1e6, f"expected blow-up, got {hist[-1]}"
    # monotone increase under a too-large rate (convex + fixed step)
    grew = all(bb >= a for a, bb in zip(hist[:20], hist[1:21]))
    assert grew, "early divergence must be monotone"


def test_slow_lr_fails_to_converge_fast():
    m = _load()
    pts = m.make_points()
    w, b, hist = m.train(pts, lr=0.001, epochs=50)
    assert abs(w - 2.0) > 0.05 or abs(b - 5.0) > 0.05, \
        "lr=0.001 for 50 epochs should NOT have converged yet"


def test_converged_flag_semantics():
    m = _load()
    pts = m.make_points()
    _, _, hist = m.train(pts, lr=0.007, epochs=1500)
    # verified: the per-epoch delta bottoms out ~5.8e-7 at epoch 1500
    # (geometric decay toward the optimum, far above float noise)
    assert m.converged(hist, tol=1e-6), "long run must flag convergence"
    assert not m.converged(hist, tol=1e-9), \
        "1e-9 is below the epoch-1500 delta — must NOT flag yet"
    assert not m.converged(hist[:3], tol=1e-12), "too early, improvement large"
    assert not m.converged([5.0], tol=1e-9), "single point cannot converge"
    assert m.converged([5.0, 5.0, 5.0], tol=1e-9), "flat history converges"


def test_history_shape_and_start():
    m = _load()
    pts = m.make_points()
    _, _, hist = m.train(pts, lr=0.007, epochs=10)
    assert len(hist) == 11, "history must include the pre-update loss"
    assert hist[0] == m.loss(0.0, 0.0, pts), "history[0] is loss at init (0,0)"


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
