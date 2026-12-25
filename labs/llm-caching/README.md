# Lab 15 — LLM Response Caching: Exact, Semantic, TTL, Tenancy

> Part of [the interview coding labs](../../labs/README.md) · Competency F · 40–50 minutes · CPU only · standard library. Pairs with the [caching topic](../../interview/questions/01-theory.md) (the false-positive-hit answer) and [model routing](../model-routing/README.md).

## Learning objectives

1. Build both cache layers: **exact-key** (normalized prompt+params hash) and **semantic** (nearest-vector reuse above a threshold) — with the discipline each needs.
2. Enforce the two invariants production audits check first: **TTL expiry** (staleness) and **tenant isolation** (one tenant must never read another's cached answer).
3. Calibrate a similarity threshold against the *actual vector space* — the lesson this lab's own development encoded: for sparse bag-of-words vectors, a 1-of-27-token change is cosine 0.963 while a 1-of-9 change is 0.943, so the working threshold depends on vector density; 0.97 would break the fixture set, and 0.95 is the calibrated default here. Thresholds are measured, not copied.

## Prerequisites

Hashing (any stable function), cosine similarity (lab 7 builds it), dict state.

## Problem statement

Implement in `starter.py`:

1. `_norm(s)` — lowercase, strip punctuation, collapse whitespace (part of the exact key: two whitespace-variants of one prompt must share an entry).
2. `exact_key(model, prompt, params)` — deterministic hash over model + normalized prompt + **sorted** params (order must not matter; temperature must).
3. `semantic_key(model, prompt, params, threshold=0.95, store, vector_of)` — nearest stored vector ≥ threshold → reuse its key; else fresh exact key.
4. `ResponseCache.get/put` — TTL-checked, **tenant-scoped**: keys are `(tenant, key)` pairs internally; expiry on read.
5. `cached_complete(...)` — the full pattern: key → get → miss? call → put; returns `(answer, hit)`; the test's `MockLLM` counts calls so hit-rate is measurable.
6. `cosine(a, b)` — sparse-dict cosine, zero-safe.

## Deterministic fixtures

`MockLLM` returns `answer:{len}:{temp}` (call-countable, no API). Prompts: whitespace variants (exact-cache), a 27-token near-duplicate pair with one word changed (semantic hit, cos 0.963 — verified before pinning), a 9-token pair with one changed word (cos 0.943, semantic **miss** — the safety side), and the sale-tags yes/no pair whose answers flip on one token: they must never alias, even as the store accumulates entries.

## Failure scenarios (graded)

- **Tenant leak:** tenant B's identical prompt must MISS on tenant A's entry — the test asserts a second LLM call.
- **TTL staleness:** entry written at t=0 ttl=100 hits at t=99, misses at t=101 (expired-on-read, not on-write).
- **Threshold safety:** the sale-with/sale-without pair never collapse into one entry (the "false-positive hit" failure the theory bank describes — deterministically wrong answers to an entire phrasing class).
- **Param blindness:** different temperature → different key (a cached 0.7 answer must not serve a 0.0 request).

## Evaluation metrics

LLM call counts (hit = 1 call, miss = 2), hit flags, exact key equality/inequality relations, cosine values to 1e-6.

## Reproduction commands

```bash
python3 labs/run_tests.py llm-caching
```

## Expected learner deliverables

Working `starter.py`; a written answer to: *"Your semantic cache serves a wrong answer to a near-duplicate question — walk the diagnosis and the two fixes."* (Diagnose: threshold too low for the vector space or the phrasing class flips answers; fix: raise threshold *measured against labeled near-duplicate pairs*, or scope semantic caching to answer-stable intent classes only.) Plus the hit-rate arithmetic: at what hit-rate does the cache's vector-search overhead pay for itself given call cost vs. search cost?

## Interview connection

- "When is caching WRONG for LLM workloads?" — personalized/tenant contexts (solved by scoping), volatile facts (staleness → TTL), and low-repetition traffic (hit-rate < break-even: overhead dominates).
- "Exact vs. semantic: which first?" — exact is free and safe; semantic adds value only where paraphrase volume is high — and its correctness must be *measured* on labeled pairs, which is this lab's calibration test.
- "Where does this fit with routing?" (lab 14) — cache before route: a hit skips classification and cascade entirely.

## Troubleshooting

- **Exact key misses on near-identical prompts:** normalization too weak — check punctuation/whitespace collapsing.
- **Semantic never hits:** threshold above your vector space's realistic similarity band — compute actual pair similarities first (that's the calibration step, not a bug).
- **Tenant leak despite keys:** the key includes the tenant at the STORE level, not hashed into the key string — hash collisions across tenants are the bug you're preventing.

## Reference solution & tests

[solution.py](solution.py) · [tests.py](tests.py) — 9 tests.

## Provenance

Original exercise, fixtures, and the calibration methodology (December 2026). Semantic-cache thresholds are deployment-specific (the lab pins 0.95 for its BOW vectors after measurement); the 0.97 figure in the repo's theory bank refers to dense-embedding spaces — the two labs/banks are consistent because each states its vector space.
