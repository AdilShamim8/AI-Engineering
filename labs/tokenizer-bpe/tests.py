"""Lab 9 tests — BPE training, encoding, round-trip, determinism, OOV."""
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)

CORPUS = "low low low lower newest newest newest newest newest widest"


def _load():
    if os.path.exists(os.path.join(HERE, "solution.py")):
        import solution
        return solution
    import starter
    return starter


def test_merge_table_exact():
    m = _load()
    merges = m.train_bpe(CORPUS, 6)
    # hand-derived: pairs counted within words, weighted by word counts.
    # words: low x3, lower x1, newest x5, widest x1
    # step1: (e,s) in newest x5 -> merge -> "es" ... derive exactly:
    expected = [("e", "s"), ("es", "t"), ("e", "w"), ("ew", "est"),
                ("n", "ewest"), ("l", "o")]
    assert merges == expected, f"got {merges}"


def test_merge_order_and_stopping():
    m = _load()
    # more merges than learnable pairs -> stop cleanly, no infinite loop
    merges = m.train_bpe("ab ab", 10)
    assert merges == [("a", "b")], merges
    # zero merges -> empty table
    assert m.train_bpe(CORPUS, 0) == []


def test_no_repeated_pairs_stops():
    m = _load()
    merges = m.train_bpe("abcdef ghijkl", 5)
    assert merges == [], "no pair appears twice -> no merges learnable"


def test_encode_applies_learned_order():
    m = _load()
    merges = m.train_bpe(CORPUS, 6)
    # hand-verified encodings for the pinned merge table; spaces appear
    # as their own tokens (they separate words and must survive round-trip)
    toks = m.encode("newest widest", merges)
    assert toks == ["newest", " ", "w", "i", "d", "est"], toks
    toks2 = m.encode("low lower", merges)
    assert toks2 == ["lo", "w", " ", "lo", "w", "e", "r"], toks2


def test_encode_oov_stays_atomic():
    m = _load()
    merges = m.train_bpe(CORPUS, 6)
    toks = m.encode("qq zz", merges)
    assert toks == ["q", "q", " ", "z", "z"], toks  # unknown chars pass through


def test_round_trip_exact():
    m = _load()
    merges = m.train_bpe(CORPUS, 6)
    for text in ["low low lower newest widest", "a  b", "x", "",
                 "  leading", "trailing  ", "w i d est"]:
        assert m.decode(m.encode(text, merges)) == text, repr(text)


def test_determinism_ties():
    m = _load()
    # construct a corpus where two pairs tie at count 2:
    # "ab cd" x2 gives (a,b)=2 and (c,d)=2 -> lexicographic winner (a,b)
    merges = m.train_bpe("ab cd ab cd", 2)
    assert merges[0] == ("a", "b"), f"tie must resolve lexicographically: {merges}"


def test_compression_direction():
    m = _load()
    text = "newest newest newest newest newest"
    raw = len(text.replace(" ", ""))
    toks = m.encode(text, m.train_bpe(CORPUS, 6))
    assert len(toks) < raw, "merges must shorten the sequence"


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
