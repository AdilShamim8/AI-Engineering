"""Lab 1 starter — implement the three functions below.

Run tests:  python3 labs/run_tests.py attention-softmax
Reference:  solution.py in this directory (read it only after your own attempt).
"""
import math


def softmax(rows):
    """Row-wise numerically stable softmax.

    Args:
        rows: list of rows, each a list of floats.

    Returns:
        New list of rows of the same shape; each row sums to 1.0.
        Must not overflow for large inputs (e.g. [1000.0, 1001.0]).

    TODO(learner): implement. Subtract each row's max before exp.
    """
    raise NotImplementedError("implement softmax")


def scaled_dot_product_attention(Q, K, V, mask=None):
    """One attention head:  softmax(QK^T / sqrt(d_k)) @ V.

    Args:
        Q: (T, d_k), K: (S, d_k), V: (S, d_v)  -- list-of-lists.
        mask: optional (T, S) of bools; True = attention allowed.
              Apply BEFORE softmax by setting disallowed scores to -inf.

    Returns:
        (T, d_v) list-of-lists.

    Raises:
        ValueError: if Q's inner dim != K's inner dim, or mask shape mismatches.
    """
    raise NotImplementedError("implement scaled_dot_product_attention")


def causal_mask(n):
    """(n, n) boolean mask: True where column j <= row i."""
    raise NotImplementedError("implement causal_mask")
