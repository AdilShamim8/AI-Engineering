# Interview Coding Labs — Runnable, Tested, Honest

> Added November 29, 2026. Twenty executable labs covering the coding patterns AI engineering interviews actually test — each with a starter for the learner, a test suite that runs on any CPU, and a reference solution stored separately so you can practice before peeking. **Standard library only** (sklearn appears in one optional cross-check test): no API keys, no network, no GPU, no paid anything. Deterministic mocks stand in for model behavior, so every test result is reproducible.

## Why labs and not more questions

The banks ([theory](../interview/questions/01-theory.md), [coding](../interview/questions/02-coding.md), …) teach you to *explain*; these labs make you *build and debug* — the round that follows the explanation round. Each lab is sized for one sitting (30–60 minutes), is mapped to a [competency](../interview/00-competency-framework.md), and cross-references the [deep-dive](../interview/questions/00-deep-dives.md) whose reasoning it exercises in code.

## The labs

| # | Lab | Competency | Tests | Pairs with |
|---|---|---|---|---|
| 1 | [attention-softmax](attention-softmax/README.md) — stable softmax, scaled dot-product attention, causal mask | C | 8/8 | [Deep-dive 1](../interview/questions/00-deep-dives.md) |
| 2 | [metrics-from-scratch](metrics-from-scratch/README.md) — confusion matrix, P/R/F1, recall@k, precision@k | B, E | 7/7 | [Deep-dive 6](../interview/questions/00-deep-dives.md) |
| 3 | [train-test-leakage](train-test-leakage/README.md) — grouped/time splits, time-travel audit, the leak demo | B, E | 5/5 | [Deep-dive 8](../interview/questions/00-deep-dives.md) |
| 4 | [retry-resilience](retry-resilience/README.md) — retry/backoff/jitter, error classification | F | 5/5 | Coding drills |
| 5 | [streaming-sse](streaming-sse/README.md) — SSE parser: deltas, stops, caps, aborts, TTFT | F | 7/7 | [Deep-dive 5](../interview/questions/00-deep-dives.md) |
| 6 | [tool-authorization](tool-authorization/README.md) — the injection containment gate | G, F | 7/7 | [Deep-dive 4](../interview/questions/00-deep-dives.md) |
| 7 | [retrieval-chunking](retrieval-chunking/README.md) — chunking, cosine ranking, recall@k | D, E | 8/8 | [Deep-dive 2](../interview/questions/00-deep-dives.md) |
| 8 | [eval-failure-taxonomy](eval-failure-taxonomy/README.md) — open/axial coding, saturation | E | 7/7 | [Deep-dive 3](../interview/questions/00-deep-dives.md) |
| 9 | [tokenizer-bpe](tokenizer-bpe/README.md) — BPE train/encode/decode, lossless tokens | C | 8/8 | [Deep-dive 1](../interview/questions/00-deep-dives.md) |
| 10 | [gradient-descent](gradient-descent/README.md) — GD on linear regression, stability boundary | B | 8/8 | [Deep-dive 6](../interview/questions/00-deep-dives.md) |
| 11 | [sampling-strategies](sampling-strategies/README.md) — greedy/temperature/top-k/top-p/min-p | C | 9/9 | [Deep-dive 5](../interview/questions/00-deep-dives.md) |
| 12 | [structured-outputs](structured-outputs/README.md) — parse/validate/repair pipeline | D, F | 10/10 | [Deep-dive 2](../interview/questions/00-deep-dives.md) |
| 13 | [tool-calling](tool-calling/README.md) — propose→validate→execute→observe loop | D, G | 10/10 | [Deep-dive 4](../interview/questions/00-deep-dives.md) |
| 14 | [model-routing](model-routing/README.md) — cheapest-adequate vs cascade, honest billing | F | 9/9 | [Deep-dive 5](../interview/questions/00-deep-dives.md) |
| 15 | [llm-caching](llm-caching/README.md) — exact/semantic keys, TTL, tenancy | F | 9/9 | [Deep-dive 2](../interview/questions/00-deep-dives.md) |
| 16 | [interview-drill-harness](interview-drill-harness/README.md) — the practice engine's structural guarantees | meta | 8/8 | [Drill harness](../interview/drill/README.md) |
| 17 | [judge-calibration](judge-calibration/README.md) — TPR/TNR, undefined-not-zero, bootstrap CI | E | 8/8 | [Deep-dive 3](../interview/questions/00-deep-dives.md) |
| 18 | [regression-gate](regression-gate/README.md) — weighted golden sets, merge verdicts, CI artifacts | E, F | 7/7 | [Deep-dive 3](../interview/questions/00-deep-dives.md) |
| 19 | [observability-tracing](observability-tracing/README.md) — traces, percentiles, token cost, SLOs | F | 7/7 | [Deep-dive 5](../interview/questions/00-deep-dives.md) |
| 20 | [injection-defense](injection-defense/README.md) — attack corpus vs. three layers, containment accounting | G | 7/7 | [Deep-dive 4](../interview/questions/00-deep-dives.md) |

**154/154 tests passing** at last full run (`python3 labs/run_tests.py`).

## How to work a lab

1. Read the lab's README — the problem, the worked example, the edge cases the tests will grade.
2. Implement `starter.py`. **Do not open `solution.py` yet.**
3. Run the tests; read the failure messages — they are written to teach.
4. Stuck? The README's progressive hints nudge without solving.
5. Only after your own attempt passes (or you've genuinely exhausted your ideas): compare with `solution.py`, then re-solve from a blank starter the next day — spaced repetition applies to code too.
6. Answer the **Interview follow-ups** in the README out loud, in 60 seconds each. That is the actual interview.

## Conventions every lab follows

- `starter.py` — deliberately incomplete, with the full contract in the docstring; **incomplete code is always the learner's file and is labeled as such.**
- `tests.py` — plain-assert tests runnable standalone or via the runner; no external dependencies; fixtures are small, synthetic, and provenance-documented.
- `solution.py` — the reference; the runner validates it so it can never silently rot.
- No credentials, no personal data, no network calls, no paid APIs anywhere.
- Every README ends with **Complexity & trade-offs** and **Provenance** — the two sections an interviewer will ask about anyway.

## Run everything

```bash
python3 labs/run_tests.py            # all labs
python3 labs/run_tests.py attention-softmax   # one lab
```

Exit code 0 only when every test passes — safe for CI (see the site build's quality gate).

<!-- nav-footer -->
---

*Open the [interactive site index](https://adilshamim8.github.io/AI-Engineering/) — every note, course, and guide in this repository on one page.*
