# Lab 8 — Eval Failure Taxonomy: Open Coding, Axial Coding, Saturation

> Part of [the interview coding labs](../README.md) · Competency E · 30–45 minutes · CPU only · standard library. The lab encodes the **error-analysis-first** workflow from the public evals methodology (Shankar & Husain) — the step almost every team skips.

## The problem

Every mature eval practice starts the same way: read real failure traces, write a note on each ("open coding"), group the notes into categories ("axial coding"), count them, and keep reviewing until new traces stop revealing new categories ("theoretical saturation"). Teams that skip this build dashboards for failures they never categorized, or worse, metrics for failures that a prompt fix would have removed. Here the workflow is code: seven realistic support-RAG traces — three planted failure types and judgment calls — and your classifier + taxonomy + saturation logic must produce the analysis a reviewer would.

## The fixture

`TRACES` in `starter.py`: seven query/retrieved/answer/gold quadruples, synthetic and original to this repository. Three clean failure patterns (contradicts evidence; invents without evidence; reverses evidence), one drift case (right shape, changed detail — delivery→purchase date), two ok cases, and one deliberate judgment call (id 1: every stated fact matches, a nuance is omitted) — because real error analysis *is* judgment, and the lab asks you to document the call rather than hide it.

## Input / output requirements

1. `classify_trace(trace) -> (category, reason_sentence)` — categories: `"unsupported_answer"` (contradicts/ignores/invents), `"minor_factual_drift"` (right shape, wrong detail), `"ok"`. The **distinction that matters**: unsupported = contradicts or invents; drift = would pass a skim but fails the detail.
2. `build_taxonomy(traces)` — category → list of trace ids, covering every trace exactly once.
3. `count_by_category(taxonomy)` — counts, descending; ties alphabetical.
4. `saturation_check(taxonomy, per_pass)` — batches of `per_pass` traces **in id order**; saturated iff no later batch introduces a failure category no earlier batch saw.

## Edge cases the tests cover

- The drift/ununsupported boundary (id 2 must not be lumped with id 3's outright contradiction).
- The judgment call (id 1) may land as `ok` or `minor_factual_drift` — but must come with a *reason*, and the taxonomy must still cover every trace.
- Count sorting: descending by count, alphabetical tie-break.
- Saturation semantics both ways: saturated when all failure categories appear in the first batch; **not** saturated when a category first appears later (the test constructs both cases with different `per_pass`).

## Progressive hints

<details><summary>Hint 1 — classify against evidence, not vibes</summary>

For each trace ask: does the answer contradict `retrieved`, invent beyond it, or drift a detail? The three-way answer maps directly to the category. "Would a user be misled?" separates unsupported (yes, badly) from drift (yes, subtly).

</details>
<details><summary>Hint 2 — a taxonomy is exhaustive by construction</summary>

`build_taxonomy` must account for every id. If your classifier can emit a category you didn't pre-register, `setdefault` it into the taxonomy — an uncategorized trace is a lost data point.

</details>
<summary>Hint 3 — saturation is about NEW categories, not new traces</summary>

Batch the *review order* (id order), not the categories. A batch adds value only when it introduces a failure category nothing earlier showed. The `per_pass` argument models "after each review session, stop and ask: did we learn anything new?"

</details>

## Reference solution & tests

```bash
python3 labs/run_tests.py eval-failure-taxonomy
```

(Development note: the reference `saturation_check` originally batched per *category list* instead of review order — the `per_pass=1` test caught it. Fixture tests catching author bugs is this lab working as intended.)

## Interview follow-ups

1. "Now turn the taxonomy into evaluators." (One evaluator per persistent category, cheapest first — the mapping table in deep-dive [3](../../interview/questions/00-deep-dives.md): deterministic where possible, judged only for what stays subjective.)
2. "When do you stop reading traces?" (Saturation: new sessions stop surfacing new categories — around ~100 diverse traces in the public methodology's practice.)
3. "Who owns the labels?" (One internal domain expert — the label disputes *are* the product definition; outsourcing them breaks the feedback loop.)

## Complexity & Trade-offs

O(n) classification, O(n log n) in sort terms for counting. The trade-off: taxonomies ossify — categories that always pass get retired, new production failures force new categories, and the eval suite is a *living* artifact. Say that; interviews remember the person who said "the taxonomy rots."

## Provenance

Original traces, categories, and tests written for this repository (November 2026), encoding the public error-analysis workflow of Shankar & Husain's *Evals for AI Engineers* (companion FAQ and archived evals-skills methodology, reviewed November 2026 — workflow structure only, no book text reproduced).
