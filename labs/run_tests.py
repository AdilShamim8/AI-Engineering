#!/usr/bin/env python3
"""Test runner for the interview coding labs.

Usage:
    python3 labs/run_tests.py             # run all labs
    python3 labs/run_tests.py <lab-name>  # run one lab, e.g. attention-softmax

Exit code 0 only if every selected lab passes all its tests.
Each lab lives in labs/<name>/ with tests.py; solution.py is imported when
present, so the same runner validates both learner progress and reference
solutions.
"""
import os
import sys
import importlib.util

HERE = os.path.dirname(os.path.abspath(__file__))


def run_lab(name):
    test_path = os.path.join(HERE, name, "tests.py")
    if not os.path.exists(test_path):
        print(f"SKIP {name}: no tests.py")
        return True
    # Labs share module names (starter/solution/fixture). Purge any cached
    # copies so each lab loads ITS OWN modules, not the previous lab's.
    for mod_name in ("starter", "solution", "fixture"):
        sys.modules.pop(mod_name, None)
    spec = importlib.util.spec_from_file_location(f"lab_{name.replace('-', '_')}", test_path)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    try:
        if hasattr(mod, "run_all"):
            print(f"=== {name} ===")
            return mod.run_all()
        print(f"SKIP {name}: tests.py has no run_all()")
        return False
    finally:
        for mod_name in ("starter", "solution", "fixture"):
            sys.modules.pop(mod_name, None)


def main():
    if len(sys.argv) > 1:
        labs = [sys.argv[1]]
    else:
        labs = sorted(d for d in os.listdir(HERE)
                      if os.path.isdir(os.path.join(HERE, d))
                      and not d.startswith((".", "__")))
    ok = True
    for name in labs:
        ok = run_lab(name) and ok
    print("\nALL PASS" if ok else "\nFAILURES PRESENT")
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main())
