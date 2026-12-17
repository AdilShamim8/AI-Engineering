# Engineering Report — AI Engineering Interview Mastery

**Repository:** https://github.com/AdilShamim8/AI-Engineering · **Site:** https://adilshamim8.github.io/AI-Engineering/
**Session window:** November 28–29, 2026 (commit `638d83e` → `dffe37a`)
**Commits pushed:** 40, individually, all attributed to AdilShamim8 (1,093 total, API-verified)

---

## 1. Initial repository audit (Phase 1)

- **Baseline:** 1,053 commits, 277 tracked files, 260 markdown, site build green (270 indexed, 436 links, 0 broken), doc checker 0 errors.
- **Recalculated counts (not trusted from memory):** the six question banks hold **425 true answered questions** — Theory 259, Coding 27, Project deep-dive 28, System design 24, Behavioral 44, Home assignments 43. The raw marker count of 427 included 2 false positives (the literal string `**A:**` quoted in prose), which is why counting requires a list-item-anchored regex, not `str.count`.
- **The 100-question roadmap file is a separate collection** (CampusX-adapted, verbatim) — correctly kept separate; totals were never double-counted.
- **Discrepancies confirmed:** README claimed "251 files" vs the site's 270 (and the live tree was about to grow); no test suite existed; no stats-drift protection; 18 subsections had no README (fixed in the prior session); interview content had no learning-system structure (learn/practice/mock/retest), no runnable labs, and no staged design exercise.
- **AGENTS.md:** not present in the repo itself; the workspace's global instructions were followed.

## 2. Research sources actually reviewed (disclosed honestly)

| Source | What was reviewed | Status |
|---|---|---|
| Ghashami & Torkamani, *AI Engineering Interviews* — **public companion site** (aiengineeringinterviews.github.io) | Full topic structure: 14 chapters, 6-part CPU-runnable PyTorch series, serving chapter | ✅ reviewed |
| Same book on O'Reilly | — | ❌ **403, not accessible — no authorized access in this sandbox; no book content used or reproduced** |
| Shankar & Husain, *Evals for AI Engineers* — **public FAQ** (hamel.dev) + archived **evals-skills** repo | Error-analysis workflow (open/axial coding, saturation), judge validation (TPR/TNR), cost ladder | ✅ reviewed |
| ai-evals.com | Site exists, structure reviewed via fetches | ✅ reviewed |
| Chip Huyen, *AI Engineering* — **public resources.md index** | Chapter-organized resource map (model selection, inference, datasets, feedback) | ✅ reviewed |
| OWASP GenAI, MCP docs, PyTorch/HF/sklearn docs | Cited as authoritative references in new content | ✅ linked |

All new content is **original**: independently written explanations, original questions/exercises/fixtures/diagrams-in-text. No proprietary book text, questions, or illustrations were reproduced.

## 3. Prioritized gaps identified → what was done

| Gap | Priority | Fix delivered |
|---|---|---|
| No competency organizing structure | High | `interview/00-competency-framework.md` — competencies A–H, junior bars, non-goals, role types |
| High-yield questions had 1-paragraph answers | High | `interview/questions/00-deep-dives.md` — **10 questions in the full 14-point format** (attention, ft-vs-RAG, eval design, injection, latency, metrics, workflow-vs-agent, leakage, project arc, long-context), each with worked numbers, wrong answers, scoring |
| Zero runnable coding practice | High | `labs/` — **8 labs × (README + starter + tests + reference solution)**, stdlib-only, CPU, deterministic mocks; **54 tests, all passing**; runner + hub |
| Design exercises lacked staged decision practice | High | `interview/12-case-study-support-assistant.md` — ask-then-reveal case with **sample A/B data** and a **model-selection decision matrix** |
| No self-assessment or mock structure | High | `interview/10-foundation-diagnostic.md` (16 questions, routing) + `interview/11-mock-interviews.md` (8 scripted rounds, 0–4 grading, hint gating, mastery gate) |
| No short roadmap for interview deadlines | Medium | `roadmap/interview-30-day.md` — 30 daily entries, active recall + spaced review + achievement criteria |
| **Statistics drift** (251 vs 270 vs reality) | High | `tools/check_counts.py` — **machine-verified counts gate** (index size, README figure, bank answers, lab tests); README corrected to the real scope; `.gitignore` added; **accidentally-committed `__pycache__` bytecode untracked** (a real bug the gate caught) |
| Site's interview section pre-mastery-system | Medium | Site rebuilt: new "Start here — mastery system" panel; all new files indexed (312); lede updated with honest counts |
| Curriculum ↔ practice disconnected | Medium | **Practice chains** added to all six section hubs (101–106): read → lab → questions → mock round |

## 4. Files added and modified

- **Added (16 files):** `interview/00-competency-framework.md`, `interview/10-foundation-diagnostic.md`, `interview/11-mock-interviews.md`, `interview/12-case-study-support-assistant.md`, `interview/questions/00-deep-dives.md`, `roadmap/interview-30-day.md`, `labs/README.md`, `labs/run_tests.py`, 8 × `labs/<lab>/{README.md, starter.py, solution.py, tests.py}` (32 files), `labs/train-test-leakage/fixture.py`, `tools/check_counts.py`, `.gitignore`.
- **Modified:** `README.md` (figure + scope note), `interview/README.md` (four modes, section list), `roadmap/README.md`, `tools/site/part4.html` (mastery panel), `index.html` (rebuilt), section hubs 101/102/104/105/106 (practice chains).
- **Removed from tracking:** 19 `__pycache__` `.pyc` files.

## 5. Before / after (verified numbers)

| Metric | Before | After | Verified by |
|---|---|---|---|
| Answered questions | 425 (README claimed "426") | 425 (claims corrected everywhere) | `check_counts.py` |
| Runnable tests | 0 | **54/54 passing** across 8 labs | `labs/run_tests.py` |
| Indexed files, README claim | 270 claimed / 251 in README text / drift | **312 = 312**, machine-checked | `check_counts.py` PASS |
| Doc integrity | 2,051 targets, 0 errors | **2,315 targets, 0 errors** | `check_docs.py` |
| Site links | 436 | **485, 0 broken** | `build_site.py` |
| Interview-prep entry points | 1 (file list) | **4 modes + 8 mocks + diagnostic + case study + 30-day path** | live site |

## 6. Test commands and results (actually run)

```
python3 labs/run_tests.py        → 8 labs, 54/54 PASS (ALL PASS)
python3 tools/check_docs.py      → 277 docs, 563 fences, 2,315 targets, 0 errors
python3 tools/check_counts.py    → COUNT GATE: PASS (all published figures match)
python3 tools/build_site.py      → 312 files, 485 links, 0 broken
```

Development-time test catches worth reporting: the attention tests caught a wrong hand-computed expectation (fixed in the test, solution was right); the SSE tests caught a test-helper that emitted Python repr instead of JSON (helper fixed); the lab runner had a module-collision bug across labs in one process (fixed with per-lab module isolation); the count gate caught (a) untracked-file drift, (b) the `__pycache__` commits, and (c) a README over-bump. **All five finds were fixed before their commits went green.**

## 7. Website build and deployment status

- GitHub Pages: **latest build `built` for HEAD (`dffe37a`)**, verified via API.
- Live site: HTTP 200, **byte-identical to the local build** (verified twice, cache-busted).
- Render: no horizontal overflow at 390px and 1440px; zero console errors; TOC, search, and facts line all functional; the new mastery-system panel renders with 4+ entry links.
- **Limitation:** automated accessibility (screen-reader pass, keyboard-only navigation) was not exhaustively audited this session; the site kept its existing keyboard-accessible patterns (real `<a>` links, semantic headings) and the new content adds no interactive controls — a dedicated a11y audit remains open.

## 8. Remaining limitations

1. **Paid books untouched:** the O'Reilly titles were 403-unavailable; only public companion material was reviewed, and the report says so. Full-book coverage is *not* claimed.
2. The mock-interview scoring thresholds (80% / 60%) are **illustrative learning targets**, not validated predictors of hiring outcomes — stated as such in every file that uses them.
3. The case study's A/B numbers are **synthetic teaching fixtures**, labeled as illustrative.
4. Interview-prevalence claims in legacy files were left qualified-but-unverified, per the repo's evidence policy — no invented statistics were added.
5. A deeper accessibility pass and CI wiring (GitHub Actions running the three gates) are the natural next steps; the gates are ready to be plugged in as-is.

## 9. Commit reference

40 commits, pushed one at a time under **AdilShamim8**, `638d83e..dffe37a` on `main` (repository now at **1,093 commits**, 1,093/1,093 attributed to the account, GitHub-API-verified). Highlights: `69ad5c0` framework · `08907d6..73ab639` ten deep-dives · `fae9872..c3d438b` labs + runner · `60b9cde` case study · `1256f15` mocks · `8ae5b71` 30-day roadmap · `a1fdee2` count gate · `bc27b48` site mastery panel · `18b648f..cfbddc2`-range hub chains.

*Report generated November 29, 2026. Every number above was recomputed from the checkout at report time.*
