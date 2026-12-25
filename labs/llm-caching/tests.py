"""Lab 15 tests — caching: exact keys, TTL, tenancy, semantic threshold."""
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


PARAMS = {"temperature": 0.7}


def test_exact_key_normalizes_whitespace():
    m = _load()
    k1 = m.exact_key("m", "What is the refund   policy?", PARAMS)
    k2 = m.exact_key("m", "what is the refund policy?", PARAMS)
    assert k1 == k2, "normalization must collapse case/whitespace/punct"


def test_exact_key_separates_model_and_params():
    m = _load()
    base = m.exact_key("m", "prompt", {"temperature": 0.7})
    assert m.exact_key("other", "prompt", {"temperature": 0.7}) != base
    assert m.exact_key("m", "prompt", {"temperature": 1.0}) != base
    # param order must not matter
    assert (m.exact_key("m", "p", {"a": 1, "b": 2}) ==
            m.exact_key("m", "p", {"b": 2, "a": 1}))


def test_cache_hit_saves_llm_call():
    m = _load()
    llm, cache = m.MockLLM(), m.ResponseCache()
    a1, hit1 = m.cached_complete(llm, cache, "m", "refund policy", PARAMS,
                                 "tenant-a", now=100)
    a2, hit2 = m.cached_complete(llm, cache, "m", "refund policy", PARAMS,
                                 "tenant-a", now=200)
    assert hit1 is False and hit2 is True
    assert a1 == a2 and llm.calls == 1


def test_ttl_expiry_forces_refetch():
    m = _load()
    llm, cache = m.MockLLM(), m.ResponseCache()
    m.cached_complete(llm, cache, "m", "q", PARAMS, "t", now=0, ttl=100)
    _, hit_before = m.cached_complete(llm, cache, "m", "q", PARAMS, "t",
                                      now=99)
    _, hit_after = m.cached_complete(llm, cache, "m", "q", PARAMS, "t",
                                     now=101)
    assert hit_before is True and hit_after is False
    assert llm.calls == 2


def test_tenant_isolation_never_leaks():
    m = _load()
    llm, cache = m.MockLLM(), m.ResponseCache()
    m.cached_complete(llm, cache, "m", "shared question", PARAMS,
                      "tenant-a", now=0)
    ans_b, hit_b = m.cached_complete(llm, cache, "m", "shared question",
                                     PARAMS, "tenant-b", now=1)
    assert hit_b is False, "tenant B must NOT read tenant A's entry"
    assert llm.calls == 2


def test_semantic_reuse_above_threshold():
    m = _load()
    llm, cache = m.MockLLM(), m.ResponseCache()
    store, vec = [], lambda p: {w: 1 for w in p.lower().split()}

    def go(prompt, now):
        return m.cached_complete(llm, cache, "m", prompt, PARAMS, "t",
                                 now=now, use_semantic=True, store=store,
                                 vector_of=vec)

    # verified: 27-token near-duplicate (1 word differs) -> cos = 0.9630
    # >= 0.95 -> reuse; unrelated prompt -> miss
    base = ("what is the official company policy on returning a damaged "
            "electronic item that was purchased during a seasonal winter "
            "sale event with the original receipt attached")
    near = base.replace("winter", "summer")
    go(base, 0)
    _, hit = go(near, 10)
    assert hit is True, "27-token near-duplicate (cos=0.963) must reuse"
    _, miss = go("totally different question about invoices", 20)
    assert miss is False


def test_semantic_miss_below_threshold():
    m = _load()
    llm, cache = m.MockLLM(), m.ResponseCache()
    store, vec = [], lambda p: {w: 1 for w in p.lower().split()}

    def go(prompt, now):
        return m.cached_complete(llm, cache, "m", prompt, PARAMS, "t",
                                 now=now, use_semantic=True, store=store,
                                 vector_of=vec)

    go("how do I get a refund for a damaged item", 0)
    _, hit = go("how do I get a refund for a new item", 10)
    # cos over bag-of-words: differs by 1 of 9 tokens -> ~0.94 < 0.97: miss
    assert hit is False, "below threshold must NOT reuse"


def test_cosine_edge_cases():
    m = _load()
    assert m.cosine({}, {"a": 1}) == 0.0
    assert m.cosine({"a": 1}, {"a": 1}) == 1.0
    assert abs(m.cosine({"a": 1, "b": 1}, {"a": 1}) - 0.70710678) < 1e-6


def test_high_threshold_not_infinite_loop():
    """The 0.97 threshold exists BECAUSE near-hits can be wrong answers
    (deep-dive 1's false-positive-hit trap): a one-token change in a
    yes/no question flips the answer. Grade: similarity 0.94-ish stays a
    miss even after many entries accumulate."""
    m = _load()
    llm, cache = m.MockLLM(), m.ResponseCache()
    store, vec = [], lambda p: {w: 1 for w in p.lower().split()}
    yes_q = "can I return an item bought during a sale with tags attached"
    no_q = "can I return an item bought during a sale without tags attached"
    for i, q in enumerate([yes_q, no_q, yes_q, no_q]):
        m.cached_complete(llm, cache, "m", q, PARAMS, "t", now=i,
                          use_semantic=True, store=store, vector_of=vec)
    # the two variants must NEVER alias to one entry (12 tokens differ by 1)
    assert llm.calls == 2, f"must be exactly 2 calls (each variant), got {llm.calls}"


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
