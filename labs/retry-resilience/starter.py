"""Lab 4 starter — resilient LLM client wrapper (no real API, deterministic mock)."""
import random
import time


class MockLLMClient:
    """Deterministic mock provider for tests. Given to you — do not modify.

    Fails with TRANSIENT errors (retryable) for the first `fail_first` calls,
    then succeeds with a fixed response. Records every attempt for assertions.
    """

    TRANSIENT = "transient"    # 429/500/503-like: retry
    PERMANENT = "permanent"     # 400/401/403-like: never retry
    OK = "ok"

    def __init__(self, fail_first=2, error_kind=TRANSIENT, response="MODEL ANSWER"):
        self.fail_first = fail_first
        self.error_kind = error_kind
        self.response = response
        self.attempts = 0

    def complete(self, prompt):
        self.attempts += 1
        if self.attempts <= self.fail_first:
            raise MockProviderError(self.error_kind,
                                    f"simulated {self.error_kind} failure")
        return self.response


class MockProviderError(Exception):
    def __init__(self, kind, message):
        super().__init__(message)
        self.kind = kind


def retry_with_backoff(client, prompt, *, max_retries=3, base_delay=0.01,
                       max_delay=0.05, sleeper=None, classify=None):
    """Call client.complete(prompt) with retry, backoff, and jitter.

    Args:
        sleeper: injectable sleep(seconds) — tests pass a recorder so no real
                 time passes. Default: time.sleep.
        classify: fn(err) -> 'transient' | 'permanent'. Given in tests.

    Rules:
      - retry ONLY transient errors, at most max_retries times.
      - delay = min(max_delay, base_delay * 2**attempt) * random.uniform(0.5, 1.0)
        — full jitter, capped. Use the injected rng if provided (tests do).
      - permanent errors raise immediately (no retries consumed).
      - exhausted retries -> raise the last error.
      - return the successful response string.
    """
    raise NotImplementedError
