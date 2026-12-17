# Lab 3 — Train/Test Leakage: Reproduce the 99%-Offline / 62%-Production Failure

> Part of [the interview coding labs](../README.md) · Competency B/E · 40–60 minutes · CPU only · deterministic fixtures, standard library.

## The problem

Deep-dive [8](../../interview/questions/00-deep-dives.md) walks the *diagnosis*; this lab makes you *reproduce it in miniature and fix it in code*. The fixture plants the two most common leaks — **group-structure leakage** (users sliced across train/test) and **time-travel features** (`days_open`, a post-decision value) — then your split protocols must contain them. The tests don't just check your code: they *demonstrate* that the leaky split scores visibly higher than the honest one, which is the whole lesson, empirically.

## The fixture (deterministic, provenance-stated)

`fixture.py` generates 300 tickets from 30 users (10 each, fixed seed): a third of users are "urgent-prone", and the label follows the *user*, not the ticket. `feature` separates labels almost perfectly but encodes post-hoc information; `safe_feature` is the weak-but-legitimate intake signal. Same rows every run — no network, no randomness beyond the seed. Original data written for this repository (November 2026); it is synthetic by design, so the leak sizes are visible rather than accidental.

## Input / output requirements

In `starter.py`:

1. `split_random` — given (leaky baseline).
2. `split_grouped(rows, group_key, ...)` — same `user` never crosses sides.
3. `split_by_time(rows, time_key, ...)` — sort by time; the **last** fraction is test (always test on the future).
4. `find_leaky_feature(row, decision_time, available_at)` — the time-travel audit: list every feature whose availability timestamp is after the decision point.
5. `eval_with_pipeline(rows, ...)` — fit the train-median model **on train rows only**, return `(accuracy, train_median)`.

## Edge cases the tests cover

- A user appearing in both sides (the group leak, asserted by set intersection).
- Temporal inversion (any test row older than any train row fails).
- The audit must flag `feature` and `days_open` but pass `safe_feature`.
- Median fit on the wrong side (the fit-transform leak from deep-dive 8's table).
- The pedagogical assertion: **leaky accuracy > honest accuracy** on this fixture — if your splits are right, the gap appears.

## Progressive hints

<details><summary>Hint 1 — grouped splits split the keys, not the rows</summary>

Collect unique group keys, shuffle *those*, then route rows by membership. If you shuffle rows and then check groups, you've rebuilt the leak.

</details>
<details><summary>Hint 2 — time splits never shuffle</summary>

Sort by the time key and slice. Shuffling first destroys the "test on the future" property even if the cut index is right.

</details>
<details><summary>Hint 3 — the audit is a filter, not a model</summary>

`find_leaky_feature` needs no ML: it's a set operation over the availability dictionary. In real reviews this is a checklist over the feature schema — which is exactly why it's cheap and still skipped everywhere.

</details>

## Reference solution & tests

```bash
python3 labs/run_tests.py train-test-leakage
```

5 tests. `test_the_leak_demo_group_split_drops_accuracy` is the one to watch fail against the leaky baseline and pass with honest splits.

## Interview follow-ups

1. "Your team's dataset is chunked documents — where's the equivalent leak?" (Chunks from one document across train/eval; split at document level — same code as `split_grouped(rows, "doc_id")`.)
2. "How does this apply to LLM evals?" (Time-split golden sets after the model's cutoff to dodge contamination; dedupe eval questions against training corpora — the LLM twins of these tests.)
3. "The honest accuracy dropped — your PM asks why 'the model got worse'." (The model didn't change; the measurement lied before. This is the sentence worth rehearsing out loud.)

## Complexity & trade-offs

All O(n log n) or better (one sort for time, one pass for grouping). The real trade-off is protocol, not compute: grouped/time splits reduce effective training diversity (fewer distinct units per side) — the price of a number that predicts production. Say that trade in interviews; it shows you know the split choice is a *design* decision.

## Provenance

Original exercise, fixture, and tests written for this repository (November 2026). The leak taxonomy follows Kaufman et al., "Leakage in Data Mining" (2012) and the scikit-learn cross-validation/pipeline documentation; the LLM-eval connection follows the repository's [evaluation dataset engineering](../../105_AI-Evaluation/06-evaluation-datasets.md).
