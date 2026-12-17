# Lab 5 — SSE Token Streaming: Parse, Cap, Stop, Abort

> Part of [the interview coding labs](../README.md) · Competency F · 40–60 minutes · CPU only · standard library, no network.

## The problem

Streaming is how every chat product feels fast — and "parse the SSE stream" is a frequent live-coding exercise because it combines JSON handling, stateful accumulation, and edge cases that interviewers can probe endlessly. You implement the exact loop a production frontend runs: consume `data:` events, concatenate text deltas, ignore comments, respect a token cap and stop sequences, handle `[DONE]` and client aborts, skip malformed events instead of dying — and report a first-token-latency index, the streaming analog of TTFT.

## The provider contract (fixture, given)

```
data: {"type": "content_block_delta", "delta": {"text": "Hel"}}     ← a text delta
data: {"type": "usage", "usage": {"input_tokens": 12, "output_tokens": 3}}
data: [DONE]                                                          ← end of stream
: keep-alive                                                          ← comment, ignore
event: aborted                                                        ← client gave up
```

Mirrors the shape of real streaming APIs (OpenAI/Anthropic style); fixture lines are written for this repository — original, no provider text copied.

## Input / output requirements

In `starter.py`:

1. `parse_sse_stream(events, *, max_output_tokens=None, stop_sequences=())` →
   `dict(text=…, usage=…|None, stopped='end'|'stop'|'length'|'aborted', skipped_events=…)`
   - `max_output_tokens` counts **characters** of emitted text; on hitting the cap, cut and return `stopped='length'` — do not consume further events.
   - Any `stop_sequence` appearing in accumulated text: cut at the *first* occurrence, `stopped='stop'`.
   - `event: aborted` → return immediately with `stopped='aborted'` and the text so far.
   - Malformed JSON: count it in `skipped_events`, keep going — a stream must not die mid-answer.
2. `sse_first_token_latency(events)` → 1-based index of the first text-carrying event, `None` if none.

## Edge cases the tests cover

- Post-`[DONE]` deltas must never be consumed (the stream is over when it says so).
- Comments interleaved anywhere; usage event carried into the result.
- Stop-sequence text split **across two deltas** (the classic real-world case — checking only the latest delta misses it; you must check the accumulated text).
- Abort beats everything: later events ignored.
- Malformed JSON skipped and counted, no exception.
- TTFT index skips comments and usage-only events.

## Progressive hints

<details><summary>Hint 1 — accumulate, then inspect</summary>

Stop sequences and the length cap are properties of the *accumulated* text, not of the individual delta. Append first, then check the whole string — that's also why the stop sequence must be searched with `find` on the full buffer.

</details>
<details><summary>Hint 2 — early returns are the state machine</summary>

Every terminal condition (`[DONE]`, abort, cap, stop hit) is an immediate `return` with the reason code. If your loop "keeps going and checks at the end," you'll consume post-DONE events and fail `test_comments_ignored_and_done_ends`.

</details>
<details><summary>Hint 3 — events ≠ lines</summary>

Each *event* may contain several lines. Split lines inside the loop; treat `:`-prefixed lines as comments anywhere they appear.

</details>

## Reference solution & tests

```bash
python3 labs/run_tests.py streaming-sse
```

(Development note: the reference solution passed its first run; the *test helper* here originally generated Python-repr strings instead of valid JSON — found and fixed by running the suite. Both artifacts are committed in their corrected forms; the incident is retained in this README as a reminder that fixtures are code too.)

## Interview follow-ups

1. "Why is TTFT the metric, not total time?" (Perceived latency follows first paint of the answer — a 400ms first token with slow tail feels faster than 900ms all-at-once; deep-dive [5](../../interview/questions/00-deep-dives.md).)
2. "The stream dies mid-generation — what now?" (Partial text exists; blanket retry re-bills the whole answer. Resume is provider-dependent; the general answer is idempotent request keys and surfacing partials honestly.)
3. "Where's the injection risk in a stream?" (Streamed text can contain the same payloads as any model output; filters run on the stream chunk-wise, which is why output guards must handle split payloads — the same cross-delta bug in reverse.)

## Complexity & Trade-offs

O(total characters) time, O(accumulated text) memory — the unavoidable one-buffer reality that also motivates production parsers to yield deltas upward instead of buffering (memory-flat streaming). Worth saying in interviews: this lab models the *protocol state machine*; real servers additionally backpressure (pause reading when the client is slow).

## Provenance

Original exercise, contract fixture, and tests written for this repository (November 2026). The SSE framing follows the WHATWG SSE specification's event-stream grammar (comment lines, `data:` fields, event dispatch).
