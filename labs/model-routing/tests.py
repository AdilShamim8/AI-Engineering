"""Lab 14 tests — routing classification, strategies, cascade billing."""
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)

from starter import MODELS  # noqa: E402


def _load():
    if os.path.exists(os.path.join(HERE, "solution.py")):
        import solution
        return solution
    import starter
    return starter


def approx(a, b, tol=1e-6):
    return abs(a - b) <= tol


def test_classifier_tiers():
    m = _load()
    assert m.classify_task("Extract the total from this invoice.") == 1
    assert m.classify_task("Compare these two refund policies in a table.") == 2
    assert m.classify_task("Why does the model fail on long inputs?") == 3
    assert m.classify_task("Design a system that handles 10k requests.") == 3
    assert m.classify_task("word " * 130) == 3          # long -> 3
    assert m.classify_task("word " * 50) == 2           # 40-120 words -> 2
    assert m.classify_task("word " * 10) == 1


def test_route_cheapest_adequate():
    m = _load()
    assert m.route("Extract the total.", "cheapest_adequate") == ["nano"]
    assert m.route("Compare policies.", "cheapest_adequate") == ["small"]
    assert m.route("Why does this fail?", "cheapest_adequate") == ["large"]


def test_route_cheap_first_appends_fallbacks():
    m = _load()
    plan = m.route("Extract the total.", "cheap_first")
    assert plan[0] == "nano" and "small" in plan and "large" in plan
    assert plan == ["nano", "small", "large"], plan
    plan2 = m.route("Compare policies.", "cheap_first")
    assert plan2 == ["small", "large"], plan2


def test_estimate_cost_cascade_billing():
    m = _load()
    # plan [nano, small, large], 1000 in / 500 out: nano+small pay input
    # only; large pays in+out
    expected = (1000 / 1000 * 0.0002 + 1000 / 1000 * 0.002
                + 1500 / 1000 * 0.02)
    assert approx(m.estimate_cost(["nano", "small", "large"], 1000, 500),
                  expected)


def test_estimate_cost_single_model():
    m = _load()
    assert approx(m.estimate_cost(["large"], 2000, 1000),
                  3000 / 1000 * 0.02)


def test_cascade_success_on_first_model():
    m = _load()
    out = m.run_cascade("Extract the total.", 2000, 500, tier_of_prompt=1)
    assert out["succeeded"] and out["models_tried"] == ["nano"], out
    assert approx(out["cost"], 2500 / 1000 * 0.0002), out


def test_cascade_recovers_from_misclassification():
    m = _load()
    # classifier said tier 1 (nano), TRUE tier is 2: cascade pays for the
    # failed attempt then succeeds on small
    out = m.run_cascade("Extract the total from this invoice.", 2000, 500,
                        tier_of_prompt=2)
    assert out["succeeded"], out
    assert out["models_tried"] == ["nano", "small"], out
    expected = 2000 / 1000 * 0.0002 + 2500 / 1000 * 0.002
    assert approx(out["cost"], expected), out


def test_cascade_gives_up_at_top():
    m = _load()
    # true tier 4 exceeds every ceiling: all tried, none succeed, no output billed
    out = m.run_cascade("anything", 1000, 500, tier_of_prompt=4)
    assert not out["succeeded"] and len(out["models_tried"]) == 3, out
    assert approx(out["cost"], 1000 / 1000 * (0.0002 + 0.002 + 0.02)), out


def test_cascade_cost_never_exceeds_worst_case():
    """The cascade's worst case costs MORE than calling large directly —
    the honest trade-off, computed: you pay for failed attempts."""
    m = _load()
    cascade = m.run_cascade("Explain why this breaks.", 1000, 500,
                            tier_of_prompt=3)
    direct = m.estimate_cost(["large"], 1000, 500)
    assert cascade["models_tried"] == ["nano", "small", "large"]
    assert cascade["cost"] > direct, \
        "worst-case cascade must honestly exceed direct routing"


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
