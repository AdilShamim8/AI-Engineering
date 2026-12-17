"""Lab 7 tests — chunking, similarity, ranking, and the recall@k payoff."""
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)

# Synthetic 40-word "policy doc": no external data, deterministic.
DOC = ("refund policy damaged items purchased during a sale require inspection "
       "before refund approval the refund window is thirty days from delivery "
       "damaged items bought at full price follow the standard window "
       "exceptions require manager approval in writing with the receipt")
assert len(DOC.split()) == 40, len(DOC.split())


def _load():
    if os.path.exists(os.path.join(HERE, "solution.py")):
        import solution
        return solution
    import starter
    return starter


def approx(a, b, tol=1e-9):
    return abs(a - b) <= tol


def test_chunk_shapes_and_overlap():
    m = _load()
    chunks = m.chunk_by_words(DOC, size=10, overlap=2)
    assert [len(c) for c in chunks] == [10, 10, 10, 10, 8], \
        f"40 words, step 8 -> starts 0,8,16,24,32: {list(map(len, chunks))}"
    # each subsequent chunk starts 8 words after the previous one
    assert chunks[1][:2] == chunks[0][-2:], "overlap must repeat the previous tail"
    total_words = sum(len(c) for c in chunks)
    assert total_words == 40 + 2 * (len(chunks) - 1), "overlaps double-count"


def test_last_chunk_short_and_exact_fit():
    m = _load()
    chunks = m.chunk_by_words("a b c d e", size=2, overlap=0)
    assert [len(c) for c in chunks] == [2, 2, 1]
    exact = m.chunk_by_words("a b c d", size=2, overlap=0)
    assert [len(c) for c in exact] == [2, 2], "exact fit must not emit a tail"


def test_invalid_params_raise():
    m = _load()
    for size, overlap in [(0, 0), (5, 5), (3, 3), (2, 2)]:
        try:
            m.chunk_by_words("a b c", size, overlap)
            raise AssertionError(f"expected ValueError for size={size} overlap={overlap}")
        except ValueError:
            pass


def test_bag_of_words_deterministic():
    m = _load()
    b = m.bag_of_words("Refund refund REFUND; policy")
    assert b == {"refund": 3, "policy": 1}, b


def test_cosine_basics():
    m = _load()
    a = m.bag_of_words("refund policy")
    b = m.bag_of_words("refund policy")
    assert approx(m.cosine_similarity(a, b), 1.0)
    c = m.bag_of_words("damaged items")
    assert approx(m.cosine_similarity(a, c), 0.0)
    # order-independence: a doc vs its word-shuffled self
    d1 = m.bag_of_words("alpha beta gamma")
    d2 = m.bag_of_words("gamma beta alpha")
    assert approx(m.cosine_similarity(d1, d2), 1.0)
    # empty-safe
    assert m.cosine_similarity({}, {"x": 1}) == 0.0


def test_retrieve_finds_the_right_chunk():
    m = _load()
    chunks = m.chunk_by_words(DOC, size=10, overlap=2)
    hits = m.retrieve("refund window thirty days", chunks, k=3)
    top_idx = hits[0][0]
    assert " ".join(chunks[top_idx]).find("thirty") != -1, \
        f"top chunk should contain the answer: got chunk {top_idx}"
    assert len(hits) == 3
    # scores sorted descending, ties by index
    scores = [s for _, s in hits]
    assert scores == sorted(scores, reverse=True)


def test_k_larger_than_corpus():
    m = _load()
    chunks = m.chunk_by_words("a b c", size=1, overlap=0)
    hits = m.retrieve("a", chunks, k=10)
    assert len(hits) == len(chunks), "k > n returns all chunks"


def test_recall_at_k_end_to_end():
    m = _load()
    chunks = m.chunk_by_words(DOC, size=10, overlap=2)
    hits = m.retrieve("manager approval exceptions", chunks, k=3)
    ranked = [i for i, _ in hits]
    gold = [i for i, ch in enumerate(chunks)
            if "manager approval in writing" in " ".join(ch)]
    assert len(gold) == 1, f"exactly one gold chunk, got {gold}"
    # the retrieval test above guarantees gold in top-3; recall@k must reflect it
    assert m.recall_at_k(ranked, gold, 3) == 1.0
    assert m.recall_at_k(ranked, gold, 1) in (0.0, 1.0)  # depends on top-1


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
