"""Lab 11 reference solution — decoding strategies."""
import math


def softmax(logits):
    m = max(logits)
    exps = [math.exp(x - m) for x in logits]
    s = sum(exps)
    return [e / s for e in exps]


def temperature(logits, t):
    if t <= 0:
        raise ValueError("temperature must be > 0")
    return softmax([x / t for x in logits])


def _renorm(probs):
    s = sum(probs)
    return [p / s for p in probs]


def top_k(logits, k, t=1.0):
    if k < 1:
        raise ValueError("k must be >= 1")
    probs = temperature(logits, t)
    if k >= len(probs):
        return probs
    # indices of the k highest logits, thresholded by the k-th value
    order = sorted(range(len(probs)), key=lambda i: -probs[i])
    keep = set(order[:k])
    masked = [p if i in keep else 0.0 for i, p in enumerate(probs)]
    return _renorm(masked)


def top_p(logits, p, t=1.0):
    probs = temperature(logits, t)
    order = sorted(range(len(probs)), key=lambda i: -probs[i])
    kept, cum = set(), 0.0
    for i in order:
        kept.add(i)
        cum += probs[i]
        if cum >= p:
            break
    masked = [pr if i in kept else 0.0 for i, pr in enumerate(probs)]
    return _renorm(masked)


def min_p(logits, min_ratio, t=1.0):
    probs = temperature(logits, t)
    p_max = max(probs)
    keep = [p if p >= min_ratio * p_max else 0.0 for p in probs]
    return _renorm(keep)


def sample(probs, rng):
    r = rng.random()
    cum = 0.0
    for i, p in enumerate(probs):
        cum += p
        if r < cum:
            return i
    return len(probs) - 1
