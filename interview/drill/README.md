# The Interview Drill Harness — Closed-Book, Timed, Competency-Routed

> Added December 25, 2026 (Workstream D). This is the **active practice engine** for the 425-question banks: it hides answers until you commit, times your responses, routes by competency, and shuffles deterministically so retests never repeat the same order. It implements Practice mode (Mode 2) and the Retest rule (Mode 4) of the [mastery system](../README.md#the-four-learning-modes).

## Design guarantees (and why)

- **Answers are never stored.** The registry (`registry.json`) holds only anchors — bank, section, file, line, question text. The answer is extracted live from the bank file *at reveal time*. Structurally, there is no answer bank to leak: practice stays closed-book even if you read the harness code.
- **Deterministic by seed.** Same `--seed`, same order; different seed, different order. The retest rule ("passing on remembered questions is void") is enforced by *you picking a new seed*, and the harness makes that the natural workflow.
- **Scope is honest.** 416 of 425 bank answers are anchored; the 9 exclusions (answers embedded inside home-assignment walkthroughs without a directly preceding question bullet) are documented in the registry's scope note rather than mis-anchored.
- **Stateless.** The harness collects nothing. Scores live on your paper or in the site's local progress (browser localStorage — see the [privacy note](#privacy)); there is no telemetry, no account, no upload.

## Usage

```bash
# see what's drillable
python3 interview/drill/drill.py list

# 5 random theory questions (seeded — record it in your log)
python3 interview/drill/drill.py session --bank theory --n 5

# drill one competency (routes across banks)
python3 interview/drill/drill.py session --competency E --n 4

# drill a section by substring
python3 interview/drill/drill.py session --bank theory --section "RAG" --n 3

# retest: SAME filters, DIFFERENT seed
python3 interview/drill/drill.py session --competency E --n 4 --seed 99

# inspect one question with its reference answer
python3 interview/drill/drill.py reveal theory-042
```

## Session flow

1. The prompt shows bank + section (so you know the *territory*, never the answer).
2. You answer **out loud** — the difference between recognizing an answer and being able to produce one is the entire point; press Enter when done.
3. The reference answer appears (live-extracted from the bank), with your elapsed time.
4. You self-score **0–4** per the mastery scale (0 cannot answer · 1 major errors · 2 basic/shallow · 3 correct with example · 4 correct with trade-offs).
5. Session summary: average, per-question scores, and the routing verdict (below 2.4 → study, then re-drill with a new seed).

## How it maps to the rest of the system

| You want to… | Do this |
|---|---|
| Find your weak competencies first | [Foundation diagnostic](../10-foundation-diagnostic.md), then drill the two lowest with `--competency` |
| Practice a mock round's topics | [Mock interviews](../11-mock-interviews.md) name the sections; drill them with `--section` |
| Retest honestly | Same filters, new `--seed`; scoring ≥3 on *unseen order* is the mastery signal |
| Go from drill to depth | The reveal's anchor (`file:line`) links straight into the bank; deep-dives pick up where banks end |

The harness is tested as [lab 16](../../labs/interview-drill-harness/README.md): registry integrity, filter semantics, extraction correctness, determinism, and the answers-never-stored property are all machine-graded.

## Privacy

Nothing is collected, stored, or transmitted by the harness. Session scores are ephemeral. If you use the website's progress features (Workstream H), they persist in **your browser's localStorage only** — clearing site data erases them; they are never uploaded anywhere, and no analytics read them.

## Limitations

- Self-scoring is honor-system: the harness cannot verify your spoken answer, by design — the person you must not fool is yourself. The [mock interviews](../11-mock-interviews.md) exist for graded runs.
- Theory-bank competency tags are section-topic heuristics (recorded in `registry.json`'s competency note); per-question curation would be finer-grained at the cost of manual drift — the heuristic is deterministic and documented instead.
- Terminal interaction only; the website's practice panel (Workstream H) complements it for mouse-first learners.
