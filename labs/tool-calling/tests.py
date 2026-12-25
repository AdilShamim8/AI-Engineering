"""Lab 13 tests — the tool-calling loop: happy path, recovery, traps."""
import json
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)

from starter import MockModel, TOOLS, make_impls  # noqa: E402


def _load():
    if os.path.exists(os.path.join(HERE, "solution.py")):
        import solution
        return solution
    import starter
    return starter


WEATHER_SCRIPT = [
    {"type": "tool", "tool": "get_weather", "args": {"city": "Lisbon"}},
    {"type": "answer", "text": "It's 21C and windy in Lisbon"},
]
RECOVERY_SCRIPT = [
    {"type": "tool", "tool": "get_weather", "args": {"city": 123}},
    {"type": "tool", "tool": "get_weather", "args": {"city": "Lisbon"}},
    {"type": "answer", "text": "It's 21C and windy in Lisbon"},
]
LOOP_SCRIPT = [
    {"type": "tool", "tool": "lookup_order", "args": {"order_id": "A-100"}},
]


def test_happy_path_one_call():
    m = _load()
    model = MockModel(WEATHER_SCRIPT)
    out = m.run_loop(model, TOOLS, make_impls(), "weather?", max_turns=5)
    assert out["type"] == "answer" and out["text"].endswith("Lisbon"), out
    assert out["turns"] == 2 and len(out["calls"]) == 1, out
    obs = json.loads(out["observations"][0])
    assert obs["ok"] is True and obs["result"]["temp_c"] == 21, obs


def test_bad_args_recovery_loop():
    m = _load()
    model = MockModel(RECOVERY_SCRIPT)
    out = m.run_loop(model, TOOLS, make_impls(), "weather?", max_turns=6)
    assert out["type"] == "answer", out["calls"]
    assert out["turns"] == 3, out
    assert out["calls"][0][0] == "<rejected>", "first proposal must be rejected"
    assert out["calls"][1][0] == "get_weather", out["calls"]
    # the error observation the model saw must name the offending argument
    first_obs = json.loads(out["observations"][0])
    assert first_obs["ok"] is False and "city" in first_obs["error"], first_obs


def test_max_turns_cuts_loop_trap():
    m = _load()
    model = MockModel(LOOP_SCRIPT)
    out = m.run_loop(model, TOOLS, make_impls(), "orders?", max_turns=4)
    assert out["type"] == "max_turns", out["type"]
    assert out["turns"] == 4, out["turns"]
    assert len(out["calls"]) == 4, out["calls"]
    assert out["last_proposal"]["tool"] == "lookup_order"


def test_unknown_tool_observation():
    m = _load()
    model = MockModel([{"type": "tool", "tool": "rm_rf", "args": {}}])
    out = m.run_loop(model, TOOLS, make_impls(), "x", max_turns=1)
    obs = json.loads(out["observations"][0])
    assert obs["ok"] is False and "rm_rf" in obs["error"], obs


def test_tool_exception_becomes_error_observation():
    m = _load()
    model = MockModel([{"type": "tool", "tool": "boom", "args": {}}])
    out = m.run_loop(model, TOOLS, make_impls(), "x", max_turns=1)
    obs = json.loads(out["observations"][0])
    assert obs["ok"] is False and "kaboom" in obs["error"], obs
    assert obs["error_type"] == "RuntimeError", obs


def test_truncation_keeps_parseable_json():
    m = _load()
    long_result = "x" * 900
    obs = m.truncate_observation(long_result, 100)
    assert "truncated" in obs and len(obs) < 250, len(obs)
    parsed = json.loads(obs)  # must remain parseable
    assert "truncated" in str(parsed["result"])
    short = m.truncate_observation("fine", 100)
    assert json.loads(short) == {"ok": True, "result": "fine"} or short == "fine"


def test_validate_proposal_least_privilege():
    m = _load()
    name, args = m.validate_proposal(
        {"tool": "get_weather", "args": {"city": "Tokyo", "extra": 1}}, TOOLS)
    assert name == "get_weather" and "extra" not in args, args


def test_validate_proposal_messages():
    m = _load()
    for bad, fragment in [
        ("not a dict", "object"),
        ({"args": {}}, "tool"),
        ({"tool": "nope", "args": {}}, "nope"),
        ({"tool": "get_weather", "args": {"city": 5}}, "city"),
        ({"tool": "get_weather", "args": {}}, "city"),
    ]:
        try:
            m.validate_proposal(bad, TOOLS)
            raise AssertionError(f"must reject: {bad!r}")
        except Exception as e:
            assert fragment in str(e), (bad, str(e))


def test_answer_on_first_turn_no_tools():
    m = _load()
    model = MockModel([{"type": "answer", "text": "Paris"}])
    out = m.run_loop(model, TOOLS, make_impls(), "capital of France?", max_turns=3)
    assert out == dict(type="answer", text="Paris", turns=1,
                       calls=[], observations=[])


def test_observations_always_json_objects():
    m = _load()
    for script, n in [(WEATHER_SCRIPT, 1), (RECOVERY_SCRIPT, 2)]:
        model = MockModel(script)
        out = m.run_loop(model, TOOLS, make_impls(), "q", max_turns=6)
        for o in out["observations"]:
            assert isinstance(json.loads(o), dict), o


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
