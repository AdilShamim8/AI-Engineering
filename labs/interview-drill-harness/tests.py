"""Lab 16 tests — the interview drill harness (registry + reveal + filters).

These tests grade the HARNESS itself (Workstream D): registry integrity,
answer extraction from real banks, filter semantics, seeded shuffling,
and the never-store-answers property.
"""
import importlib.util
import json
import os
import random
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
DRILL_DIR = os.path.abspath(os.path.join(HERE, "..", "..", "interview", "drill"))


def _load_drill():
    spec = importlib.util.spec_from_file_location(
        "drill", os.path.join(DRILL_DIR, "drill.py"))
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


def test_registry_integrity():
    d = _load_drill()
    assert len(d.QUESTIONS) == 416
    from collections import Counter
    banks = Counter(q["bank"] for q in d.QUESTIONS)
    assert banks["theory"] == 259 and banks["behavioral"] == 44
    # every entry has file+line anchors that exist
    for q in d.QUESTIONS:
        path = os.path.join(d.ROOT, q["file"])
        assert os.path.exists(path), q["file"]
        assert q["line"] > 0
    # ids are unique
    ids = [q["id"] for q in d.QUESTIONS]
    assert len(set(ids)) == len(ids)


def test_registry_scope_documented():
    doc = json.load(open(os.path.join(DRILL_DIR, "registry.json"),
                         encoding="utf-8"))
    note = doc["_meta"]["scope_note"]
    assert "416" in note and "425" in note, "scope note must state both figures"
    assert "9" in note, "scope note must explain the excluded answers"


def test_answer_extraction_finds_real_answers():
    d = _load_drill()
    q = d.q_by_id("theory-001")
    assert q is not None
    ans = d.answer_text(q)
    assert ans.strip() and "A:" in ans, "answer block must be extracted"
    assert len(ans) > 100, f"real bank answers are substantial: {len(ans)}"
    # extraction must not leak the NEXT question
    nxt = d.q_by_id("theory-002")
    if nxt and nxt["line"] > q["line"]:
        assert nxt["text"][:40] not in ans, "extracted block overran into the next question"


def test_filters_bank_section_competency():
    d = _load_drill()
    assert all(q["bank"] == "theory"
               for q in d.QUESTIONS if d.matches(q, bank="theory"))
    rag = [q for q in d.QUESTIONS if d.matches(q, bank="theory", section="RAG")]
    assert len(rag) >= 3, "theory bank has RAG sections"
    assert all("rag" in (q["section"] or "").lower() for q in rag)
    comp_e = [q for q in d.QUESTIONS if d.matches(q, competency="E")]
    assert len(comp_e) >= 10, "competency E routing must find the eval bank"
    assert all("E" in (q["competency"] or "") for q in comp_e)


def test_competency_filter_excludes():
    d = _load_drill()
    comp_h = [q for q in d.QUESTIONS if d.matches(q, competency="H")]
    assert all(q["bank"] in ("behavioral", "project-deep-dive")
               for q in comp_h), "H routes to behavioral/deep-dive only"


def test_seeded_shuffle_deterministic():
    d = _load_drill()
    pool1 = list(d.QUESTIONS[:50])
    pool2 = list(d.QUESTIONS[:50])
    r1, r2 = random.Random(7), random.Random(7)
    r1.shuffle(pool1)
    r2.shuffle(pool2)
    assert [q["id"] for q in pool1] == [q["id"] for q in pool2]
    # different seed -> different order (for 50 items, collision chance ~0)
    pool3 = list(d.QUESTIONS[:50])
    random.Random(8).shuffle(pool3)
    assert [q["id"] for q in pool1] != [q["id"] for q in pool3]


def test_answers_never_stored_in_registry():
    """The registry stores ANCHORS, not answers — the hidden-solution
    guarantee is structural: the JSON contains no '**A:**' text."""
    raw = open(os.path.join(DRILL_DIR, "registry.json"), encoding="utf-8").read()
    assert "**A:**" not in raw, "registry must never embed answers"
    doc = json.loads(raw)
    for q in doc["questions"]:
        assert set(q.keys()) == {"id", "bank", "section", "competency",
                                 "file", "line", "text"}, q.keys()


def test_reveal_answers_specific_question():
    d = _load_drill()
    q = d.q_by_id("coding-001")
    assert q is not None
    ans = d.answer_text(q)
    assert "A:" in ans and len(ans) > 50, ans[:100]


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
            print(f"  TODO {name}")
        except Exception as e:
            print(f"  FAIL {name}: {e}")
    print(f"{passed}/{len(tests)} passed")
    return passed == len(tests)


if __name__ == "__main__":
    sys.exit(0 if run_all() else 1)
