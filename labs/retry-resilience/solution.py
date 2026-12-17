"""Lab 4 reference solution — retry with exponential backoff, full jitter."""
import random
import time

from starter import MockProviderError  # noqa: F401  (re-exported for tests)


def retry_with_backoff(client, prompt, *, max_retries=3, base_delay=0.01,
                       max_delay=0.05, sleeper=None, rng=None, classify=None):
    sleeper = sleeper or time.sleep
    rng = rng or random
    classify = classify or (lambda e: e.kind)
    attempt = 0
    last_err = None
    while attempt <= max_retries:
        try:
            return client.complete(prompt)
        except MockProviderError as e:
            last_err = e
            if classify(e) != "transient":
                raise
            attempt += 1
            if attempt > max_retries:
                raise
            delay = min(max_delay, base_delay * (2 ** attempt))
            sleeper(delay * rng.uniform(0.5, 1.0))
    raise last_err
