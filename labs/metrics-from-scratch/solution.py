"""Lab 2 reference solution — classification and retrieval metrics from scratch."""
import math


def confusion_matrix(y_true, y_pred, positive=1):
    tp = fp = fn = tn = 0
    for t, p in zip(y_true, y_pred):
        if t == positive and p == positive:
            tp += 1
        elif t != positive and p == positive:
            fp += 1
        elif t == positive and p != positive:
            fn += 1
        else:
            tn += 1
    return dict(tp=tp, fp=fp, fn=fn, tn=tn)


def precision(tp, fp, fn, tn):
    denom = tp + fp
    return tp / denom if denom else 0.0


def recall(tp, fp, fn, tn):
    denom = tp + fn
    return tp / denom if denom else 0.0


def f1(tp, fp, fn, tn):
    p, r = precision(tp, fp, fn, tn), recall(tp, fp, fn, tn)
    return 2 * p * r / (p + r) if (p + r) else 0.0


def recall_at_k(ranked, gold, k=None):
    """`gold` added deliberately as an explicit argument (the starter's
    signature without it was the learner's first bug to find)."""
    if k is None:
        k = len(ranked)
    if k <= 0 or not gold:
        return 0.0
    topk = set(ranked[:k])
    return len(topk & set(gold)) / len(set(gold))


def precision_at_k(ranked, gold, k):
    if k <= 0:
        return 0.0
    topk = ranked[:k]
    hits = sum(1 for item in topk if item in set(gold))
    return hits / len(topk)
