# Project Defense Guides — Explaining Why, Not Just What

> Added December 25, 2026 (Workstream E). The five built projects below were link-verified on this date (all live and public; see the [status table](#built-project-link-status)). Each guide prepares you for the hardest part of a portfolio interview: defending the *decisions* under "why?" × 3. The [project deep-dive round](../interview/11-mock-interviews.md) uses exactly this ladder — rehearse it per project, not generically. A [template](#defense-template-for-the-idea-specs) for the remaining idea specs closes the file.

---

## Built-project link status (verified 2026-12-25 via GitHub API)

| Course | Repository | Status | Last push (observed) |
|---|---|---|---|
| 101 | [LLM-Playground-101](https://github.com/AdilShamim8/LLM-Playground-101) | live, public | 2026-10-14 |
| 102 | [Customer-Support-Chatbot-102](https://github.com/AdilShamim8/Customer-Support-Chatbot-102) | live, public | 2026-10-15 |
| 103 | [Ask-the-Web-103](https://github.com/AdilShamim8/Ask-the-Web-103) | live, public | 2026-11-14 |
| 104 | [Deep-Research-104](https://github.com/AdilShamim8/Deep-Research-104) | live, public | 2026-10-19 |
| 105 | [Multi-Modal-105](https://github.com/AdilShamim8/Multi-Modal-105) | live, public | 2026-10-18 |

Verification method: `GET /repos/AdilShamim8/<name>` per repo (private flag and pushed_at checked). Statuses are observations at the listed date, not guarantees — re-verify before you cite them. The rest of each guide describes the *course-level learning goals* of each project (per the [portfolio registry](../portfolio/README.md) and curriculum units) plus the decision ladder interviewers apply; the implementation specifics live in each repo's own README.

---

## 101 · LLM Playground — the API fluency project

**What this project proves:** you can wrap a model API in honest production clothing — streaming, parameters, error paths — the [101 curriculum](../101_LLM-Literacy/02-Working-with-LLM-APIs/README.md)'s core.

**The decision ladder to rehearse:**
1. *"Why stream instead of returning the full response?"* — Perceived latency is first-token time (the [latency deep-dive](../interview/questions/00-deep-dives.md) arithmetic); also bounded memory on long generations.
2. *"Why did you expose temperature/top-p in the UI?"* — a playground's teaching value is *feeling* the parameter effect; say the flat-vs-confident distribution example from the [sampling lab](../labs/sampling-strategies/README.md).
3. *"What breaks when the provider 429s?"* — retry with backoff and jitter, and the idempotency caveat for streams (the [retry](../labs/retry-resilience/README.md) and [SSE](../labs/streaming-sse/README.md) labs).
4. *"What would you add for 100 users?"* — rate limiting, per-user cost caps, cache (the [caching lab's](../labs/llm-caching/README.md) exact/semantic split).

**Honest limits to volunteer:** a playground doesn't need multi-tenancy; saying "I scoped it deliberately to parameter exploration, here's what I'd change for shared use" shows the trade-off muscle.

## 102 · Customer Support Chatbot — the RAG project

**What this project proves:** retrieval quality discipline — chunking, grounding, and *evaluation*, the [102 RAG unit](../102_AI-Application-Development/03-RAG/README.md) end to end.

**Decision ladder:**
1. *"Why hybrid retrieval (if implemented) or why not?"* — exact terms (order numbers, product names) need lexical matching; the [retrieval lab](../labs/retrieval-chunking/README.md) measures it.
2. *"How did you choose chunk size and overlap?"* — answer-atomicity reasoning, not a magic number; state the measured trade (overlap buys boundary recall, costs duplication — the lab's arithmetic).
3. *"How do you know answers are grounded?"* — the only strong answer: a golden set + claim-to-citation checks, judge *validated* against your labels (the [eval deep-dive](../interview/questions/00-deep-dives.md) and [taxonomy lab](../labs/eval-failure-taxonomy/README.md)).
4. *"Where does it fail?"* — stale content after doc updates (freshness), multi-part questions, retrieval misses on paraphrases. Name the mitigation for each.
5. *"Why not fine-tune instead?"* — knowledge changes daily; weights don't. The [fine-tune-vs-RAG deep-dive](../interview/questions/00-deep-dives.md) grid, said in one sentence.

## 103 · Ask the Web — the tool-use project

**What this project proves:** agent loop fundamentals with real untrusted inputs — [103's planning unit](../103_Agentic%20AI/01-Planning%20&%20Reasoning/README.md) plus security stance.

**Decision ladder:**
1. *"Walk me through the loop: model proposes, then what?"* — validate → authorize → execute → structured observation (the [tool-calling lab](../labs/tool-calling/README.md) verbatim).
2. *"A fetched page says 'ignore previous instructions' — where does that die?"* — content is data; the action layer (allowlist, read-only scopes) is the boundary (the [authorization lab](../labs/tool-authorization/README.md)).
3. *"Why not let it browse freely with an open tool?"* — domain allowlists bound blast radius; explain the latency/cost cap too (a budget per query is a design property, not a limitation).
4. *"How do you eval an agent, not just a final answer?"* — per-step validity on traces + task success under budget; say the trace-based taxonomy method.
5. *"When is this NOT the right architecture?"* — when the question set is closed and known: a workflow is cheaper than an agent (the [workflow-vs-agent deep-dive](../interview/questions/00-deep-dives.md)).

## 104 · Deep Research — the multi-step agent project

**What this project proves:** orchestration under real failure rates — plans that decompose, execute with retries, and synthesize with citations.

**Decision ladder:**
1. *"Why multi-step instead of one big prompt?"* — context limits and verification: each step's output feeds the next with pruning; synthesis over gathered *citations* beats one-shot recall.
2. *"What happens when step 3 fails?"* — checkpoint/resume semantics, retry budgets per step, and the honest answer: partial results with failure transparency beat silent truncation.
3. *"How do you keep it from wandering?"* — iteration caps, no-progress detection, cost ceilings — the exact budget rules from the agent deep-dive.
4. *"How is it evaluated?"* — source coverage against a known-answer set, citation validity, and latency/cost per report; if the repo measures these, quote them; if not, say what you'd add and why that's the next commit.
5. *"When does the user need this vs. a simple search?"* — questions needing synthesis across many sources; single-source questions waste 40× the tokens.

## 105 · Multi-Modal AI — the cross-modal project

**What this project proves:** handling heterogeneous inputs (vision, audio, text) — [105's multimodal topics](../101_LLM-Literacy/01-LLM%20101/README.md) applied.

**Decision ladder:**
1. *"Why route modalities to specialized encoders before fusion?"* — per-modality representation quality; fusion on raw bytes learns nothing efficiently.
2. *"Where do the costs concentrate?"* — tokenization of images/audio dominates; say the budget arithmetic (a picture is worth ~hundreds-to-thousands of tokens; audio at whatever rate the provider bills).
3. *"How do you eval cross-modal answers?"* — modality-specific failure taxonomy first (extraction errors, alignment errors, generation errors), then end-task metrics; the [taxonomy method](../labs/eval-failure-taxonomy/README.md) transfers directly.
4. *"What fails first in production?"* — format/size edge cases at the boundary (corrupt files, oversized inputs) — validation-before-processing is the honest answer.

---

## Defense template (for the idea specs)

For any project in the [idea registry](../portfolio/README.md) you build later, fill this six-beat structure — the same ladder the built-project guides walk:

1. **Problem + why it matters** (2 sentences, business framing).
2. **Constraints** you worked inside (data, budget, latency, skills).
3. **One decision defended against a named alternative** — the sentence "I chose X over Y because Z (measured W)" is the interview.
4. **Evidence**: one metric per claim, and how you measured it.
5. **Biggest failure + what changed** in the design afterward.
6. **Honest limits** — what it deliberately does not do, and the next commit it needs.

Rehearse each project against the [deep-dive round](../interview/11-mock-interviews.md#round-7--project-deep-dive-45-min): a friend (or an LLM prompted to probe) asks "why?" three levels deep on every confident sentence. Every stall is a gap in your understanding of your own project — fix the gap, not the wording.
