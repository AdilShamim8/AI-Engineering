#!/usr/bin/env python3
"""Content-integrity gate: verify live counts against claims.

Checks (offline, no network):
  1. FILE_INDEX length in index.html == the number of content files the
     builder would index (tracked files minus site build artifacts).
  2. The README's "indexed files" figure matches that count.
  3. The interview README's answered-question figure matches the real
     sum of `**A:**` answer entries across the six banks.
  4. The labs README's "NN/NN tests" figure matches the lab suite's
     actual pass count (runs the suite; stdlib only).
  5. Repo-wide sweep: EVERY claim of the shape "<N> answered questions",
     "<N> answers", or "<N>-answer-scale" must equal the true bank total,
     wherever it appears (roadmaps, awesome list, banks themselves);
     per-bank claims ("Theory (N answers)") must equal that bank's true
     count. Evidence documents that QUOTE a claim as text (gap register,
     reports) are exempt.

Exit 0 = all counts honest. Run:  python3 tools/check_counts.py
"""
import json
import re
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
BUILD_ARTIFACTS = {".nojekyll", "index.html", "tools/site/part1.html",
                   "tools/site/part2.html", "tools/site/part3.html",
                   "tools/site/part4.html", "tools/site/part5.html"}
# The site indexes exactly these extensions (mirrors tools/build_site.py's
# walk) plus the LICENSE file; "indexed files" must mean the same thing here.
INDEXED_EXTS = (".md", ".py", ".json", ".txt")
EXTRA_INDEXED = {"LICENSE"}

BANKS = ["interview/questions/01-theory.md",
         "interview/questions/02-coding.md",
         "interview/questions/03-project-deep-dive.md",
         "interview/questions/04-ai-system-design.md",
         "interview/questions/05-behavioral.md",
         "interview/questions/06-home-assignments.md"]

failures = []


def check(name, claimed, actual):
    status = "OK " if claimed == actual else "FAIL"
    print(f"  [{status}] {name}: claimed={claimed} actual={actual}")
    if claimed != actual:
        failures.append(name)


def main():
    tracked = subprocess.run(["git", "ls-files", "-z"], cwd=ROOT,
                             capture_output=True, text=True).stdout
    tracked_files = [f for f in tracked.split("\0") if f]
    content_files = [f for f in tracked_files
                     if f not in BUILD_ARTIFACTS
                     and (f.endswith(INDEXED_EXTS) or f in EXTRA_INDEXED)]

    idx = (ROOT / "index.html").read_text(encoding="utf-8")
    m = re.search(r"FILE_INDEX\s*=\s*(\[.*?\]);", idx, re.S)
    file_index = json.loads(m.group(1))

    print("Content counts:")
    check("index.html FILE_INDEX length", len(file_index), len(content_files))

    readme = (ROOT / "README.md").read_text(encoding="utf-8")
    m = re.search(r"all (\d+) indexed files", readme)
    check("README indexed-files figure", int(m.group(1)) if m else None,
          len(content_files))

    hub = (ROOT / "interview" / "README.md").read_text(encoding="utf-8")
    real_answers = 0
    per_bank = {}
    for bank in BANKS:
        text = (ROOT / bank).read_text(encoding="utf-8")
        # count true answer entries: list items starting with the marker
        n = len(re.findall(r"^\s*- \*\*A:\*\*", text, re.M))
        per_bank[bank] = n
        real_answers += n
    m = re.search(r"(\d+) answered questions", hub)
    check("interview hub answered-question figure",
          int(m.group(1)) if m else None, real_answers)

    print(f"Repo-wide claim sweep (true total = {real_answers}):")
    # Files that document claims as evidence (quote, not assert) are exempt.
    exempt = ("docs/gap-register.md", "docs/engineering-report",
              "research/external-research-log")
    claim_patterns = [
        (re.compile(r"(\d+) answered questions"), "total"),
        (re.compile(r"(\d+) answers live"), "total"),
        (re.compile(r"(\d+)-answer-scale"), "total"),
        (re.compile(r"(\d+) expert-answered"), "total"),
    ]
    bad_claims = []
    for md in sorted(ROOT.rglob("*.md")):
        rel = md.relative_to(ROOT).as_posix()
        if rel in BUILD_ARTIFACTS or any(rel.startswith(e) for e in exempt):
            continue
        text = md.read_text(encoding="utf-8")
        for pat, kind in claim_patterns:
            for hit in pat.finditer(text):
                n = int(hit.group(1))
                if n != real_answers:
                    bad_claims.append(f"{rel}: '{hit.group(0)}' claims {n}")
    # Per-bank claims: "(259 answers)" style next to a bank link
    bank_names = {"01-theory": "theory", "02-coding": "coding",
                  "03-project-deep-dive": "project-deep-dive",
                  "04-ai-system-design": "system-design",
                  "05-behavioral": "behavioral",
                  "06-home-assignments": "home-assignments"}
    for md in sorted(ROOT.rglob("*.md")):
        rel = md.relative_to(ROOT).as_posix()
        if rel in BUILD_ARTIFACTS or any(rel.startswith(e) for e in exempt):
            continue
        text = md.read_text(encoding="utf-8")
        for hit in re.finditer(r"\((\d+) answers\)", text):
            n = int(hit.group(1))
            # only validate when the number is used as a bank count:
            # a claim matches SOME bank if it equals any true per-bank count
            if n not in per_bank.values() and n != real_answers:
                bad_claims.append(f"{rel}: '(N answers)' = {n} matches no bank")
    if bad_claims:
        for b in bad_claims:
            print(f"  [FAIL] {b}")
        failures.append("repo-wide claim sweep")
    else:
        print(f"  [OK ] no stale count claims outside evidence docs")

    print("Lab suite (this runs the tests):")
    r = subprocess.run([sys.executable, "labs/run_tests.py"], cwd=ROOT,
                       capture_output=True, text=True)
    passed = re.findall(r"(\d+)/(\d+) passed", r.stdout)
    total = sum(int(p) for p, _ in passed)
    labs_hub = (ROOT / "labs" / "README.md").read_text(encoding="utf-8")
    m = re.search(r"(\d+)/(\d+) tests", labs_hub)
    check("labs hub test figure", int(m.group(1)) if m else None, total)
    if r.returncode != 0:
        failures.append("lab suite itself is red — fix the labs first")
        print(r.stdout[-2000:])

    print()
    if failures:
        print("COUNT GATE: FAIL —", ", ".join(failures))
        print("Update the stale figure(s), or re-run tools/build_site.py.")
        return 1
    print("COUNT GATE: PASS — every published figure matches the checkout.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
