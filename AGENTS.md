# AGENTS.md — Conventions for working in this repository

> Written December 25, 2026, from observed practice (the git log, the tools, and the two 2026 missions that established them). This file describes how this repository actually works, so future agents and contributors don't re-derive the rules — or break the gates.

## The four gates (run before every push)

```bash
python3 labs/run_tests.py     # 20-lab executable suite (154 tests; stdlib-only except labs' own fixtures)
python3 tools/check_docs.py   # markdown integrity: relative links + fences (needs markdown-it-py, see research/requirements.txt)
python3 tools/build_site.py   # regenerates index.html; 0 broken links required
python3 tools/check_counts.py # published figures vs. actual counts (also re-runs the lab suite)
```

CI runs all four on every push and PR (`.github/workflows/ci.yml`). **Nothing lands red.** If a gate fails, fix the cause — never weaken the gate.

## The counts discipline (the most-violated rule)

- Never hand-type a count that a tool can compute. The banks hold **425** answered questions (`**A:**` list items); the site indexes content files (currently ~370+ — regenerated, not quoted); the lab suite's pass count lives in its own output.
- `tools/check_counts.py` sweeps the whole repo for stale `NN answered questions` / `(NN answers)` claims. If you add content and a count moves, **rerun the site build and sync every published figure** — the gate will tell you which ones.
- The 100-question roadmap file is a *separate* collection from the 425-question banks. Never sum them into one figure.

## Evidence and attribution

- The [evidence policy](research/evidence-policy.md) governs every factual claim: pinned sources, dates, and what a source does *not* support. No invented statistics, no unverified "company X asks this" claims, no fabricated benchmarks.
- Paywalled books are **never** reproduced; public companion sites are reviewed and cited honestly (see [research/external-research-log-2026-12-25.md](research/external-research-log-2026-12-25.md) for the current access record).
- Lab fixtures are synthetic, deterministic, and provenance-documented. Never commit credentials, personal data, or API keys — the labs run on mocks by design.
- Test expectations are verified before pinning: compute the expected value independently (by hand or a scratch script) — several labs' development caught *author* arithmetic errors this way, which is the suite working as intended.

## Commit style

- Conventional commits: `feat(labs):`, `docs(interview):`, `fix(ci):`, `chore(repo):`.
- One coherent change per commit; the message says what AND why (the "why" half of the message is often the review).
- Push small batches (5–15 commits) and verify the remote SHA — never accumulate unpushed work.
- No empty commits, no artificial fragmentation, no backdating. If the honest count of meaningful changes is lower than a target, say so.

## Lab format (the house style)

Every lab in `labs/<name>/` has: `README.md` (objectives, prerequisites, problem, fixtures, failure scenarios, reproduction commands, deliverables, interview connection, troubleshooting, provenance), `starter.py` (incomplete, contract in docstrings), `solution.py` (reference; passes the tests), `tests.py` (plain asserts, `run_all()` protocol, loaded via `labs/run_tests.py` which isolates per-lab modules — keep the module-name collision fix intact). Deterministic fixtures only; no network; CPU-only; stdlib-only unless a README says otherwise and pins the reason.

## Site generation

`index.html` is **generated** — edit `tools/site/part*.html`, never the generated file. The build (`tools/build_site.py`) injects FILE_INDEX, LEDGER/FACTS counts, and the nav; the count gate verifies its output. The site's interactive additions (practice panel) live in part4/part5 with inline-scoped styles to preserve the visual identity.

## The learning-system invariants

- Answers in banks are closed-book material: the [drill harness](interview/drill/README.md) stores **anchors, never answers**, and hides answers until the learner commits. Any new practice tool must preserve that property.
- Scoring thresholds (80% / 60%, 0–4 scale) are *illustrative learning targets*, labeled as such wherever they appear — never presented as hiring predictors.
- The mastery system's retest rule: passing on remembered questions is void; tools that shuffle must be seed-deterministic.

## What NOT to do

- Don't redesign the site's visual identity or convert the static site to a framework.
- Don't rename or relocate existing files (links, anchors, and the banks' line-anchored registry depend on paths).
- Don't add dependencies to make a lab easier — the stdlib constraint is the point (and CI enforces the declared ones).
- Don't "fix" a failing test by editing the expectation unless you have independently re-derived the correct value.
- Don't touch `AdilShamim8/ARES` or any other repository from this one's tooling.
