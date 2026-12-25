# Changelog

All notable changes to this repository. Dates are commit dates (UTC). The format is deliberately plain: one entry per coherent change group, commit SHAs linked, no marketing.

## 2026-12-25 — The active-practice mission

**Added**
- CI: `.github/workflows/ci.yml` — lab suite, doc checker, count gate, and site build on every push and PR (`dfed2ce`, fix `51858a9`).
- Practice panel on the site: the Learn→Retest→Master loop with self-assessed competency milestones in localStorage (`e39992f`).
- Lab 17 [judge calibration](labs/judge-calibration/README.md) — TPR/TNR, undefined-not-zero, bootstrap CI (8 tests, `4850a4b`).
- Lab 18 [regression gate](labs/regression-gate/README.md) — weighted golden sets, merge verdicts, byte-stable CI artifacts (7 tests, `fcb03bd`).
- Lab 19 [observability tracing](labs/observability-tracing/README.md) — spans/percentiles/token cost/SLOs, the p95-tail lesson (7 tests, `7e9f812`).
- Lab 20 [injection defense](labs/injection-defense/README.md) — attack corpus × three layers with containment accounting (7 tests, `3e0fa4b`).
- [Skills-to-curriculum mapping](research/skills-to-curriculum.md) — 28 dataset tags routed to curriculum anchors, generated from the pinned job-posting JSON by `tools/gen_skills_mapping.py` with methodology and LLM-label caveats (`aa03c20`).
- [Project defense guides](portfolio/project-defense-guides.md) — per-project decision ladders for the five built projects (API-verified links with dates) + reusable template (`771907c`, path fix `9d0c781`).
- [Interview drill harness](interview/drill/drill.py) — 416-question anchors-only registry, timed answer-hidden sessions, competency routing, seeded retests (`f2a5065`); wired into the hub and the 30-day roadmap (`b0b5341`).
- Labs 9–15: [tokenizer-BPE](labs/tokenizer-bpe/README.md) (8), [gradient-descent](labs/gradient-descent/README.md) (8), [sampling-strategies](labs/sampling-strategies/README.md) (9), [structured-outputs](labs/structured-outputs/README.md) (10), [tool-calling](labs/tool-calling/README.md) (10), [model-routing](labs/model-routing/README.md) (9), [llm-caching](labs/llm-caching/README.md) (9) — commits `8e52bf9`…`80da728`; suite now **154 tests / 20 labs** (`121045a`, `a0880cc`).
- [Gap register](docs/gap-register.md) — 12 verified gaps with acceptance criteria (`e5d7735`); [external research log](research/external-research-log-2026-12-25.md) — inspected sources, blocked sources, book availability (`395158c`).

**Fixed**
- Eight stale question-count claims corrected repo-wide (426→425, 260→259) in roadmaps, awesome list, banks index, and README (`017167e`); the count gate now sweeps the whole repo so claims can't drift again (`3243ab6`).
- CI's first run caught an undeclared doc-checker dependency (markdown-it-py); now installed from pinned requirements (`51858a9`).
- Bytecode artifacts (`__pycache__`) untracked; `.gitignore` added (previous mission, retained here).

## 2026-11-28–29 — The interview-mastery mission

**Added** — the competency framework (A–H) with junior bars and role types; ten deep-dive questions in the full 14-point format; labs 1–8 (attention, metrics, leakage, retry, SSE, tool-authorization, retrieval, eval-taxonomy) with the run-all runner; the support-assistant ask-then-reveal case study with A/B fixture data and a model-selection matrix; the 16-question foundation diagnostic; eight scripted mock-interview rounds; the 30-day interview roadmap; the count gate (`tools/check_counts.py`); practice chains from all six curriculum hubs into labs/banks/mocks; the site's mastery-system panel; engineering report (`docs/engineering-report-interview-mastery.md`).

## 2026-10-27 — The answer expansion

**Changed** — every question in the six banks carries an expert answer (`**A:**`): 425 answered questions (theory 259, coding 27, project deep-dive 28, system design 24, behavioral 44, home assignments 43). Question-count claims are machine-verified against this figure by the count gate.

## 2026-10-09 — The research and evidence pass

**Added** — `research/` as a review discipline: pinned dataset provenance (`sources.json`), the evidence policy, the job-market summary with dedup counts and extraction provenance, README evidence-status sections replacing unverified prevalence claims.

## 2026-09-16 — Content refresh baseline

The verified curriculum baseline: six sections (101–106), 286-session full roadmap, 100-day accelerated roadmap, portfolio and role guides — the snapshot the later missions audited and built on.

## 2026-04-13 — Initial commit

`255ee3e` — the repository's first content.
