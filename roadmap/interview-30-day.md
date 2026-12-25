# The 30-Day Interview Roadmap

> Added November 29, 2026. A focused, six-week-crunch-sized preparation path that *sequences existing material* — every day points at lessons, banks, labs, and mocks that already exist in this repository; nothing here duplicates them. The [100-day accelerated roadmap](accelerated-roadmap/README.md) remains the full-learning path and the [full roadmap](full-roadmap/README.md) the complete curriculum; this 30-day plan is for interview readiness on a deadline, assuming you already program (Python) at a working level. If you're starting from zero ML/AI, do [days 1–10 of the accelerated roadmap](accelerated-roadmap/README.md) first.

## How this schedule works

- **Active recall only.** Every day has closed-book retrieval questions — answer them *before* opening the linked lesson. Reading without retrieval is the illusion this schedule exists to break.
- **Spaced review.** Days repeat earlier material at growing intervals (the ⏰ marks). Do the review *before* new material.
- **Achievement criteria.** Each day ends with a falsifiable check. If you can't meet it, the day isn't done — repeat it before advancing; the schedule absorbs one repeat-week.
- **Time budget:** ~2–3 hours/day (weekdays), ~4 (weekend days). All materials are free and local: [curriculum](../101_LLM-Literacy/README.md), [banks](../interview/02-questions.md), [labs](../labs/README.md), [mocks](../interview/11-mock-interviews.md). Run every "closed-book" step through the [drill harness](../interview/drill/README.md) (`python3 interview/drill/drill.py session --competency X --n 5 --seed <new>`): it hides answers, times you, and reshuffles per seed.
- **Scoring:** the 0–4 scale from the [mastery system](../interview/README.md#the-four-learning-modes); keep a one-line log per day: date, weakest question, tomorrow's review item.

---

## Week 1 — Foundations that interviews screen on (Days 1–5)

### Day 1 — Baseline and plan
- **Objective:** know exactly where you stand; every later day is routed by this.
- **Study:** [competency framework](../interview/00-competency-framework.md) (30 min), then take the [foundation diagnostic](../interview/10-foundation-diagnostic.md) closed-book.
- **Retrieval (closed-book):** from memory, write the eight competencies and one junior-bar fact each.
- **Practical:** log your 3 lowest competencies; circle the days below that target them.
- **Achieved when:** your diagnostic log names 3 competencies with scores and study routes.
- **Review schedule:** re-diagnose on Day 15 and Day 29 — with different questions.

### Day 2 — ML fundamentals I
- **Objective:** splits, metrics, and the confusion matrix — the gate questions of every screen.
- **Study:** [102 fine-tuning fundamentals](../102_AI-Application-Development/05-Fine-Tuning/1.%20Fine-Tuning%20Fundamentals.md) + [deep-dive 6](../interview/questions/00-deep-dives.md) (metrics).
- **Retrieval:** "define precision and recall from the matrix, and say when accuracy lies" — out loud, 90 seconds, no notes.
- **Practical:** [lab 2 — metrics from scratch](../labs/metrics-from-scratch/README.md), starter only, then tests.
- **Achieved when:** lab 2 passes 7/7 from your own implementation, and you can write the 2×2 matrix from memory with both denominators.
- ⏰ *Review on Day 5.*

### Day 3 — ML fundamentals II: leakage and shift
- **Objective:** the 99%-offline/62%-production story — reproduce it, fix it.
- **Study:** [deep-dive 8](../interview/questions/00-deep-dives.md).
- **Retrieval:** "three classic leaks, one sentence each, and the split protocol that prevents each."
- **Practical:** [lab 3 — leakage](../labs/train-test-leakage/README.md).
- **Achieved when:** lab 3 passes and you can explain, in one spoken minute, why the leaky split scored higher *on the same model*.
- ⏰ *Review on Day 6, Day 14.*

### Day 4 — LLM mechanics I: generation pipeline
- **Objective:** tokens → logits → sampling → next token, narrated with the right vocabulary.
- **Study:** [LLM 101 note 1](../101_LLM-Literacy/01-LLM%20101/1.%20What%20Is%20a%20Large%20Language%20Model%20%28Conceptual%20Layer%29.md) + the [sampling strategies answer](../interview/questions/01-theory.md).
- **Retrieval:** "walk me from prompt to first token" (120 seconds), then "where does temperature act?" without notes.
- **Practical:** write a 20-token "generation" by hand: given fake logits for a 5-word vocab, pick tokens greededy vs. top-p (k=0.9) with dice. Feel the difference.
- **Achieved when:** your 120-second narration survives "go deeper" twice.
- ⏰ *Review on Day 7.*

### Day 5 — LLM mechanics II: attention
- **Objective:** softmax(QKᵀ/√d)V with numbers — the most-asked question in the field.
- **Study:** [deep-dive 1](../interview/questions/00-deep-dives.md).
- ⏰ **Review first:** Day 2's metrics from memory (2 min).
- **Retrieval:** "why √d_k, and what breaks without the causal mask?" closed-book.
- **Practical:** [lab 1 — attention](../labs/attention-softmax/README.md); hand-verify the worked example before running tests.
- **Achieved when:** lab 1 passes and you can compute the lab's 2-token output by hand in under 3 minutes.
- **Weekend checkpoint:** 30 minutes — re-run your two worst labs' failing tests from memory of the *reason*.

### Day 6 — Transformer architecture (weekend session, ~4h)
- **Objective:** the full block: attention + MLP + residuals + norms + positions, drawn and narrated.
- **Study:** [transformer architecture note](../101_LLM-Literacy/01-LLM%20101/2.%20Transformer%20Architecture%20%28System%20Layer%29.md).
- ⏰ **Review first:** Day 3's leak taxonomy from memory (3 min).
- **Retrieval:** draw the block from memory; label where positions enter; explain multi-head to a junior in 90 seconds.
- **Practical:** teach-back: record yourself explaining attention→output projection with shapes (B,T,C). Watch it once. Cringe, fix, re-record.
- **Achieved when:** the whiteboard drawing has no missing residuals and you never say "magic."

### Day 7 — Self-assessment + rest
- **Objective:** consolidate; catch drift early.
- ⏰ **Review:** Day 4's generation narration, one pass.
- **Practical:** score yourself on [theory bank](../interview/questions/01-theory.md) "LLM Theory" section questions 1–10, closed-book; route misses.
- **Rest:** half the day, actually. Cramming day 7 beats cramming day 29.

---

## Week 2 — Applied AI engineering (Days 8–14)

### Day 8 — Prompting as engineering
- **Objective:** prompts as tested artifacts, not incantations.
- **Study:** [prompt engineering unit](../101_LLM-Literacy/02-Prompt%20Engineering/README.md) + [structured output topic](../interview/questions/01-theory.md).
- **Retrieval:** "JSON mode vs function calling vs structured outputs — which guarantees what?"
- **Practical:** write 5 test cases for a prompt you actually use; run them; log failures in a mini-taxonomy (lab 8's three categories).
- **Achieved when:** you can name 2 failure modes your prompt exhibits and the cheapest evaluator for each.

### Day 9 — Retrieval I: chunking and search
- **Objective:** the retrieval pipeline end-to-end, with the levers named.
- **Study:** [RAG unit notes 1–3](../102_AI-Application-Development/03-RAG/README.md).
- **Retrieval:** "hybrid vs dense, and why BM25 refuses to die" — 60 seconds.
- **Practical:** [lab 7 — retrieval](../labs/retrieval-chunking/README.md).
- **Achieved when:** lab 7 passes and you can explain what overlap *buys* and what it *costs*.
- ⏰ *Review on Day 12.*

### Day 10 — Retrieval II: evaluation and groundedness
- **Objective:** the RAG Triad + groundedness as a designed check.
- **Study:** [deep-dive 3](../interview/questions/00-deep-dives.md) + [RAG evaluation note](../102_AI-Application-Development/03-RAG/6.%20RAG%20Evaluation%20&%20Benchmarking%20%28RAGAS%2C%20TruLens%2C%20DeepEval%29.md).
- **Retrieval:** "context relevance vs groundedness vs answer relevance — which leg fails for which failure?"
- **Practical:** take 10 answers from any RAG you've built (or lab 7's); label each groundedness failure; write the one-line evaluator spec for the top category.
- **Achieved when:** your taxonomy has counts and one spec'd evaluator.

### Day 11 — Fine-tune vs RAG vs prompting
- **Objective:** the decision framework, defensible with costs.
- **Study:** [deep-dive 2](../interview/questions/00-deep-dives.md).
- **Retrieval:** the know/see/behave/can-do grid from memory, with one technique per cell.
- **Practical:** for 3 failure scenarios you've actually seen (write them if you haven't), pick the technique and the measured gap it closes.
- **Achieved when:** you can say, with numbers, when fine-tuning pays for itself over prompting.

### Day 12 — Agents & tool calling
- **Objective:** tool calling mechanics + when autonomy earns its premium.
- **Study:** [deep-dive 7](../interview/questions/00-deep-dives.md) + [tool-calling topic](../interview/questions/01-theory.md).
- ⏰ **Review first:** Day 9's retrieval levers, 3 min.
- **Retrieval:** "what's an agent, in one sentence, and what does a workflow not get you?"
- **Practical:** [lab 6 — tool authorization](../labs/tool-authorization/README.md) — while implementing, say out loud which rule stops the poisoned-résumé attack and where the model sits relative to that rule.
- **Achieved when:** lab 6 passes and "the model is not the boundary" comes out of your mouth unprompted.

### Day 13 — Context engineering
- **Objective:** budgets, ordering, compression — the 2026 differentiator.
- **Study:** [deep-dive 10](../interview/questions/00-deep-dives.md) + [context unit](../101_LLM-Literacy/03-Context%20Engineering/README.md).
- **Retrieval:** "three things that degrade at 200k tokens and one mitigation each."
- **Practical:** sketch the token budget (system prompt, tools, history, retrieved, reserve) for a feature you know; cut it 50%.
- **Achieved when:** your cut has rules, not vibes — and you can state the position-effect reasoning for your ordering.

### Day 14 — Mock day (weekend, ~4h)
- **Objective:** pressure-test Weeks 1–2.
- ⏰ **Review:** Day 3 leakage + Day 6 block drawing.
- **Practical:** run [mock rounds 2 + 3](../interview/11-mock-interviews.md) (fundamentals + coding) with a partner or a strict timer; score honestly with the rubrics.
- **Achieved when:** both rounds are scored with two logged gaps each — the gaps route Week 3's reviews.

---

## Week 3 — Evaluation, safety, production (Days 15–21)

### Day 15 — Re-diagnose
- ⏰ **Review:** re-take the diagnostic with the banks' alternative questions per competency (not the same 16); log movement since Day 1.
- **Achieved when:** you can name your two weakest competencies *with evidence from this week's mocks and the re-test*.

### Day 16 — Evaluation methodology
- **Objective:** error analysis before metrics — the workflow, verbatim.
- **Study:** [deep-dive 3](../interview/questions/00-deep-dives.md) again — this time for the *sequence*.
- **Retrieval:** "40 traces, one hour: what do you produce and what do you refuse to build yet?"
- **Practical:** [lab 8 — failure taxonomy](../labs/eval-failure-taxonomy/README.md).
- **Achieved when:** lab 8 passes and your "refuse to build yet" list has reasons.

### Day 17 — LLM-as-a-judge, validated
- **Objective:** judges as measured instruments.
- **Study:** [judge depth topic](../interview/questions/01-theory.md) + [105's judge note](../105_AI-Evaluation/02-llm-as-a-judge.md).
- **Retrieval:** "TPR and TNR, and what '95% agreement' can hide."
- **Practical:** write the calibration plan (sample size, labels, thresholds) for a judge on your own feature; if none, spec one for lab 8's traces.
- **Achieved when:** your plan states what makes the judge *not* ship.

### Day 18 — Safety & injection
- **Objective:** containment as architecture.
- **Study:** [deep-dive 4](../interview/questions/00-deep-dives.md) + [106 injection note](../106_AI-Security-Safety/02-prompt-injection-defense.md).
- **Retrieval:** "name the layer where the poisoned résumé dies, and why layers 1–2 aren't the defense."
- **Practical:** extend lab 6's policy with one tool from your own project idea; write the three test cases that would catch a policy regression.
- **Achieved when:** you can deliver the "contain, don't prevent" line with the worked example.

### Day 19 — Production wrapping
- **Objective:** retries, timeouts, budgets — the code around the model.
- **Study:** [deep-dive 5](../interview/questions/00-deep-dives.md) + [coding drills](../interview/questions/02-coding.md).
- **Retrieval:** "the two latency phases and the first lever for each."
- **Practical:** [lab 4 — retry](../labs/retry-resilience/README.md) then [lab 5 — streaming](../labs/streaming-sse/README.md) (the pair).
- **Achieved when:** both pass and you can name each lab's classic production bug from memory.

### Day 20 — Cost engineering
- **Objective:** routing, caching, batch — with numbers.
- **Study:** [cost topics](../interview/questions/01-theory.md).
- **Retrieval:** "three levers by impact, and the one you'd pull first for a 500-requests/day feature."
- **Practical:** price a real feature end-to-end (model mix, cache hit rate assumption, batch share) — the [cost-model question](../interview/questions/01-theory.md) as a worksheet.
- **Achieved when:** your one-page cost model has an assumption list.

### Day 21 — Mock day (weekend, ~4h)
- **Practical:** [mock rounds 6 + 8](../interview/11-mock-interviews.md) (evaluation & debugging + behavioral). Score, log gaps.
- **Achieved when:** round 6's taxonomy question hits 3+ and every behavioral story contains a number.

---

## Week 4 — System design & the project story (Days 22–28)

### Day 22 — System design method
- **Objective:** the 5-step structure internalized (requirements → AI/non-AI boundary → pipeline → infrastructure → trade-offs).
- **Study:** [design bank's how-to-prepare section](../interview/questions/04-ai-system-design.md).
- **Retrieval:** the five steps from memory, with the time budget per step.
- **Achieved when:** you can run the structure on a fresh prompt in 30 minutes on paper.

### Day 23 — Case study, first run
- **Study:** [the support-assistant case study](../interview/12-case-study-support-assistant.md) — but **stop at the marker**, do the design first, as instructed.
- **Practical:** 45-minute design; only then read the reference answer and grade yourself against its rubric.
- **Achieved when:** you have a written design + a graded gap list (the case's rubric is the grader).

### Day 24 — Model selection matrix fluency
- **Objective:** simplest-adequate as a defended default.
- **Study:** the case's [decision matrix](../interview/12-case-study-support-assistant.md) + [deep-dive 2](../interview/questions/00-deep-dives.md).
- **Retrieval:** score all six matrix rows for a *different* product you know; justify each 0/1/2 in one sentence.
- **Achieved when:** you can explain why "agent" is usually row six, not row one — with the evidence trigger that would promote it.

### Day 25 — Project arc, written
- **Study:** [deep-dive 9](../interview/questions/00-deep-dives.md).
- **Practical:** write your own five-beat arc (≤250 words, one number per claim); hand it to a friend for triple-"why" (or do it solo with the rubric).
- **Achieved when:** no claim survives un-numbered and no "we" hides a decision you made.

### Day 26 — Project arc, spoken
- **Practical:** 3 recorded run-throughs of the arc: 120s, 90s, 60s. Each must keep the numbers.
- ⏰ **Review:** Day 16's eval workflow, 5 min.
- **Achieved when:** the 60-second version still names the decision, the alternative, and the metric.

### Day 27 — Mock: system design
- **Practical:** [mock round 5](../interview/11-mock-interviews.md) with the design bank's [case studies](../interview/questions/04-ai-system-design.md) as the scenario — one full 45-minute round, scored.
- **Achieved when:** the seven sections all appear, abstention path included.

### Day 28 — Mock: project deep dive
- **Practical:** [mock round 7](../interview/11-mock-interviews.md) — your arc against the "why x3" escalation ladder.
- **Achieved when:** every probe lands on evidence, and the failure beat teaches a design change.

---

## Days 26–30 sequencing note
(If your Week 4 days shifted — the schedule assumes the mock days absorb one repeat each.)

## Week 5 — Mocks, weaknesses, retest (Days 26–30)

> Use whichever competency your logs say, one per day. The pattern for all five days is identical:

**Daily pattern (repeat for your weakest five, in order):**
1. ⏰ **Morning review (30 min):** the competency's ⏰-marked days, retrieval-only.
2. **Targeted study (60 min):** the routed curriculum note + the competency's bank questions *closed-book*.
3. **Practical (60 min):** the paired lab re-solved from a blank starter, or a bank exercise written out fully.
4. **Mock drill (45 min):** the round from [mock interviews](../interview/11-mock-interviews.md) that tests it — on *different questions* than any earlier attempt.
5. **Log:** score, two gaps, tomorrow's ⏰ item.

### Day 26 (if unshifted): A/B-day — Python coding under time
**Achieved when:** [round 3](../interview/11-mock-interviews.md) hits 3+ on implementation *and* communication, from unseen problems.

### Day 27 (if unshifted): A/B-day — evaluation
**Achieved when:** you can produce a taxonomy from cold traces in 15 minutes.

### Day 28: Weakness day — your lowest diagnostic competency
**Achieved when:** re-scored at 3+ with different questions.

### Day 29 — Full re-diagnostic + company plan
- ⏰ **Re-diagnose:** the full 16 again (or bank equivalents) — compare Day 1.
- **Practical:** write your [company-selection tier list](../interview/06-company-and-role-selection.md): 3 reach, 8–12 target, 3 safety, with the sequencing plan.
- **Achieved when:** your target list has 8+ companies with a one-line "why" each, and your diagnostic shows no competency under 2.5.

### Day 30 — Final mock: the full loop
- **Practical:** one complete simulated loop: rounds 1 → 2 → 5 → 7 back-to-back with breaks (half a day). Score the composite.
- **Achieved when (the mastery gate, illustrative):** composite ≥80%, no round <60% — and every logged gap from Days 1–29 is closed or consciously routed. **You do not pass by remembering questions — you pass by answering new ones.**

---

## After Day 30

- Start your [safety-tier interviews](../interview/06-company-and-role-selection.md) while sharp; reach-tier last.
- Keep the daily log going — Days 31+ alternate: one day lab re-solve (spaced), one day one mock round, one day rest.
- Every real interview you do: same-day debrief, one taxonomy entry, one new practice question written from it. Your prep material should grow with your experience — that's the [evidence policy](../research/evidence-policy.md) applied to yourself.

<!-- nav-footer -->
---

**Navigate:** [← Roadmap hub](README.md) · [Accelerated 100-day →](accelerated-roadmap/README.md) · [Interview section](../interview/README.md) · [Site index](https://adilshamim8.github.io/AI-Engineering/)