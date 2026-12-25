"""Lab 18 starter — the regression gate: golden set, metrics, CI verdict.

Run tests:  python3 labs/run_tests.py regression-gate

You are given a 20-item golden set with per-case weights (retrieval cases
count more than formatting cases — the gate models that) and two
candidate runs (outputs of a "prompt change"). Build the gate that
decides whether the change may merge.
"""

# The golden set: (case_id, weight, old_run_passed, new_run_passed)
# weight 2 = core correctness (retrieval/groundedness), 1 = secondary
# (formatting, style). old_run is the merge baseline.
GOLDEN = [
    ("q001", 2, True, True), ("q002", 2, True, True), ("q003", 2, True, True),
    ("q004", 2, True, True), ("q005", 2, True, True), ("q006", 2, True, True),
    ("q007", 2, True, True), ("q008", 2, True, True),  # 8 core, stable
    ("q009", 2, True, False), ("q010", 2, True, False),  # 2 core regressions
    ("q011", 1, True, True), ("q012", 1, True, True),
    ("q013", 1, True, True), ("q014", 1, True, True),
    ("q015", 1, True, True), ("q016", 1, True, True),
    ("q017", 1, True, True), ("q018", 1, True, True),  # 8 secondary, stable
    ("q019", 1, False, True), ("q020", 1, False, True),  # 2 secondary fixes
]


def score_run(golden, run_index):
    """Weighted pass rate of one run. run_index: 3 = old, 4 = new.
    Return (weighted_pass, total_weight)."""
    raise NotImplementedError


def regression_report(golden):
    """Compare old vs new. Return dict with:
      old_rate, new_rate (weighted fractions),
      regressions: list of (case_id, weight) that flipped True->False,
      fixes: list of (case_id, weight) that flipped False->True,
      core_regressions: the regressions with weight 2.
    """
    raise NotImplementedError


def gate_verdict(golden, *, max_core_regressions=0, min_rate_delta=0.0,
                 max_any_regressions=None):
    """Merge decision. Return dict(merges: bool, reasons: [..]).

    Rules (evaluate in order; collect ALL failed reasons):
      1. core regressions (weight 2) must be <= max_core_regressions
      2. weighted new_rate - old_rate must be >= min_rate_delta
      3. if max_any_regressions is not None: total regressions must be
         <= that cap
    A change that fixes 2 secondary cases but breaks 2 core ones fails
    rule 1 even though the unweighted delta is zero — the point of
    weighting.
    """
    raise NotImplementedError


def render_report(report, width=58):
    """ASCII report: fixed-width, deterministic. Line format:
      'REG q009 (w2)' / 'FIX q019 (w1)' then summary lines:
      'old 0.900 | new 0.917' then 'CORE REGRESSIONS: 2'.
    Tests assert exact strings — deterministic output is the CI artifact."""
    raise NotImplementedError
