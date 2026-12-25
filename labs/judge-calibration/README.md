# Lab 17 — LLM-Judge Calibration: TPR/TNR Before You Trust Any Judge

> Part of [the interview coding labs](../README.md) · Competency E · 40–50 minutes · CPU only · standard library, deterministic 37-pair fixture. Encodes the judge-validation method from the public evals methodology (Shankar & Husain — see the [research log](../../research/external-research-log-2026-12-25.md)) and the repo's [judge topics](../../interview/questions/01-theory.md).

## Learning objectives

1. Compute a judge's **true-positive and true-negative rates** against human labels — the two numbers missing from "95% agreement" claims.
2. Feel the asymmetry: a judge that catches 80% of failures but false-alarms on a third of good answers is *unusable* for gating, and the arithmetic says so before your users do.
3. Implement the **undefined ≠ 0** rule (no real failures labeled → TPR is None, not 0.0) — the difference between honest reporting and a silent lie.

## Prerequisites

The metrics lab's confusion-matrix comfort (the same math, applied to the judge as if it were a classifier).

## Problem statement

The fixture is a scripted mock judge's verdicts against human labels — 37 pairs with a *deliberate bias*: the judge over-flags hedged-but-correct answers and misses subtly-wrong ones. Implement in `starter.py`:

1. `confusion_pairs(pairs)` — (judge_flag, human_flag) booleans → TP/FP/FN/TN.
2. `tpr` / `tnr` — None when the denominator class is absent (say why: 0.0 would read as "caught nothing" when there was nothing to catch).
3. `calibration_verdict(pairs, min_tpr, min_tnr)` — ship/no-ship with named reasons per unmet bar; undefined rates never ship.
4. `bootstrap_ci(pairs, metric, n_boot, seed, frac)` — resample with replacement, 5th–95th percentile band; skip degenerate all-one-class draws deterministically.

## Deterministic fixture (verified composition)

12 TP · 3 FN · 7 FP · 15 TN. TPR = 12/15 = **0.80** (passes a 0.75 bar); TNR = 15/22 ≈ **0.68** (fails it). The judge **does not ship** — the graded decision — and the reason string names the hedging-language false alarms as the fix target.

## Failure scenarios (graded)

- **The "100% pass rate" judge:** a never-flags judge has TPR=0 — the pathology the evals FAQ warns about; the verdict must refuse it.
- **The perfect judge ships** with empty reasons — both bars met.
- **Undefined never ships:** all-real-pass labels → TPR undefined → refuse with the reason saying so.
- **Bootstrap degeneracy:** an all-failures sample can't estimate TNR — skip, don't crash; same seed → same CI.

## Evaluation metrics

Exact TP/FP/FN/TN (hand-counted), TPR/TNR to 1e-9, ship decisions, CI determinism and bracketing (CI must bracket the point estimate).

## Reproduction commands

```bash
python3 labs/run_tests.py judge-calibration
```

## Expected learner deliverables

Working `starter.py`; written answers to: *"Your judge scores 95% agreement on a 90%-good golden set — should it ship?"* (Compute: 100 examples, 90 good, 10 bad; agreeing with the majority on all 90 good + flagging 0 of 10 bad = 90% agreement, TPR=0. **No** — agreement is dominated by the easy class; TPR/TNR per class is the only honest read.) And: *"The bootstrap CI on TPR is [0.55, 0.95] — what does that tell you about your 37-label sample?"* (Too wide to gate on: collect more labeled failures before trusting the point estimate.)

## Interview connection

- "How do you validate an LLM-as-judge?" — exactly this lab, said with the fixture's numbers: labeled pairs, per-class rates, thresholds, ship/no-ship with reasons.
- "Why binary pass/fail over 1–5 scores?" — Likert-style middles hide calibration; binary verdicts map straight onto the confusion matrix (the FAQ's recommendation).
- "What sample size?" — enough that the failure class's CI is narrow enough to gate on; the bootstrap makes the width visible rather than guessed.

## Troubleshooting

- **All rates 0 or 1:** you swapped the pair order — (judge, human), judge first; a moment's care, a classic bug.
- **Bootstrap crashes on small samples:** skip None metrics rather than dividing by zero; the tests pin this.
- **Ship decision flipped:** re-read the bar comparison — both bars must be *met*, and None always refuses.

## Reference solution & tests

[solution.py](solution.py) · [tests.py](tests.py) — 8 tests. (Development note: the first fixture draft miscounted its own TN rows — the tests caught it and the fixture now carries its verified composition in comments. Fixture bugs are still bugs.)

## Provenance

Original exercise and fixture (December 2026). The TPR/TNR-against-human-labels validation method follows the public evals FAQ (Shankar & Husain, reviewed via the [research log](../../research/external-research-log-2026-12-25.md)); the never-flags pathology and binary-over-Likert guidance are from the same public source. No book text reproduced.
