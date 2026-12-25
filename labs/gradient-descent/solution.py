"""Lab 10 reference solution — gradient descent on linear regression."""


def make_points():
    pts = []
    for i in range(20):
        x = float(i)
        y = 2.0 * x + 5.0 + ((i % 7) - 3) * 0.1
        pts.append((x, y))
    return pts


def loss(w, b, points):
    n = len(points)
    return sum((w * x + b - y) ** 2 for x, y in points) / n


def gradients(w, b, points):
    n = len(points)
    dw = sum(2.0 * (w * x + b - y) * x for x, y in points) / n
    db = sum(2.0 * (w * x + b - y) for x, y in points) / n
    return dw, db


def train(points, lr, epochs):
    w, b = 0.0, 0.0
    history = [loss(w, b, points)]
    for _ in range(epochs):
        dw, db = gradients(w, b, points)
        w -= lr * dw
        b -= lr * db
        history.append(loss(w, b, points))
    return w, b, history


def converged(history, tol):
    if len(history) < 2:
        return False
    return (history[-2] - history[-1]) < tol
