# Lab 11 — Sampling Strategies: Greedy, Temperature, Top-k, Top-p, Min-p

> Part of [the interview coding labs](../../labs/README.md) · Competency C · 40–60 minutes · CPU only · standard library. Pairs with the [sampling topics](../../interview/questions/01-theory.md) (greedy/beam/top-k/top-p/min-p all live there as interview answers).

## Learning objectives

1. Implement every decoding strategy an interviewer names — on the same tiny logits vector, deterministically.
2. Feel what temperature *does* to a distribution (not just "higher = more creative" folklore): watch flattening happen numerically.
3. Answer the production question: "why is your chatbot's temperature 0.7 but your extraction pipeline's 0?" with code you wrote.

## Prerequisites

Softmax (lab 1 builds it; this lab re-implements it 3 lines at a time), probability basics, sorting.

## Problem statement

Implement in `starter.py` — all functions take a logits list and return a **probability distribution** (the *decoding policy* — which token you then draw is a separate step the last function handles):

1. `softmax(logits) -> list[float]` — stable softmax (reuse lab 1's trick).
2. `temperature(logits, t) -> list[float]` — softmax of `logits / t`. Edge cases: `t` very small → one-hot at argmax; `t` large → uniform.
3. `top_k(logits, k, t=1.0) -> list[float]` — softmax over only the k highest logits, zeros elsewhere. `k=1` must equal greedy. `k <= 0` or `k > len` → clamp (`k<=0` → uniform over nothing is invalid: raise `ValueError`; `k > n` → treat as no truncation).
4. `top_p(logits, p, t=1.0) -> list[float]` — sort descending, keep the smallest prefix whose cumulative probability ≥ p, zero the rest, renormalize. Edge: a token exactly at the boundary is **kept** (the ≥ matters).
5. `min_p(logits, min_ratio, t=1.0) -> list[float]` — keep tokens whose probability ≥ `min_ratio × p_max`, zero the rest, renormalize.
6. `sample(probs, rng) -> int` — draw an index from a distribution using a `random.Random` instance (injected for determinism). Must work with any distribution summing to 1.

## Deterministic fixtures

One pinned logits vector `[2.0, 1.0, 0.5, -1.0, -3.0]` drives everything; its softmax at t=1 is hand-computed in the test docstring. A "flat" vector `[0,0,0,0]` and a "confident" vector `[10, 0, 0, 0]` demonstrate the temperature and min-p behaviors.

## Failure scenarios (graded)

- **Temperature=0 crash:** division by zero — the contract is `t > 0`; tests pin `ValueError` on `t <= 0`.
- **Top-p boundary off-by-one:** with p=0.70 on the fixture, the kept set must include the token that crosses the boundary — the classic bug is `>` instead of `>=`.
- **Renormalization skipped:** truncated distributions that don't sum to 1 fail the sum check.
- **Top-k that reorders the output:** the output must align with the ORIGINAL index order; sorting and returning sorted positions is the classic bug.
- **min-p keeps the wrong side:** must drop tokens *below* ratio × p_max, not below an absolute threshold.

## Evaluation metrics

Exact distribution equality (to 1e-9) against hand-computed fixtures; sum-to-1 invariants everywhere; greedy-equivalence (`top_k(k=1)` argmax = argmax of raw logits).

## Reproduction commands

```bash
python3 labs/run_tests.py sampling-strategies
```

## Expected learner deliverables

Working `starter.py`; a hand-computed table of the fixture's softmax at t ∈ {0.5, 1, 2} with one sentence on the shape change; answers to the interview ladder below written out.

## Interview connection

- "Why does top-p adapt where top-k doesn't?" — your two fixtures (flat vs. confident distribution) ARE the answer: same p, different kept-set sizes; same k, over/under-truncation.
- "When is greedy a bug?" — repetition loops in open-ended generation; your `sample` with a one-hot shows greedy is a *special case* of sampling, not a separate mechanism.
- "Your eval harness uses temperature 0.7 and results vary run to run — what do you do?" — the determinism lesson of `sample(probs, rng)`: seed everything, and pin temperature in evals.

## Troubleshooting

- **Top-p includes too much:** you sorted ascending, or kept summing after crossing p.
- **min-p output all zeros:** you compared logits, not probabilities — min_p operates on the softmaxed distribution.
- **sample never picks high-probability tokens:** check you're using cumulative sums (`r < cumsum`), not per-index comparison.

## Reference solution & tests

[solution.py](solution.py) · [tests.py](tests.py) — 9 tests.

## Provenance

Original exercise and fixtures (December 2026). Decoding strategies as defined in their source papers/announcements: nucleus sampling (Holtzman et al., 2020), min-p (Nguyen et al., 2024, and its vLLM adoption); temperature as standard practice. The flat/confident fixture pair is original.
