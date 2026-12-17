"""Lab 5 tests — SSE parsing: deltas, stops, caps, aborts, malformed skips."""
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)


def _load():
    if os.path.exists(os.path.join(HERE, "solution.py")):
        import solution
        return solution
    import starter
    return starter


def _d(text):
    import json as _json
    payload = _json.dumps({"type": "content_block_delta", "delta": {"text": text}})
    return "data: " + payload


def test_plain_stream_concatenates():
    m = _load()
    events = [_d("Hel"), _d("lo wor"), _d("ld"),
              'data: {"type": "usage", "usage": {"input_tokens": 12, "output_tokens": 3}}',
              "data: [DONE]"]
    out = m.parse_sse_stream(events)
    assert out["text"] == "Hello world", out["text"]
    assert out["stopped"] == "end"
    assert out["usage"]["input_tokens"] == 12 and out["usage"]["output_tokens"] == 3


def test_comments_ignored_and_done_ends():
    m = _load()
    events = [": keep-alive", _d("a"), ": ping", "data: [DONE]", _d("never")]
    out = m.parse_sse_stream(events)
    assert out["text"] == "a", "post-DONE delta must not be consumed"
    assert out["stopped"] == "end"


def test_stop_sequence_cuts_text():
    m = _load()
    events = [_d("Answer: 42."), _d(" END"), _d(" extra"), "data: [DONE]"]
    out = m.parse_sse_stream(events, stop_sequences=[" END"])
    assert out["text"] == "Answer: 42.", out["text"]
    assert out["stopped"] == "stop", out["stopped"]


def test_max_tokens_cuts_and_truncates():
    m = _load()
    events = [_d("0123456789"), _d("ABCDEFGHIJ"), "data: [DONE]"]
    out = m.parse_sse_stream(events, max_output_tokens=12)
    assert out["text"] == "0123456789AB", out["text"]
    assert out["stopped"] == "length"


def test_abort_marker_beats_everything():
    m = _load()
    events = [_d("part"), "event: aborted", _d("ignored")]
    out = m.parse_sse_stream(events)
    assert out["text"] == "part"
    assert out["stopped"] == "aborted", out["stopped"]


def test_malformed_json_skipped_not_fatal():
    m = _load()
    events = ["data: {not json", _d("ok"), "data: [DONE]"]
    out = m.parse_sse_stream(events)
    assert out["text"] == "ok"
    assert out["skipped_events"] == 1, out["skipped_events"]


def test_first_token_latency_index():
    m = _load()
    events = [": ping", 'data: {"type": "usage", "usage": {}}', _d("Hi"), _d("!!"), "data: [DONE]"]
    assert m.sse_first_token_latency(events) == 3
    assert m.sse_first_token_latency(["data: [DONE]"]) is None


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
