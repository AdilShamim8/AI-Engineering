"""Lab 4 tests — retry semantics against the deterministic mock provider."""
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)

from starter import MockLLMClient, MockProviderError  # noqa: E402


def _load():
    if os.path.exists(os.path.join(HERE, "solution.py")):
        import solution
        return solution
    import starter
    return starter


class FakeSleeper:
    """Records sleep durations; advances no clock."""

    def __init__(self):
        self.calls = []

    def __call__(self, seconds):
        self.calls.append(seconds)


class FakeRng:
    def __init__(self, factor=0.75):
        self.factor = factor

    def uniform(self, a, b):
        return a + (b - a) * self.factor


def test_retries_transient_then_succeeds():
    m = _load()
    client = MockLLMClient(fail_first=2, error_kind=MockLLMClient.TRANSIENT)
    sleeper = FakeSleeper()
    out = m.retry_with_backoff(client, "hello", base_delay=0.01,
                               max_delay=0.05, sleeper=sleeper, rng=FakeRng())
    assert out == "MODEL ANSWER"
    assert client.attempts == 3, "2 failures + 1 success"
    assert len(sleeper.calls) == 2, "slept exactly twice"


def test_backoff_is_exponential_and_capped():
    m = _load()
    client = MockLLMClient(fail_first=4, error_kind=MockLLMClient.TRANSIENT)
    sleeper = FakeSleeper()
    m.retry_with_backoff(client, "x", base_delay=1.0, max_delay=4.0,
                         max_retries=5, sleeper=sleeper, rng=FakeRng())
    # base 1.0: delays before attempts 1..4 -> 2,4,4 (capped),4  * 0.75 factor band
    for got in sleeper.calls:
        assert got <= 4.0 * 1.0, f"cap violated: {got}"
        assert got >= 1.0 * 0.5, f"below jitter floor: {got}"
    assert sleeper.calls[1] >= sleeper.calls[0], "backoff must not shrink"


def test_permanent_errors_raise_immediately():
    m = _load()
    client = MockLLMClient(fail_first=3, error_kind=MockLLMClient.PERMANENT)
    try:
        m.retry_with_backoff(client, "x")
        raise AssertionError("permanent error must raise")
    except MockProviderError as e:
        assert e.kind == "permanent"
    assert client.attempts == 1, f"no retries allowed, got {client.attempts}"


def test_exhausted_retries_raises_last_error():
    m = _load()
    client = MockLLMClient(fail_first=99, error_kind=MockLLMClient.TRANSIENT)
    sleeper = FakeSleeper()
    try:
        m.retry_with_backoff(client, "x", max_retries=3,
                              base_delay=0.001, max_delay=0.002,
                              sleeper=sleeper, rng=FakeRng())
        raise AssertionError("exhausted retries must raise")
    except MockProviderError as e:
        assert e.kind == "transient"
    assert client.attempts == 4, "1 initial + 3 retries"


def test_zero_retries_means_one_attempt():
    m = _load()
    client = MockLLMClient(fail_first=1, error_kind=MockLLMClient.TRANSIENT)
    try:
        m.retry_with_backoff(client, "x", max_retries=0,
                              sleeper=FakeSleeper(), rng=FakeRng())
        raise AssertionError("should raise with max_retries=0")
    except MockProviderError:
        assert client.attempts == 1


def run_all():
    tests = [(n, f) for n, f in sorted(globals().items())
             if n.startswith("test_") and callable(f)]
    passed = 0
    for name, fn in tests:
        try:
            fn()
            print(f"  PASS {name}")
            passed += 1
        except NotImplementedError:
            print(f"  TODO {name} (starter not implemented)")
        except Exception as e:
            print(f"  FAIL {name}: {e}")
    print(f"{passed}/{len(tests)} passed")
    return passed == len(tests)


if __name__ == "__main__":
    sys.exit(0 if run_all() else 1)
