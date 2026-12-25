"""Lab 12 tests — parse, validate, repair, pipeline on the ten fixtures."""
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)

SCHEMA = {
    "type": "object",
    "required": ["name", "email"],
    "properties": {
        "name": {"type": "string"},
        "age": {"type": "integer", "minimum": 0},
        "email": {"type": "string", "pattern": r"[^@]+@[^@]+\.[^@]+"},
        "tags": {"type": "array", "items": {"type": "string"}},
        "score": {"type": "number"},
        "active": {"type": "boolean"},
    },
}

FIXTURES = {
    "clean": '{"name": "Ada", "email": "ada@corp.example", "age": 36}',
    "fenced": '```json\n{"name": "Ada", "email": "ada@corp.example"}\n```',
    "prose": "Sure! Here's the JSON you asked for:\n"
             '{"name": "Ada", "email": "ada@corp.example"}',
    "string_age": '{"name": "Ada", "email": "ada@corp.example", "age": "42"}',
    "neg_age": '{"name": "Ada", "email": "ada@corp.example", "age": -1}',
    "missing_email": '{"name": "Ada"}',
    "extra_key": '{"name": "Ada", "email": "ada@corp.example", "nickname": "A"}',
    "bad_array_item": '{"name": "Ada", "email": "ada@corp.example", "tags": ["x", 7, "y"]}',
    "malformed": '{"name": }',
    "truncated": '{"name": "Al',
}


def _load():
    if os.path.exists(os.path.join(HERE, "solution.py")):
        import solution
        return solution
    import starter
    return starter


def _has(violations, fragment):
    return any(fragment in v for v in violations)


def test_parse_clean_fence_prose():
    m = _load()
    for key in ("clean", "fenced", "prose"):
        obj = m.parse_model_output(FIXTURES[key])
        assert obj["name"] == "Ada", (key, obj)
    assert m.parse_model_output(FIXTURES["clean"])["age"] == 36


def test_parse_rejects_garbage():
    m = _load()
    for key in ("malformed", "truncated"):
        try:
            m.parse_model_output(FIXTURES[key])
            raise AssertionError(f"{key} must raise OutputParseError")
        except Exception as e:
            # OutputParseError or the starter's equivalent
            assert type(e).__name__ == "OutputParseError", f"{key}: {type(e).__name__}"


def test_validate_clean_object():
    m = _load()
    assert m.validate(m.parse_model_output(FIXTURES["clean"]), SCHEMA) == []


def test_validate_catches_each_failure_type():
    m = _load()
    v = m.validate(m.parse_model_output(FIXTURES["string_age"]), SCHEMA)
    assert _has(v, "$.age"), v
    v = m.validate(m.parse_model_output(FIXTURES["neg_age"]), SCHEMA)
    assert _has(v, "minimum"), v
    v = m.validate(m.parse_model_output(FIXTURES["missing_email"]), SCHEMA)
    assert _has(v, "$.email") and _has(v, "required"), v
    v = m.validate(m.parse_model_output(FIXTURES["bad_array_item"]), SCHEMA)
    assert any("tags[1]" in x for x in v), v  # path must include the index


def test_repair_coerces_lossless_int():
    m = _load()
    obj = m.parse_model_output(FIXTURES["string_age"])
    fixed, remaining = m.repair(obj, m.validate(obj, SCHEMA), SCHEMA)
    assert fixed["age"] == 42 and remaining == [], (fixed, remaining)


def test_repair_drops_unknown_key_and_bad_item():
    m = _load()
    obj = m.parse_model_output(FIXTURES["extra_key"])
    fixed, remaining = m.repair(obj, m.validate(obj, SCHEMA), SCHEMA)
    assert "nickname" not in fixed and remaining == [], (fixed, remaining)

    obj = m.parse_model_output(FIXTURES["bad_array_item"])
    fixed, remaining = m.repair(obj, m.validate(obj, SCHEMA), SCHEMA)
    assert fixed["tags"] == ["x", "y"], fixed["tags"]
    assert remaining == [], remaining


def test_repair_refuses_unfixable():
    m = _load()
    obj = m.parse_model_output(FIXTURES["missing_email"])
    fixed, remaining = m.repair(obj, m.validate(obj, SCHEMA), SCHEMA)
    assert _has(remaining, "required"), "missing required key must survive"
    # lossy coercion refused:
    v = m.validate({"age": "42.5"}, SCHEMA)
    fixed, remaining = m.repair({"age": "42.5"}, v, SCHEMA)
    assert _has(remaining, "$.age"), '"42.5" -> int is lossy; must not coerce'
    # minimum violation on a real number is not mechanically fixable
    obj = m.parse_model_output(FIXTURES["neg_age"])
    fixed, remaining = m.repair(obj, m.validate(obj, SCHEMA), SCHEMA)
    assert _has(remaining, "minimum"), "must not silently clamp -1 to 0"


def test_repair_budget_respected():
    m = _load()
    obj = m.parse_model_output(FIXTURES["bad_array_item"])
    # one mechanical fix needed (drop item) + nothing else; budget 1 works
    fixed, remaining = m.repair(obj, m.validate(obj, SCHEMA), SCHEMA, max_repairs=1)
    assert fixed["tags"] == ["x", "y"], fixed["tags"]
    # string_age + extra_key would need 2 fixes; budget 1 leaves one violation
    both = '{"name": "Ada", "email": "ada@corp.example", "age": "42", "nickname": "A"}'
    obj = m.parse_model_output(both)
    fixed, remaining = m.repair(obj, m.validate(obj, SCHEMA), SCHEMA, max_repairs=1)
    assert len(remaining) == 1, f"budget=1 must leave exactly one: {remaining}"


def test_pipeline_end_to_end():
    m = _load()
    assert m.pipeline(FIXTURES["clean"], SCHEMA)["name"] == "Ada"
    assert m.pipeline(FIXTURES["string_age"], SCHEMA)["age"] == 42
    assert m.pipeline(FIXTURES["prose"], SCHEMA)["email"] == "ada@corp.example"
    try:
        m.pipeline(FIXTURES["missing_email"], SCHEMA)
        raise AssertionError("missing required key must fail the pipeline")
    except Exception as e:
        assert getattr(e, "violations", None) is not None or \
            type(e).__name__ == "OutputValidationError"


def test_input_never_mutated_by_repair():
    m = _load()
    obj = m.parse_model_output(FIXTURES["extra_key"])
    snapshot = dict(obj)
    m.repair(obj, m.validate(obj, SCHEMA), SCHEMA)
    assert obj == snapshot, "repair must not mutate its input"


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
