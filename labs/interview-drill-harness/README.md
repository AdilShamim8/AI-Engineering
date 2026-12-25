# Lab 16 — The Interview Drill Harness (Machine-Graded Guarantees)

> Part of [the interview coding labs](../README.md) · Competency meta (Workstream D's own quality gate) · 20 minutes · CPU only.

## What this lab grades

The [drill harness](../../interview/drill/README.md) is the practice engine for 425 bank questions; these 8 tests pin its five structural guarantees so it cannot silently rot:

1. **Registry integrity** — 416 anchored questions, unique ids, every `file:line` anchor exists on disk.
2. **Honest scope** — the registry's scope note must state both figures (416 of 425) and explain the 9 embedded-answer exclusions.
3. **Live answer extraction** — the reveal path pulls real `**A:**` blocks from the banks without overrunning into the next question.
4. **Filter semantics** — bank/section/competency routing includes the right questions and excludes the wrong ones (H routes only to behavioral/deep-dive).
5. **Determinism** — same seed → same shuffle; different seed → different order.
6. **The never-store-answers property** — the registry JSON contains no `**A:**` text and every entry has exactly the anchor schema: the closed-book guarantee is structural, not procedural.

## Run

```bash
python3 labs/run_tests.py interview-drill-harness
python3 interview/drill/drill.py list       # the tool under test
```

## Provenance

Original harness and tests (December 2026). The graded properties encode the mastery system's retest rules from `interview/README.md`.
