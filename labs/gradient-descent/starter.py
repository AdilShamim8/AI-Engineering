"""Lab 10 starter — gradient descent on linear regression, from scratch.

Run tests:  python3 labs/run_tests.py gradient-descent
"""


def make_points():
    """Deterministic fixture: true line y = 2x + 5, small pinned noise."""
    pts = []
    for i in range(20):
        x = float(i)
        y = 2.0 * x + 5.0 + ((i % 7) - 3) * 0.1
        pts.append((x, y))
    return pts


def loss(w, b, points):
    """Mean squared error: (1/n) * sum (w*x + b - y)^2."""
    raise NotImplementedError


def gradients(w, b, points):
    """Partial derivatives of MSE.

    dw = (2/n) * sum( (w*x_i + b - y_i) * x_i )
    db = (2/n) * sum( (w*x_i + b - y_i) )
    Return (dw, db).
    """
    raise NotImplementedError


def train(points, lr, epochs):
    """Run gradient descent. Return (w, b, history) where history is the
    list of loss values, one per epoch, starting BEFORE the first update."""
    raise NotImplementedError


def converged(history, tol):
    """True when the most recent improvement (history[-2] - history[-1])
    exists and is below tol."""
    raise NotImplementedError
