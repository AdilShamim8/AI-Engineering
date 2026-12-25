"""Lab 11 starter — decoding strategies as probability policies.

Run tests:  python3 labs/run_tests.py sampling-strategies
"""
import math


def softmax(logits):
    """Stable row softmax. Returns a probability list summing to 1."""
    raise NotImplementedError


def temperature(logits, t):
    """Softmax of logits / t. Raise ValueError if t <= 0."""
    raise NotImplementedError


def top_k(logits, k, t=1.0):
    """Softmax restricted to the k highest logits (zeros elsewhere).

    Output aligns with the ORIGINAL order. k=1 == greedy probabilities.
    k < 1 -> ValueError. k > n -> no truncation.
    """
    raise NotImplementedError


def top_p(logits, p, t=1.0):
    """Nucleus: keep the smallest descending-probability prefix with
    cumulative probability >= p; zero the rest; renormalize."""
    raise NotImplementedError


def min_p(logits, min_ratio, t=1.0):
    """Keep tokens with prob >= min_ratio * p_max; zero others; renormalize."""
    raise NotImplementedError


def sample(probs, rng):
    """Draw an index from `probs` using rng.random(). Deterministic given
    the injected rng."""
    raise NotImplementedError
