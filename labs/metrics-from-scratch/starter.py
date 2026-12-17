"""Lab 2 starter — classification metrics from a confusion matrix, from scratch."""
import math


def confusion_matrix(y_true, y_pred, positive=1):
    """Return dict(tp=, fp=, fn=, tn=). `positive` labels the class of interest."""
    raise NotImplementedError


def precision(tp, fp, fn, tn):
    """Of everything predicted positive, the fraction actually positive.
    Define the zero-denominator behavior explicitly: return 0.0."""
    raise NotImplementedError


def recall(tp, fp, fn, tn):
    """Of everything actually positive, the fraction caught. Zero-denominator -> 0.0."""
    raise NotImplementedError


def f1(tp, fp, fn, tn):
    """Harmonic mean of precision and recall. Zero P and R -> 0.0 (not a crash)."""
    raise NotImplementedError


def recall_at_k(ranked, k):
    """Fraction of gold items present in the first k of `ranked`.

    Args:
        ranked: list of item ids in retrieval order (best first).
        k: the cutoff to evaluate.
    Returns:
        float in [0, 1].
    """
    raise NotImplementedError


def precision_at_k(ranked, gold, k):
    """Fraction of the first k retrieved items that are gold."""
    raise NotImplementedError
