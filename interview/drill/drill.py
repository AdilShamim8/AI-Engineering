#!/usr/bin/env python3
"""The interview drill harness: timed, answer-hidden, competency-routed.

Modes:
  list                 show banks/sections with question counts
  session [--bank B] [--section S] [--competency C] [--n N] [--seed S]
                       run a closed-book drill: questions shown WITHOUT
                       answers; you self-score after revealing each
  reveal <id>          print the bank anchor (file + line) for one question

Everything is offline and deterministic. Progress is NOT collected here:
sessions are stateless; scoring lives with the learner (paper notes or
the site's local progress in the browser). The harness enforces the two
things self-study gets wrong: answers stay hidden until the learner
commits, and question order is a seeded shuffle.

Usage:
  python3 interview/drill/drill.py list
  python3 interview/drill/drill.py session --bank theory --section "RAG" --n 5
  python3 interview/drill/drill.py session --competency E --n 4 --seed 7
  python3 interview/drill/drill.py reveal theory-042
"""
import argparse
import json
import os
import random
import re
import sys
import time

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, "..", ".."))
REGISTRY = os.path.join(HERE, "registry.json")

with open(REGISTRY, encoding="utf-8") as f:
    _doc = json.load(f)
QUESTIONS = _doc["questions"]


def q_by_id(qid):
    for q in QUESTIONS:
        if q["id"] == qid:
            return q
    return None


def answer_text(q, context=2):
    """Extract the answer lines for a question from its bank file.

    Reads the bank at the anchor line, collects the '**A:**' block that
    follows (bullet + its indented continuation), at most `context`
    paragraphs. Returns the raw markdown slice.
    """
    path = os.path.join(ROOT, q["file"])
    lines = open(path, encoding="utf-8").read().splitlines()
    start = q["line"]  # 1-based question line
    out, collecting = [], False
    for i in range(start, min(start + 60, len(lines))):
        line = lines[i]
        if line.strip().startswith("**A:**") or line.strip().startswith("- **A:**"):
            collecting = True
            out.append(line)
            continue
        if collecting:
            if line.strip() == "":
                break
            if re.match(r"^\s*- \S", line) or line.startswith("#"):
                break
            out.append(line)
    return "\n".join(out).strip()


def matches(q, bank=None, section=None, competency=None):
    if bank and q["bank"] != bank:
        return False
    if section and section.lower() not in (q["section"] or "").lower():
        return False
    if competency:
        c = (q["competency"] or "").upper()
        # competency may be a composite like "B/C/D/E (by section topic)";
        # accept if the requested letter appears as a standalone token
        if not re.search(rf"(?<![A-Z]){re.escape(competency.upper())}(?![A-Z])",
                         c.split("(")[0].strip().replace(" ", "")):
            if competency.upper() not in c.upper().split("/"):
                return False
    return True


def cmd_list(_args):
    from collections import Counter
    banks = Counter(q["bank"] for q in QUESTIONS)
    print(f"{'BANK':22s} {'QUESTIONS':>9s}  SECTIONS")
    for bank, n in sorted(banks.items()):
        secs = sorted({q["section"] or "(none)" for q in QUESTIONS
                       if q["bank"] == bank})
        print(f"{bank:22s} {n:9d}  {', '.join(secs[:4])}"
              + ("…" if len(secs) > 4 else ""))
    print(f"\nTotal: {len(QUESTIONS)} anchored questions "
          f"(of 425 bank answers; see registry.json scope note)")


def cmd_session(args):
    pool = [q for q in QUESTIONS
            if matches(q, args.bank, args.section, args.competency)]
    if not pool:
        print("No questions match those filters. Try: python3 "
              "interview/drill/drill.py list")
        return 1
    rng = random.Random(args.seed)
    rng.shuffle(pool)
    pool = pool[:args.n]
    print(f"=== DRILL: {len(pool)} question(s) | "
          f"bank={args.bank or 'any'} section={args.section or 'any'} "
          f"competency={args.competency or 'any'} seed={args.seed} ===")
    print("Closed-book. Answer out loud before pressing Enter. "
          "Score yourself 0-4 per the mastery system.\n")
    scores = []
    for i, q in enumerate(pool, 1):
        print(f"[{i}/{len(pool)}] ({q['bank']} · {q['section']})")
        print(f"    {q['text']}")
        t0 = time.time()
        try:
            input("\n  … answer out loud, then Enter to reveal> ")
        except EOFError:
            print("\n(session ended early)")
            return 1
        dt = time.time() - t0
        ans = answer_text(q)
        print(f"  --- reference answer (you took {dt:.0f}s) ---")
        print(re.sub(r"^(\s*- )?\*\*A:\*\*", " ", ans).strip()[:1200])
        print(f"  --- anchor: {q['file']}:{q['line']} ({q['id']}) ---")
        try:
            s = input("  your score 0-4 (Enter=skip): ").strip()
            if s in "01234" and s != "":
                scores.append((q["id"], int(s)))
        except EOFError:
            pass
        print()
    if scores:
        avg = sum(s for _, s in scores) / len(scores)
        print(f"=== SESSION: {len(scores)} scored, average {avg:.2f}/4 "
              f"(target: 3.2+, no competency below 2.4) ===")
        for qid, s in scores:
            print(f"  {qid}: {s}/4")
        if avg < 2.4:
            print("  Route this competency: study the framework note, "
                  "then RE-DRILL with a different seed.")
    return 0


def cmd_reveal(args):
    q = q_by_id(args.id)
    if not q:
        print(f"unknown id: {args.id} (format: bank-NNN, e.g. theory-042)")
        return 1
    print(f"{q['id']} — {q['file']}:{q['line']}")
    print(f"Q: {q['text']}")
    print(f"A: {answer_text(q)[:1500]}")
    return 0


def main():
    p = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    sub = p.add_subparsers(dest="cmd", required=True)
    sub.add_parser("list", help="show banks/sections")
    sp = sub.add_parser("session", help="run a drill")
    sp.add_argument("--bank")
    sp.add_argument("--section")
    sp.add_argument("--competency")
    sp.add_argument("--n", type=int, default=5)
    sp.add_argument("--seed", type=int, default=42)
    rp = sub.add_parser("reveal", help="show one question + answer")
    rp.add_argument("id")
    args = p.parse_args()
    if args.cmd == "list":
        return cmd_list(args)
    if args.cmd == "session":
        return cmd_session(args)
    return cmd_reveal(args)


if __name__ == "__main__":
    sys.exit(main())
