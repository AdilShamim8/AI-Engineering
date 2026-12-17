# Lab 1 — Stable Softmax & Scaled Dot-Product Attention

> Part of [the interview coding labs](../README.md) · Competency C · 45–60 minutes · CPU only, no dependencies beyond the standard library.

## The problem

Interviewers at every tier ask you to *implement* attention, not recite it. This lab builds the two primitives underneath every transformer: a **numerically stable softmax** and **one attention head** with the causal mask — from scratch, in pure Python, with tests that catch the exact bugs candidates actually write (overflow, wrong masking order, transposed matrices).

You are given a small, fully worked numeric example (the same one as the [attention deep-dive](../../interview/questions/00-deep-dives.md)), so every intermediate you compute is checkable by hand.

## Input / output requirements

Implement in `starter.py`:

1. `softmax(rows: list[list[float]]) -> list[list[float]]` — row-wise softmax, numerically stable. Each row must sum to 1.0 within 1e-9, and inputs like `[1000.0, 1001.0]` must not overflow (naive `exp` overflows around 709).
2. `scaled_dot_product_attention(Q, K, V, mask=None) -> list[list[float]]`:
   - scores = Q @ K^T / sqrt(d_k)
   - if `mask` is given, apply it **before** the softmax by setting masked scores to `-inf` (use `float('-inf')`)
   - output = softmax(scores) @ V
3. `causal_mask(n: int) -> list[list[bool]]` — True where attention is **allowed** (position j ≤ i).

Tensor shapes here are `list[list[float]]`: Q is `(T, d_k)`, K is `(S, d_k)`, V is `(S, d_v)`, output is `(T, d_v)`.

## The worked example (check yourself by hand)

```python
Q = [[1, 0], [0, 1]]
K = [[1, 0], [0, 2]]
V = [[1, 2], [3, 4]]
# scores = QKᵀ/√2 = [[0.707, 0], [0, 1.414]]
# softmax rows ≈ [[0.669, 0.331], [0.194, 0.806]]
# output row 0 ≈ 0.670*[1,2] + 0.330*[3,4] = [1.6605, 2.6605]
# output row 1 ≈ 0.196*[1,2] + 0.804*[3,4] = [2.6089, 3.6089]
```

## Edge cases your tests cover

- Overflow: `softmax([[1000, 1001]])` must return valid probabilities (stability check).
- Uniform input: all-equal rows give uniform probabilities.
- Causal mask: with the mask, output row 0 must depend **only** on token 0 (row 0 identical to unmasked row 0 when K=V above).
- Mask ordering: applying `-inf` **after** softmax yields zeros that still get renormalized — your tests assert the masked row equals attention over the allowed prefix only.
- Shape mismatch: calling with `d_k` mismatched between Q and K must raise `ValueError`.

## Progressive hints

<details><summary>Hint 1 — stability</summary>

Subtract each row's max before exponentiating: `exp(x - max)`. This is exact math (softmax is shift-invariant) and caps the largest exponent at `e^0 = 1`.

</details>
<details><summary>Hint 2 — the mask position</summary>

The mask sets *scores*, never probabilities. `-inf` before softmax → softmax gives 0 weight. If you find yourself multiplying probabilities by a mask, you've reordered the pipeline (and renormalization will lie to you).

</details>
<details><summary>Hint 3 — −inf arithmetic</summary>

`float('-inf')` propagates correctly through `exp` (`exp(-inf) == 0.0`), but a row of *all* `-inf` makes the denominator 0. Causal masking never produces that (diagonal is always allowed) — but your tests should document the invariant.

</details>

## Reference solution & tests

`solution.py` — the complete implementation. Run the tests:

```bash
python3 labs/run_tests.py attention-softmax
```

The tests (`tests.py` in this directory) also verify the solution's outputs against the hand-computed example above to 3 decimal places, and check the overflow case against a `math.exp`-safe path.

## Interview follow-ups

1. What's the time complexity in tokens T, and where's the memory bottleneck? (O(T²·d) compute; the T×T score matrix is the memory hotspot.)
2. Convert to multi-head: what changes, and what must you not forget? (Split into heads, apply per head, concatenate — the `.contiguous()`-style reshape mistake is the classic bug.)
3. Why is dividing by √d_k essential at d_k=128 but harmless at d_k=2? (Dot products of random ±√v-variance vectors scale ~√d — at 128, raw dots reach ~±30, softmax saturates, gradients vanish.)

## Complexity & trade-offs

Pure-Python lists model the *math* clearly but are O(100×) slower than vectorized code; production uses fused kernels (PyTorch SDPA, FlashAttention) that also avoid materializing the T×T matrix in HBM. Saying that in the interview — "here's the math, and here's what production changes" — is exactly the depth interviewers probe for.

## Provenance

Original exercise and fixture values written for this repository (November 2026). The `√d_k` rationale follows Vaswani et al., "Attention Is All You Need", 2017, §3.2.1.
