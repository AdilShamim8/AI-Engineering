# Lab 4 — Retry, Backoff & Error Classification (Deterministic Mock Provider)

> Part of [the interview coding labs](../README.md) · Competency F · 40–50 minutes · CPU only · no real API: a deterministic `MockLLMClient` simulates provider failures.

## The problem

"Wrap this model call with retries" is the most common production-coding interview task in AI engineering loops, and the bug surface is exactly what interviewers probe: retrying *permanent* errors, unbounded backoff, thundering-herd-friendly zero jitter, and lost last errors. Here you implement the client wrapper against a **deterministic mock** — the first `fail_first` calls raise simulated 429/500-style transient errors, then the mock succeeds — so tests assert exact attempt counts and sleep schedules with no network and no flakiness.

## Input / output requirements

Implement `retry_with_backoff(client, prompt, *, ...)` in `starter.py`:

- Retry **only transient** errors (`classify(err) == "transient"`), at most `max_retries` times; permanent errors raise on the first occurrence with zero retries consumed.
- Delay before retry *n*: `min(max_delay, base_delay · 2**n) · U(0.5, 1.0)` — exponential with **full jitter**, capped.
- Injected `sleeper` and `rng` keep tests deterministic (and show interviewers you test time-dependent code by *injection*, not by sleeping).
- Success → return the response. Exhausted → raise the **last** error (the caller must see the failure, not a generic one).

## The mock (given, do not modify)

`MockLLMClient(fail_first, error_kind, response)` records `attempts`; `MockProviderError.kind` distinguishes `transient` from `permanent`. `FakeSleeper`/`FakeRng` in the tests freeze time and randomness.

## Edge cases the tests cover

- 2 transient failures then success → exactly 3 attempts, 2 sleeps.
- Backoff monotonicity under a cap (`max_delay`) and jitter floor (`≥ 0.5×` band).
- A permanent error after a transient one still raises immediately (attempt counter must not be consumed by non-retried errors).
- `max_retries=0` → single attempt.
- Exhausted retries surface the *last* error object.

## Progressive hints

<details><summary>Hint 1 — classify before you retry</summary>

The retry decision is a *policy function* over the error. If your loop treats every exception as transient, `test_permanent_errors_raise_immediately` will count attempts and expose it.

</details>
<details><summary>Hint 2 — jitter has a floor and a cap</summary>

`U(0.5, 1.0)` multiplies the capped delay: never sleep more than `max_delay`, never less than half the nominal — the tests check both sides of the band, and `sleeper.calls[1] >= sleeper.calls[0]` checks the schedule doesn't shrink.

</details>
<details><summary>Hint 3 — off-by-one at the boundary</summary>

`max_retries=3` means 1 initial attempt + 3 retries = 4 total calls. `test_zero_retries_means_one_attempt` pins the other boundary. Write the loop so both fall out of the same inequality.

</details>

## Reference solution & tests

```bash
python3 labs/run_tests.py retry-resilience
```

## Interview follow-ups

1. "What breaks if you deploy this for 5,000 concurrent clients?" (Synchronized retry waves — jitter exists precisely to de-synchronize them; also provider rate limits: backoff must respect `Retry-After`.)
2. "Where does the circuit breaker plug in?" (Around this wrapper: fast retries for blips, the breaker for sustained outages — see the [coding drills](../../interview/questions/02-coding.md).)
3. "Why not retry streams the same way?" (A stream that dies mid-way may have emitted tokens; retrying re-generates and re-bills the whole thing — idempotency keys or resumable ranges, not blanket retry — see lab 5.)

## Complexity & trade-offs

O(1) state, O(attempts) calls; latency cost is `sum(delays) + attempts × RTT`. The trade-off to articulate: retries trade tail latency for success rate *only* on idempotent reads — for writes, make the operation idempotent first (idempotency key), or don't retry.

## Provenance

Original exercise, mock, and tests written for this repository (November 2026). Backoff/jitter patterns follow AWS Architecture Blog, "Exponential Backoff and Jitter" (Marc Brooker, 2015) — the canonical jitter reference — and the general provider guidance of respecting `Retry-After`.
