# Mock Interviews — Eight Rounds, Realistic Conditions, Honest Scores

> Added November 29, 2026. Each round below is a *scripted simulation*: the question set, the interviewer's instructions and permissible hints, the follow-up escalation ladder, and grading examples at each score level. Run them with a partner (best), an LLM as the interviewer (good — prompt it to probe "why?" and to refuse hints unless earned), or yourself with a timer and honest scoring (minimum viable). Time limits are real: the most common self-practice failure is untimed comfort.

Scoring uses the [0–4 scale](README.md#the-four-learning-modes); where noted, score **conceptual accuracy, implementation correctness, debugging, and communication** separately. The thresholds are illustrative learning targets, not validated predictors of hiring outcomes.

## How a round works

1. **Setup (2 min):** read the round's *candidate brief* — nothing else. The question sheet comes next.
2. **Round:** questions in order, with the timer running. The interviewer follows the escalation ladder — hints are *permission-gated*, and taking one caps that question's score (a hint taken before attempting scores the floor).
3. **Debrief (10 min):** interviewer scores per rubric, then the candidate reviews *the reasoning gaps*, not the missed answers. Convert every miss into a study route via the [competency map](00-competency-framework.md#competency-map--where-to-study-what).
4. **Retest rule:** you may re-attempt a round only after the routing sends you to different material — **a passing score earned on remembered questions is void.** Different questions, same competency: that's the mastery gate.

---

## Round 1 — Recruiter / HR screening (20 min)

**Candidate brief:** first-contact screen: role fit, background, logistics, compensation expectations. Competency H plus general readiness.

**Question sheet (interviewer asks):**
1. "Walk me through your background in about two minutes — focus on AI work."
2. "What kind of AI engineering role are you looking for — building products, platforms, or models?"
3. "Why this company specifically?"
4. "What are your salary expectations, and are you interviewing elsewhere?"

**Interviewer instructions:** probe vague answers once each ("can you make that concrete with a project?"). Permissible hint: naming *which* project to talk about (caps Q at 3). Red flag to note: claims without any measurable outcome; "AI generalist" with no artifact.

**Grading examples (Q1):**
- **0** — recites a resume chronologically, no AI-relevant thread.
- **2** — clear story but no evidence ("I've worked with LLMs").
- **3** — two-minute arc: background → AI transition → one concrete project with a number.
- **4** — the arc *plus* an explicit role target and why it matches (recruiters forward these).

## Round 2 — Technical fundamentals (45 min)

**Candidate brief:** closed-book concepts across competencies B and C. Expect "explain, then go one level deeper" on every answer.

**Question sheet (sample 6 of 20+ available in the banks):**
1. "Explain how an LLM generates text, step by step, from prompt to token." → probe: "where does temperature act in that pipeline?"
2. "Why do transformers need positional encodings?" → probe: "what would attention compute without them — precisely?"
3. "What's overfitting? Give the smallest example you can construct." → probe: "how would you *detect* it with two data points of evidence?"
4. "Explain the KV cache and why it matters." → probe: "compute its memory size for a given config."
5. "Precision vs. recall — and tell me a case where accuracy is the *wrong* metric."
6. "What does quantization do, and what's the first thing you'd check after applying it?"

**Interviewer instructions:** every answered question earns exactly one "go deeper" probe; that second level is where 3 vs. 4 separates. Hints only *after* a candidate attempts and stalls, and cap at 2. Any recited answer that can't survive its probe scores ≤2.

**Grading (score conceptual accuracy and communication separately):** 4 requires the deeper level unprompted; 3 is a correct first answer plus a decent probe response; 2 survives with hints.

## Round 3 — Python & practical coding (45 min)

**Candidate brief:** write real code. The [coding labs](../labs/README.md) are the practice twin of this round; here it's new problems under time pressure.

**Question sheet (interviewer picks 2):**
1. **Token frequency with a twist:** given text, return the top-k tokens *and* their counts, ties broken alphabetically. (15 min — tests: dict counting, deterministic ordering, edge cases k>unique, empty input.)
2. **Retry wrapper:** implement a function that calls a flaky callable with exponential backoff and a retry cap; classify a provided exception as retryable or not. (20 min — tests: [lab 4](../labs/retry-resilience/README.md) mechanics, time injection, cap semantics.)
3. **Streamed deltas → structured result:** given a list of chunk events, accumulate text, respect a stop phrase, and return text plus a stop reason. (20 min — tests: state machine reasoning, early returns, partial results.)

**Interviewer instructions:** watch for tests-before-bravado (candidates who ask about edge cases score communication higher). Permissible hint: naming the failing edge case *only after* a candidate's own test attempt. The timer is part of the grade: a correct-but-45-minute answer to a 15-minute problem is a 2 in the round's composite.

**Grading (implementation and communication separately):** 4 = working code, stated complexity, edge cases handled or *named* unprompted; 3 = working on the happy path with one miss; 2 = slow-but-correct with hints; below that = study [lab twins](../labs/README.md), not more LeetCode.

## Round 4 — AI application engineering (45 min)

**Candidate brief:** build-and-defend questions over competency D. Expect "when would you *not*" variants — the use-it-when-not discipline.

**Question sheet (interviewer picks 3):**
1. "Design the retrieval for a policy Q&A over 1,800 articles changing daily." → probes: chunking choice, freshness, hybrid vs. dense, reranking budget.
2. "You need JSON from a model 100% of the time. Options?" → probes: prompting vs. function calling vs. constrained decoding; the failure that remains.
3. "Context budget: what goes in the window for a multi-turn assistant, and in what order?" → probes: stable-prefix caching, pruning rules, the middle-position risk.
4. "When is a workflow with one model call better than an agent?" → probes: the autonomy criterion, budgets, what the PM is told.
5. "Add tool calling to an assistant that must never email outside the company. Where does the guarantee live?" → probes: [lab 6](../labs/tool-authorization/README.md).

**Interviewer instructions:** score **conceptual accuracy and trade-off communication separately**; every design choice must survive "why not the alternative." Unprompted trade-off analysis is what 4 means here.

## Round 5 — AI system design (45 min)

**Candidate brief:** one full scenario from the [case-study file](12-case-study-support-assistant.md) or the [design bank](questions/04-ai-system-design.md) — run it *exactly* as the case-study file stages it: brief → 30 minutes design → data reveal → compare. (The case study already contains the interviewer's grading rubric.)

**Interviewer instructions:** interrupt at requirement-clarification if the candidate designs before asking about constraints (cap 3 — real interviewers interrupt too). Permissible hint: "what does the data suggest?" *only after* the candidate commits to a design.

**Grading:** the case study's rubric — 3 = all seven sections with abstention path + honest baseline; 4 = adds the corpus-isn't-retrieval insight + freshness as launch requirement + matrix reasoning.

## Round 6 — Evaluation & debugging (40 min)

**Candidate brief:** you are handed a failing system and must produce an evaluation-driven diagnosis. Competency E plus H.

**Question sheet (interviewer stages it):**
1. "Here are 12 failure traces from a support RAG (provided): categorize them out loud, and tell me what you'd build first and *never build yet*." (15 min)
2. "Your retrieval recall@5 is 0.88 and groundedness failures are 4%. Which do you fix first, and what's the fix?" (10 min) — correct response: diagnose the failure *source* (stale vs. missed vs. ignored context) before ranking fixes.
3. "Design the regression suite that gates this system's prompt changes." (15 min) — probe: "what makes a judge's verdict trustworthy enough to merge on?"

**Interviewer instructions:** the taxonomy question is the round's core — candidates who jump to metrics (RAGAS scores, dashboards) without reading traces score ≤2 regardless of fluency. Debugging is scored separately from communication: a silent, correct analyst and a fluent, wrong one both fail differently, and both need to hear which.

**Grading examples (Q1):** 4 = taxonomy with counts + explicit "no evaluators until categories persist" + names the owner of each category; 3 = clean grouping; 2 = grouping plus premature metric talk.

## Round 7 — Project deep dive (45 min)

**Candidate brief:** your own real project, the [five-part arc](questions/00-deep-dives.md) rehearsed. Expect "why?" three deep.

**Interviewer instructions:** pick the strongest-sounding claim and probe its evidence ("measured how?"); pick one decision and ask for the rejected alternative; ask for the biggest failure and what changed. The escalation ladder is the follow-up list in [deep-dive 9](questions/00-deep-dives.md). Hints are *not permitted* in this round — it's your own project; there is nothing to hint.

**Grading:** score **communication** only here: 4 = every claim survives "how do you know" + first-person ownership + a failure that taught a design change; 3 = complete arc, one unsupported claim patched live; 2 = feature tour with one number.

## Round 8 — Behavioral (40 min)

**Candidate brief:** [STAR-with-honest-metrics](questions/05-behavioral.md) stories. Prepare five: conflict, failure, pushback under pressure, AI-limits communication, and a time you said no.

**Question sheet (interviewer picks 3):**
1. "Tell me about a time a project went wrong and what you did."
2. "Tell me about pushing back on a technical decision."
3. "Describe explaining an AI limitation to a non-technical stakeholder."
4. "Tell me about a time you had to balance shipping fast against quality." → the [prioritization section](questions/05-behavioral.md) is the rehearsal set.

**Interviewer instructions:** every story must contain at least one number ("what did the delay cost?") — vague-scale stories cap at 2. One "and how did the other person see it?" probe per story tests honesty: 4 requires presenting the other side without being asked.

**Grading examples (Q2):** 4 = the pushback had a cost model, a decision rule, and an explicit either/or offered to the decider; 3 = clean pushback, heard; 2 = pushback or compliance without reasoning; 1 = "I just did what was asked."

---

## The mastery gate (illustrative targets, not hiring predictions)

- **Overall ≥ 80%** (composite of all rounds) **and no round below 60%** → you're ready to run the real loops; schedule the [company selection](06-company-and-role-selection.md) sequencing.
- Below the gate: route *each* failed round through the competency map, restudy, then **retest on different questions** — the retest rule above is what makes "mastery" mean anything.
- Log every round: date, score per dimension, two specific gaps. The log from your first mock interview in 2 weeks should show the same two gaps half-closed or routed — that visible delta is the entire value of the system.

<!-- nav-footer -->
---

**Navigate:** [← Foundation diagnostic](10-foundation-diagnostic.md) · [Section hub](README.md) · [30-day roadmap →](../roadmap/interview-30-day.md) · [Site index](https://adilshamim8.github.io/AI-Engineering/)