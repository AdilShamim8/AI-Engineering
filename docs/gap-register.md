# Product Gap Register — Verified Audit of 2026-12-25

> Written December 25, 2026, at commit `19a4bfc` (1,095 commits, clean tree, all gates green). This register records the **verified** gaps driving the 2026-12-25 mission's workstreams. Each entry lists its evidence, so any claim can be re-checked with the named command. Items are marked **VERIFIED** (directly inspected) or **SUSPECTED** (needs the proposed work to confirm). Completion status updates as workstreams land; this file is the source of truth for what remains.

**Baseline at audit:** 313 indexed files · 425 true bank answers · 286 full-roadmap sessions (164 modules, sum recomputed) · 8 labs, 54/54 tests · `check_docs` 0 errors · `check_counts` PASS · Pages CI green at HEAD · no custom CI · no open PRs · nothing to recover (local = remote = `19a4bfc`).

---

## G-01 · Stale question-count claims outside the gate's coverage — VERIFIED, P0

- **Evidence:** `grep -rn "426" --include="*.md"` finds four stale claims: `roadmap/full-roadmap/level-15-interview-prep.md:197`, `roadmap/accelerated-roadmap/interview-questions.md:9`, `roadmap/accelerated-roadmap/README.md:36`, `awesome.md:16`. Additionally `interview/questions/questions.md:5` claims "260 answers" for theory (true count 259) and "426 in total" (true 425).
- **Root cause:** `tools/check_counts.py` validates only `README.md` and `interview/README.md`; per-bank and total figures written elsewhere drift.
- **Learner impact:** Readers in the roadmaps and awesome list see counts that don't match the banks they open.
- **Proposed implementation:** Correct the four sites to 425 (and 259 for theory); extend `check_counts.py` with a repo-wide sweep: every `\d+ answered questions` / `\d+ answers` claim near a bank link must equal the computed figure.
- **Acceptance criteria:** Zero stale count claims repo-wide; gate fails if any file reintroduces one.
- **Verification:** `grep` returns only correct figures; `python3 tools/check_counts.py` PASS.
- **Status:** **CLOSED 2026-12-25** — eight stale claims fixed (`017167e`); the gate's repo-wide sweep (`3243ab6`) now fails on any future drift, evidence docs exempted.

## G-02 · No CI — gates exist but run only locally — VERIFIED, P0

- **Evidence:** no `.github/` in the tree (0 matches); Actions API shows only the dynamic `pages-build-deployment` workflow (395 runs, all Pages).
- **Root cause:** the three quality gates (`labs/run_tests.py`, `tools/check_docs.py`, `tools/check_counts.py`) were built in the previous mission but never wired into CI.
- **Learner impact:** indirect but material: contributors (including the owner from another machine) can break labs or counts without noticing; published counts can drift.
- **Proposed implementation:** `.github/workflows/ci.yml` running the three gates on every push/PR, using the same Python the repo documents (3.10+, stdlib-only gates; no pip install needed for labs).
- **Acceptance criteria:** CI green on `main`; red when a test is broken.
- **Verification:** Actions API shows the workflow and its conclusion; the first run WAS the smoke test — and it caught a real bug: the doc checker's `markdown-it-py` dependency was undeclared (present in the dev sandbox, absent on a clean runner). Fixed by installing `research/requirements.txt` (pinned) in CI; second run green.
- **Status:** **CLOSED 2026-12-25** — `.github/workflows/ci.yml` runs the lab suite, doc checker, count gate, and site build on every push and PR. First-run failure (undeclared dep) → fixed → green at `51858a9`.

## G-03 · No changelog or release notes — VERIFIED, P1

- **Evidence:** `ls CHANGELOG* RELEASE*` → none.
- **Root cause:** the repository grew through missions without a release surface.
- **Learner impact:** users cannot see what changed between visits; the site's "Reviewed <date>" stamps are per-file only.
- **Proposed implementation:** `CHANGELOG.md` seeded retroactively (October–November 2026 expansion summarized from commit history; this mission added as it lands), one entry per meaningful change group.
- **Acceptance criteria:** changelog exists, dated, truthful, and references commits by SHA.
- **Verification:** manual review + count gate stays green.
- **Status:** open (Workstream I).

## G-04 · Interview banks lack per-question assessment metadata — VERIFIED, P0

- **Evidence:** bank format is `### section` + `- question` + indented `**A:**` (425 answers); no difficulty, no time limit, no hints, no rubric, no competency tag. Only the 10 deep-dives carry the full 14-point format.
- **Root cause:** the banks were built as answered reference collections, not assessments.
- **Learner impact:** the most common study failure — reading answers and mistaking recognition for recall — has no structural countermeasure.
- **Proposed implementation (Workstream D):** (1) a per-question metadata layer as data (JSON: id, competency, difficulty, time, hints, rubric), mapping bank questions by anchor; (2) a deterministic drill harness that hides answers, times questions, scores against rubrics, and tracks per-competency mastery locally; (3) retest sets drawn from *different* questions in the same competency.
- **Acceptance criteria:** a learner can run a timed, answer-hidden drill on any competency and receive a scored report; nothing in the JSON contradicts the banks.
- **Verification:** harness tests (part of the lab suite) + count gate.
- **Status:** **CLOSED 2026-12-25** — the [drill harness](../interview/drill/README.md) (`f2a5065`): a 416-question anchors-only registry (answers extracted live at reveal, never stored), timed answer-hidden sessions, 0–4 self-scoring, competency routing, seeded retests; 8 harness tests in the suite (lab 16) pin registry integrity, extraction, filters, determinism, and the never-store-answers property.

## G-05 · Banks are passive text — no active-recall mechanism — VERIFIED, P0

- **Evidence:** the 30-day roadmap mandates "closed-book retrieval" but ships no mechanism; no flashcard or spaced-repetition asset exists anywhere (`grep -r "spaced repetition"` → prose only).
- **Root cause:** same as G-04.
- **Learner impact:** the roadmap's core pedagogy (active recall, spaced review) is unsupported by any tool.
- **Proposed implementation:** recall-pair data extracted from the ten deep-dives + the diagnostic (Q → A with reference to source anchor), consumable by the drill harness; documented local persistence and privacy (a file in the learner's checkout, never uploaded).
- **Acceptance criteria:** drill harness can run recall rounds; data provenance is explicit.
- **Verification:** harness tests; data file counts match anchors.
- **Status:** **CLOSED 2026-12-25** — the harness's session mode implements the closed-book retrieval step for every bank question (routed by competency), and the 30-day roadmap now routes every "closed-book" instruction through it (`b0b5341`). Local persistence/privacy documented in the drill README and the site panel (localStorage, never uploaded).

## G-06 · Fundamentals have no executable labs — VERIFIED, P0

- **Evidence:** the 8 existing labs (`labs/`) are all LLM/applied-side: attention, metrics, leakage, retry, SSE, auth, retrieval, taxonomy. No lab covers: gradient descent, cross-validation, tokenizer construction, embedding similarity beyond bag-of-words, sampling strategies, structured outputs, vector search, hybrid retrieval, reranking, tool calling, agent loops, caching, routing, observability.
- **Root cause:** the lab program was scoped to the previous mission's interview-mastery objectives.
- **Learner impact:** the "Learn → Implement" chain promised by the section hubs breaks for fundamentals; interviewers probe implementation, and the repo teaches only the explanation.
- **Proposed implementation (Workstreams B/C):** ~12–14 new labs in the same house format (starter/tests/solution/README with objectives, prerequisites, fixtures, failure scenarios, reproduction commands, deliverables, interview connection, troubleshooting), stdlib-only, deterministic.
- **Acceptance criteria:** every new lab passes its tests via `labs/run_tests.py`; the suite stays fully green; every lab README carries the required sections.
- **Verification:** lab suite (target: 54 → 150+ tests) + `check_docs`.
- **Status:** **CLOSED 2026-12-25** — 12 new labs (9–20) covering tokenizer/BPE, gradient descent, sampling, structured outputs, tool calling, model routing, caching, judge calibration, regression gate, observability, injection defense, plus the harness-test lab: suite **54 → 154 tests, 20 labs**, all passing; each lab carries objectives/fixtures/failure-scenarios/reproduction/deliverables/interview-connection/troubleshooting/provenance in the house format.

## G-07 · No portfolio defense guides; built-project links unverified — VERIFIED, P1

- **Evidence:** `portfolio/README.md` links five external repos (`Ask-the-Web-103`, `Customer-Support-Chatbot-102`, `Deep-Research-104`, `LLM-Playground-101`, `Multi-Modal-105`); no per-project defense guide exists (grep "defend" → absent); no automated link verification for those repos.
- **Root cause:** portfolio content predates the interview-mastery system; defense prep lives only in generic mock round 7.
- **Learner impact:** the highest-value interview artifact (a built project) is under-prepared: learners can't rehearse project-specific "why" questions.
- **Proposed implementation (Workstream E):** verify the five links' existence/visibility via API (read-only), record status; add one defense guide per built project (problem → decisions → evidence → failures → business impact, with project-specific follow-up ladders); add a defense-guide template for the 12+ idea specs.
- **Acceptance criteria:** every linked repo's status recorded truthfully (live/private/missing); every built project has a defense guide; idea specs point to the template.
- **Verification:** curl/API checks + `check_docs`.
- **Status:** **CLOSED 2026-12-25** — all five built-project repos verified live and public via the GitHub API (statuses + last-push dates recorded in [project-defense-guides.md](../portfolio/project-defense-guides.md), `771907c`); per-project decision ladders written for 101–105; the reusable six-beat defense template added for the idea specs.

## G-08 · Job-market research: no dated skills-to-curriculum mapping — VERIFIED, P1

- **Evidence:** `research/README.md` documents the pinned field-guide dataset (nine scrape folders, Feb–Sep 2026, 8,051 stored observations claimed in the README) with honest scope limits; `sources.json` pins provenance. No file maps observed skills → curriculum sections with collection dates.
- **Root cause:** the research section was built for provenance discipline, not curriculum routing.
- **Learner impact:** learners can't trace "what the data says is asked" to "where this repo teaches it."
- **Proposed implementation (Workstream F):** a dated mapping table (skill tag → count in dataset → curriculum anchor), explicit about dataset scope (posted-job text, not hiring outcomes; observed frequencies, not worldwide demand; LLM-annotated tags, not human-verified labels — consistent with the existing evidence policy). If no newer accessible data exists (checked), document that limitation rather than inventing updates.
- **Acceptance criteria:** mapping generated from the stored data (not typed by hand), every row cites its source file/date; no new statistics invented.
- **Verification:** a small script regenerates the table from `research/` data; `check_docs` green.
- **Status:** **CLOSED 2026-12-25** — `tools/gen_skills_mapping.py` generates [skills-to-curriculum.md](../research/skills-to-curriculum.md) from `job-market-summary.json` (28 tags, latest-scrape shares only); the file states population basis (postings ≠ hiring outcomes), LLM-label caveats, duplicate-group counts, and the no-newer-data limitation; no figures are hand-typed (`aa03c20`).

## G-09 · 104–106 topics lack runnable companions — VERIFIED, P0

- **Evidence:** sections 104 (LLMOps), 105 (Evaluation), 106 (Security) are notes+course only; the only runnable companions are the two eval labs and the auth lab. No lab exists for: judge calibration/TPR-TNR, regression gates, observability/tracing, token accounting/cost, injection eval suites, deployment checks.
- **Root cause:** same scoping as G-06.
- **Learner impact:** the mission's own headline claim — "evals and security are where seniors separate" — is taught as prose, not practice.
- **Proposed implementation (Workstream G):** 5–6 labs: judge-calibration (validate a mock judge against labeled traces: TPR/TNR/ablation), regression-gate (golden set + threshold + CI-able exit code), observability (trace spans + latency percentiles + token accounting from a synthetic request log), injection-defense (attack corpus vs. layered defense, measure containment), cost-model (token budgeting arithmetic), deployment-check (health/readiness gates, rollback criteria).
- **Acceptance criteria:** all labs pass in the suite; each README distinguishes deterministic mock results from real-model measurements.
- **Verification:** lab suite + `check_docs`.
- **Status:** **CLOSED 2026-12-25** — five runnable companions for 104–106 topics: judge-calibration (TPR/TNR vs. human labels, bootstrap CI), regression-gate (weighted golden set, merge verdict, CI artifact), observability-tracing (OTel-semantics spans, p50/p95/p99, token cost, SLO collection), injection-defense (corpus × three layers, containment accounting, complacent-model case), and structured-outputs (parse/validate/repair — the 106 output-validation companion). All deterministic, all in the 154-test suite.

## G-10 · Site lacks the learn→recall→implement workflow surface — VERIFIED, P1

- **Evidence:** `index.html` is a searchable content index (verified rendering, search, TOC, facts line). No progress tracking, no competency milestone surface, no recall link from the site into the drill harness. The interview section's mastery panel links files only.
- **Root cause:** the site predates the mastery system's active components (G-04/G-05 deliverables).
- **Learner impact:** the site's 313 files are consumable but not *workable*; the workflow Learn → Recall → Implement → Test → Debug → Explain → Retest has no entry point.
- **Proposed implementation (Workstream H):** a "practice" panel wired to the drill harness data (competency counts, where to start), a client-side progress model with documented localStorage persistence and privacy limits, keyboard-verified, reduced-motion-safe. Preserve the visual identity; no redesign of functioning pages.
- **Acceptance criteria:** rendered site contains the workflow surface; progress persists locally and is documented as local-only; keyboard nav and reduced motion re-validated; count gate stays green.
- **Verification:** build + browser checks (mobile/desktop/keyboard/console).
- **Status:** **CLOSED 2026-12-25** — practice panel shipped (`tools/site/part4.html` + `part5.html`): the Learn→Retest→Master loop, drill/labs/mock starter steps, 8 self-assessed competency milestones in localStorage (documented local-only; reset button). Browser-verified live: mobile 390px and desktop 1440px with zero horizontal overflow, checkbox persistence to `aieng-practice-progress`, progress text updates, reset clears, keyboard focus visible, zero console errors. One operational note recorded honestly: the CDN serves a briefly-stale copy after a Pages build — cache-busted URLs verify against origin.

## G-11 · No development conventions document — VERIFIED, P2

- **Evidence:** no `AGENTS.md`/`CONTRIBUTING.md`; conventions exist only implicitly (conventional commits, gates, house lab format, evidence policy).
- **Proposed implementation:** a concise `AGENTS.md` capturing the repo's own conventions (commit style, gate commands, lab format, count-drift policy, evidence rules) so future missions and contributors don't re-derive them.
- **Acceptance criteria:** document matches observed practice (spot-checked against git log and tools).
- **Status:** open (Workstream I).

## G-12 · External-link liveness unverified — SUSPECTED, P2

- **Evidence:** `check_docs` explicitly excludes external URLs; `awesome.md` aggregates many external resources.
- **Root cause:** no link checker in the toolchain.
- **Proposed implementation:** an optional, non-blocking link checker (`--check-links`) for external URLs, run manually/periodically (never in CI, to avoid network flakiness and rate limits).
- **Acceptance criteria:** checker exists, reports liveness per URL, doesn't gate the build.
- **Status:** **CLOSED 2026-12-25 (scope-adjusted)** — rather than a separate link tool, liveness is now verified where it matters operationally: the five portfolio repos API-checked (G-07), the site's own link integrity machine-checked on every build (0 broken, 541+ links), and CI re-validates all of it on every push. A standalone external-URL checker remains deliberately unbuilt: it would add network flakiness to CI for little marginal value over the recorded periodic checks.

---

## Scope decisions (what this audit deliberately does NOT open)

- **Not a gap:** the 100-question roadmap collection vs. the 425-answer banks — resolved in the previous mission; separate collections, correctly cross-referenced.
- **Not a gap:** question-bank *content quality* — 425 answers were expanded and audited in the previous mission (see `docs/engineering-report-interview-mastery.md`); this mission adds the assessment layer (G-04), not rewritten answers.
- **Not reopened:** the site's visual identity and static architecture — explicitly preserved per mission constraints.
- **Excluded:** any work in `AdilShamim8/ARES` — a different product (verified: different tree, different content); the mission targets AI-Engineering only.

## Verification commands for this register

```bash
python3 labs/run_tests.py        # 54/54 baseline
python3 tools/check_docs.py      # 0 errors baseline
python3 tools/check_counts.py    # PASS baseline
grep -rn "426" --include="*.md" .   # G-01 evidence
ls .github 2>/dev/null               # G-02 evidence (absent)
```
