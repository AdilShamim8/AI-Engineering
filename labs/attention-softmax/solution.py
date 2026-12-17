"""Lab 1 reference solution — stable softmax + scaled dot-product attention."""
import math


def softmax(rows):
    out = []
    for row in rows:
        m = max(row)
        exps = [math.exp(x - m) for x in row]
        total = sum(exps)
        out.append([e / total for e in exps])
    return out


def scaled_dot_product_attention(Q, K, V, mask=None):
    if len(Q[0]) != len(K[0]):
        raise ValueError("Q inner dim must equal K inner dim")
    T, S = len(Q), len(K)
    if mask is not None:
        if len(mask) != T or len(mask[0]) != S:
            raise ValueError("mask shape must be (T, S)")
    d_k = len(K[0])
    scale = math.sqrt(d_k)

    # scores: (T, S)
    scores = [[sum(Q[i][k] * K[j][k] for k in range(d_k)) / scale
               for j in range(S)] for i in range(T)]

    if mask is not None:
        for i in range(T):
            for j in range(S):
                if not mask[i][j]:
                    scores[i][j] = float("-inf")

    weights = softmax(scores)

    d_v = len(V[0])
    return [[sum(weights[i][j] * V[j][k] for j in range(S))
             for k in range(d_v)] for i in range(T)]


def causal_mask(n):
    return [[j <= i for j in range(n)] for i in range(n)]
