# Lab 2 — Classification & Retrieval Metrics From Scratch

> Part of [the interview coding labs](../README.md) · Competency B/E · 30–45 minutes · CPU only · standard library (sklearn used *only* as an optional cross-check when installed).

## The problem

"Compute precision and recall" sounds trivial until the zero-denominator follow-up, or the "why not accuracy?" probe, or the retrieval variant where the same mathematics governs whether your RAG's gold chunk survived ranking. This lab makes you implement the metrics, verify them against the [deep-dive 6 confusion matrix](../../interview/questions/00-deep-dives.md), and extend them to `recall@k` / `precision@k` — the exact pair every RAG evaluation uses.

## Input / output requirements

In `starter.py` (note: one function signature there is deliberately imperfect — see hint 1):

1. `confusion_matrix(y_true, y_pred, positive=1) -> dict(tp, fp, fn, tn)`
2. `precision / recall / f1(tp, fp, fn, tn)` — with explicit, sane zero-denominator behavior (return `0.0`, never crash).
3. `recall_at_k(ranked, gold, k)` — fraction of gold items present in the first k. **Look at the starter's signature carefully** against the tests.
4. `precision_at_k(ranked, gold, k)` — fraction of the first k that are gold.

## Fixture — the deep-dive 6 matrix, reproducibly

```python
y_true = [1]*100 + [0]*400              # 100 urgent / 400 normal
y_pred = ([1]*60 + [0]*40) + ([1]*30 + [0]*370)
#        TP=60      FN=40         FP=30        TN=370
# precision = 60/90 = 0.667 · recall = 60/100 = 0.60 · f1 ≈ 0.632
```

## Edge cases the tests cover

- **Zero denominators:** no positive predictions (precision 0/0), no positives at all (recall 0/0), both zero (f1 must not crash).
- **Harmonic vs arithmetic:** a matrix realizing P=0.9, R=0.1 must produce f1 < 0.20 — the trap that catches people who "average" the metrics.
- **Retrieval cutoffs:** k=0, gold-in-first-k ordering, and gold sets larger than k.
- **sklearn cross-check:** when sklearn is installed, your numbers must match `precision_score`, `recall_score`, `f1_score` exactly; when it isn't, hand-computed assertions carry the same coverage.

## Progressive hints

<details><summary>Hint 1 — read the test, not just the starter</summary>

`recall_at_k` in the starter is missing the `gold` parameter — the tests call it with gold. That's intentional: in real interviews you get the spec, and the code review finds the signature bug. Fix the signature first.

</details>
<details><summary>Hint 2 — zero denominators are a design decision</summary>

`precision` with zero positive predictions is "vacuous" — sklearn warns and returns 0. Return `0.0` and be ready to say why: "undefined" would crash a dashboard; 0.0 with a warning log is the operational choice.

</details>
<details><summary>Hint 3 — recall@k has no negative-class notion</summary>

Retrieval has no TN: everything is either retrieved-gold, retrieved-junk, or missed-gold. Recall@k divides gold-found by total gold; precision@k divides gold-found by k. Don't reuse the confusion-matrix code; reuse the *thinking*.

</details>

## Reference solution & tests

```bash
python3 labs/run_tests.py metrics-from-scratch
```

7 tests; the sklearn cross-check runs only when sklearn is importable, so the lab stays dependency-free anywhere it's cloned.

## Interview follow-ups

1. "Macro vs. micro F1 over 40 categories?" — micro pools decisions (dominated by big classes), macro averages per class (punished by small ones). A router with rare-but-critical classes → macro.
2. "Your retrieval recall@5 is 0.92 but answers still fail — why?" — recall measures *presence*, not *rank*: the gold chunk at position 5 of a 30k-token context still suffers the position effects of deep-dive 10. Also possible: right chunk, wrong generation (deep-dive 3's groundedness category).
3. "Why is a 100%-pass eval suite a bad sign?" — TNR and challenge-set health: everything-passing means the suite can't fail, i.e. it tests nothing.

## Complexity & trade-offs

All metrics are O(n) single-pass counters; the retrieval variants are O(k) with set membership. The interesting trade-off is behavioral, not computational: reporting one scalar (accuracy) hides the two errors that matter; reporting the pair (P, R) forces the *cost conversation* — which is why interviews ask for both.

## Provenance

Original exercise and fixtures written for this repository (November 2026); metric definitions per scikit-learn's `model_evaluation` documentation and standard IR practice (recall@k as used in BEIR-style evaluation).
