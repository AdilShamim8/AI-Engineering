# Lab 18 — The Regression Gate: Golden Sets, Weights, Merge Verdicts

> Part of [the interview coding labs](../README.md) · Competency E/F · 30–45 minutes · CPU only · standard library. Pairs with [judge calibration](../judge-calibration/README.md) (who scores the cases) and the [CI workflow](../../.github/workflows/ci.yml) (where a gate like this runs in production).

## Learning objectives

1. Build the merge decision every eval-driven team needs: a **weighted golden set** where core correctness (retrieval, groundedness) outvotes formatting, and a change that trades 2 core passes for 2 secondary fixes **blocks**.
2. Render the gate's output as a deterministic CI artifact — fixed-width, exact-string, diffable.
3. Answer the interview question: *"Your prompt change improves 30% of cases and breaks 10% — do you ship it?"* with a *policy*, not a vibe.

## Prerequisites

Confusion logic from the metrics labs; the discipline of "evaluate all rules, collect all reasons" (a gate that stops at the first failure hides the rest).

## Problem statement

A 20-case golden set with weights (w2 = core, w1 = secondary) and two runs (old baseline, new candidate: 2 core regressions, 2 secondary fixes — the deliberately tricky case where the **unweighted delta is zero** but the weighted verdict is strongly negative). Implement:

1. `score_run(golden, run_index)` — weighted (passed, total).
2. `regression_report(golden)` — old/new rates, regression list, fix list, core-regression subset.
3. `gate_verdict(golden, *, max_core_regressions=0, min_rate_delta=0.0, max_any_regressions=None)` — merge decision with ALL failed reasons collected.
4. `render_report(report)` — the exact-string ASCII artifact.

## Deterministic fixture (verified arithmetic)

Old: 28/30 weighted (0.933). New: 26/30 (0.867). Regressions: q009, q010 (both w2). Fixes: q019, q020 (both w1). The tests pin every number and the exact rendered output — your gate's CI artifact is byte-stable.

## Failure scenarios (graded)

- **The neutral-looking bad change:** unweighted, 2-vs-2 looks neutral; weighted with a zero-core-regression policy, it blocks — the whole point of weights.
- **Threshold gaming:** `min_rate_delta=0.5` on a tiny golden set blocks a real improvement — gates need calibrated thresholds, not aspirational ones.
- **Cap semantics:** `max_any_regressions=1` with 2 regressions blocks even when core regressions are within policy.
- **Clean improvement merges** with empty reasons — the happy path must stay unblocked.

## Evaluation metrics

Exact weighted scores, rates, lists, verdicts, and the byte-exact rendered report.

## Reproduction commands

```bash
python3 labs/run_tests.py regression-gate
```

## Expected learner deliverables

Working `starter.py`; written answers: *"Why weight retrieval over formatting?"* (business cost asymmetry: a wrong answer is worse than an ugly one — weights encode the cost model); *"When should a gate auto-merge vs. flag for human review?"* (auto-merge only when history shows the gate's verdicts match human review; flag while the golden set is young).

## Interview connection

- "How do you stop prompt changes from regressing?" — this lab, verbatim: golden set with weights, all-rules-evaluated verdict, CI artifact.
- "What goes in the golden set?" — sampled from real traffic, stratified by the [failure taxonomy](../eval-failure-taxonomy/README.md), refreshed as cases age (the evals methodology's staleness rule).
- "Where do judges fit?" — they *score the cases* (lab 17); the gate consumes verdicts. Separation of concerns: scoring is validated separately from deciding.

## Troubleshooting

- **Verdict blocks everything:** check rule 2's sign — delta must be ≥ the bar; a `>` instead of `>=` on a zero-bar also blocks exact-zero deltas by accident.
- **Render mismatches:** the format is pinned in the test; f-string the exact templates rather than assembling with padding logic.

## Reference solution & tests

[solution.py](solution.py) · [tests.py](tests.py) — 7 tests.

## Provenance

Original exercise, golden-set fixture, and policy semantics (December 2026). The regression-gate concept is standard eval-driven development practice; the weighting policy encodes the cost-asymmetry argument from this repo's evaluation curriculum (105).
