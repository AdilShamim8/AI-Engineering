# Lab 19 — AI Observability: Traces, Percentiles, Token Accounting, SLOs

> Part of [the interview coding labs](../README.md) · Competency F · 30–45 minutes · CPU only · standard library. Implements the semantic vocabulary of OpenTelemetry (traces, spans, span attributes — see the [research log](../../research/external-research-log-2026-12-25.md)) over a deterministic synthetic request log; no dependency on the OTel library itself. Pairs with the [latency deep-dive](../../interview/questions/00-deep-dives.md) and [104's observability unit](../../104_LLMOps/3.%20Observability/README.md).

## Learning objectives

1. Compute the four numbers a production AI service is actually judged by: **p50/p95/p99 latency, token spend, timeout rate, retry rate** — from raw span data, no pandas.
2. See why **p95 ≠ average** on real-shaped data: two timeouts out of twelve traces drag p95 to the worst case (4,242ms) while the median sits at ~930ms — the exact reason SLOs are written on percentiles.
3. Write an SLO check that **collects all violations**, not just the first — a dashboard that stops at one failure hides the rest.

## Prerequisites

Sorting, basic stats definitions, dict/list traversal. Nearest-rank percentiles are defined for you (no interpolation — deterministic and explainable in an interview).

## Problem statement

The fixture: 12 synthetic traces, each with `retrieve` and `generate` spans (duration ms, tokens, status; one trace carries a retry marker inside a span attribute — the sneaky case). Implement:

1. `span_total_ms(trace)` — sum of span durations (spans are sequential).
2. `percentile(values, p)` — nearest-rank: sorted value at `ceil(p/100·n) − 1`.
3. `latency_report(traces)` — p50/p95/p99 of trace totals.
4. `token_report(traces)` — total tokens, estimated cost at the pinned synthetic price, per-trace average.
5. `error_report(traces)` — timeout rate (any span `timeout`), retry rate (any `retry_then_ok` **or** any span with `ms_retry`), worst trace id.
6. `slo_check(traces, *, p95_ms, timeout_max)` — meets/reasons with ALL violations collected.

## Deterministic fixture (verified numbers)

Totals span 915–4,242ms; the 1,500ms and 4,200ms generate-timeouts make **p95 = p99 = 4,242ms** while p50 ≈ 930ms — the percentile lesson in one dataset. Retry rate is 3/12 (t02's `ms_retry` attribute counts — markers can hide inside spans, which is itself the observability lesson: attribute-level inspection, not just status codes).

## Failure scenarios (graded)

- **Median-blindness:** p50 under 1s while p95 exceeds the SLO — the check must fail on the *tail*, and the tests assert both the number and the reason string.
- **Multi-violation collection:** a tight bar fails BOTH latency and timeout — the verdict must carry two reasons.
- **Attribute-hiding:** the retry inside t02's span attribute must not escape the retry rate (tests pin 3/12, not 2/12).
- **Generous bars pass clean** with empty reasons — the happy path stays open.

## Evaluation metrics

Exact percentiles, rates, cost to 1e-6, worst-trace identity, verdict booleans and reason lists.

## Reproduction commands

```bash
python3 labs/run_tests.py observability-tracing
```

## Expected learner deliverables

Working `starter.py`; a written answer to: *"Your dashboard shows 930ms median latency but users complain it's slow — what's your next query?"* (p95/p99 and timeout rate — this fixture *is* that situation; say the numbers.) And: *"Where do token costs concentrate in this log?"* (two timeout traces: 480 + 900 = 1,380 tokens billed for answers users never finished — timeouts are a cost line, not just a latency line).

## Interview connection

- "How would you instrument an LLM app?" — one trace per request; spans for retrieve/generate/stream with duration + tokens + status attributes; then exactly these reports.
- "Why p95, not average?" — averages hide tails; this dataset's average (~1,160ms) looks fine while p95 breaks the SLO.
- "What's the retry-vs-timeout distinction?" — retries are *recovered* failures (still worth alarming on), timeouts are *user-visible* ones; the report separates them and the SLO treats them differently.

## Troubleshooting

- **p95 wrong by one index:** nearest-rank uses `ceil` then −1; `int(p*n)` truncates and shifts low-index datasets.
- **Retry rate low:** you checked only top-level status strings — `ms_retry` is a span *attribute*; check `"ms_retry" in span`.
- **SLO passes when it shouldn't:** you compared `>=` where the bar is `above` — p95 equal to the bar is *meeting* it.

## Reference solution & tests

[solution.py](solution.py) · [tests.py](tests.py) — 7 tests. (Development note: the first test draft expected retry 2/12 and the suite caught the fixture's own `ms_retry` on t02 — attribute-level detection is the lesson the fixture was built to teach.)

## Provenance

Original exercise, synthetic log, and reports (December 2026). Span/trace/attribute semantics per OpenTelemetry's public documentation (opentelemetry.io/docs, inspected 2026-12-25 — see the research log); the price constant is synthetic and labeled as such.
