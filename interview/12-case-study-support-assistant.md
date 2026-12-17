# Case Study Exercise — The Customer-Support Knowledge Assistant

> Added November 29, 2026. This is a **practice scenario**, not a reference answer you read — the requirement sheet below is complete, and you should spend 30–45 minutes designing against it on paper or a whiteboard *before* reading past the "Stop here" marker. Sample evaluation data is provided so you must commit to an architecture before seeing how the reference solution reasons about the same numbers. Original scenario and data written for this repository; no claim is made that any company runs exactly this system.

## The brief (what the interviewer hands you)

You are the first AI engineer at **Corridor**, a mid-size e-commerce company (≈ 3,000 tickets/day across email and chat). The support team spends 70% of its time answering questions that the help center already covers, and wants a knowledge assistant embedded in the agent console. A pilot must be measurable in 6 weeks. You have: 1,800 help-center articles (updated ~40/day by the docs team), 2 years of anonymized ticket history (≈ 1.6M tickets, GDPR-cleaned, labeled with resolution outcomes), an existing agent-facing web console, and a mandate that **no customer-facing automation ships without a human in the loop** for the pilot.

Work through, in order, and write your answers before continuing:

### 1. Business goal & success metrics

What must be true in 6 weeks for the pilot to continue? Write one headline metric and two guardrail metrics.

### 2. Functional & nonfunctional requirements

Draft the functional scope (what the assistant does for the agent) and the NFRs: latency, availability, cost per interaction, and the two compliance constraints implied by the ticket data.

### 3. Data requirements

What data do you need at request time, what needs preprocessing, and what is *forbidden* to use? Be specific about the 1.6M-ticket corpus: what is it good for, and what is it *not* good for?

### 4. Baseline before AI

What is the strongest non-LLM baseline for this task? (Hint: it may already exist in the console.) What number does the assistant have to beat, and where does that number come from?

### 5. Architecture

Sketch it: components, request path, and where the human-in-the-loop sits. Label what is synchronous and what is not.

### 6. Evaluation plan

How do you know the assistant is helping, in week 2 and in week 6? Name the offline suite, the online signal, and the failure taxonomy you'll check first.

### 7. Failure & security review

List the top three failure modes you'd expect first and the one security boundary that must never depend on the model.

---

**STOP HERE.** Write your design. The next section is a reference answer, and reading it before yours is committed wastes the exercise — you will pattern-match instead of reason, which is precisely what the real interview punishes.

---

## Sample evaluation data (look after designing — or now, if you have)

These are illustrative synthetic numbers from the pilot's first two weeks of A/B testing (agent console with assistant vs. without, 200 agents per arm):

| Signal | Control arm | Assistant arm |
|---|---|---|
| Median handle time (covered-question tickets) | 6m 10s | 4m 05s |
| Agent edit rate on suggested drafts | — | 41% edited before send; 59% sent as-is |
| Groundedness failures (sampled judge + human audit, 300 suggestions) | — | 4.3% unsupported claims |
| Retrieval recall@5 on 150 labeled questions | — | 0.88 |
| Tickets per agent per day | 22 | 27 |
| Escalation rate (ticket escalated to tier-2) | 18% | 17.4% |
| Agent CSAT ("assistant helpful") | — | 3.6 / 5 |

Questions this data should force: *Is handle time the headline, or tickets/day? What does a 41% edit rate tell you about the drafts — and what would a 95% edit rate have told you? Is recall@5 = 0.88 good enough given the groundedness failures — where do the 4.3% come from? Does escalation barely moving weaken the case, or is it the guardrail working?* If your design didn't already have a sampled judge + edit-rate instrumentation, that's the first fix to your own plan.

---

## Reference answer (compare, don't memorize)

**Goal.** Headline: reduce median handle time on covered-question tickets by ≥30% in the pilot arm, with no regression in escalation rate or ticket CSAT (guardrails). A second-order goal (state it even though it can't be measured in 6 weeks): reduce new-agent ramp time — the assistant is a knowledge router as much as a time-saver.

**Functional scope.** In-console: (1) question → grounded draft answer with article citations, (2) "where is that documented" lookup, (3) next-best-article suggestion on open tickets. Explicitly *out*: auto-responding to customers, tone rewriting beyond light polish, and anything touching refunds without an agent. In the pilot, every draft requires an explicit agent click to send — human-in-the-loop is a product property here, not a config flag.

**NFRs.** Draft latency p50 < 3s (agents will abandon slower), p95 < 6s; console availability unaffected (assistant failure = suggestion pane shows nothing, never blocks the ticket UI); cost ceiling ~$0.01/interaction at pilot scale; **the two compliance constraints**: ticket history is anonymized and EU-resident data must stay in EU processing regions, and nothing the assistant shows an agent may leak another customer's data — so per-tenant scoping on retrieval, and EU-region inference or a documented data-processing agreement.

**Data.** Request-time: the ticket text, customer account facts via internal API (never assumed — fetched), and the help-center index. Preprocessing: the 1,800 articles need structure-aware chunking (they're already curated — chunking should respect their sections), an embedding index updated on the docs team's ~40 edits/day (incremental upsert, not full reindex), and a freshness timestamp per chunk. The **1.6M-ticket corpus** is for offline evaluation and failure mining, *not* for retrieval: it contains customer PII-adjacent content, it encodes past answers (some of which were wrong), and it would poison grounding. It *is* the gold mine for: historical question→resolution pairs to build eval sets, and mining the 30% most common ticket categories for the router. Forbidden: any use of the corpus that puts historical ticket content into suggestion context without scrubbing and sampling review.

**Baseline.** The strongest non-LLM baseline already exists in weaker form: help-center **search** (the console has article search; agents also paste from macros). The honest baseline number is current search-assisted handle time on covered tickets — the 6m 10s control median — and the pilot must beat *that*, not "agents without any tool." If search-with-better-UI closes 50% of the gap, the cheaper system wins; this is the question a good interviewer asks and most candidates haven't asked themselves.

**Architecture.** Ticket opens → (async) question extraction + classification: is it covered/help-center-shaped? Covered → hybrid retrieval (BM25 + dense over the article index; product SKUs and policy numbers make BM25 non-negotiable) → cross-encoder rerank top-20→4 → grounded generation with inline citations, drafted from the retrieved chunks only → suggestion pane (streamed). Not covered or low retrieval confidence → pane shows the three closest articles and no draft (abstention as a designed behavior). Account facts enter via tool/API at request time and appear in the draft only as fetched values, never as model recall. Human-in-the-loop = the send button, owned by the agent; nothing bypasses it in the pilot. Everything suggestion-side is async — the ticket UI is never blocked on the model.

**Evaluation.** Week 2: offline suite on a growing labeled set — retrieval recall@5 (the 0.88 above), groundedness by sampled judge *validated against two human labelers* (the 4.3% figure), abstention correctness on a curated unanswerable set. Online: handle time, edit rate, escalation rate, agent CSAT — with the edit-rate telemetry logged per suggestion (which fields did agents change? that's the taxonomy feeding prompt fixes). Week 6: the A/B readout against the guardrails. **First failure taxonomy to check** (from lab-8 experience): unsupported claims in drafts (4.3% — mostly stale-article drift), retrieval misses on newly edited articles (freshness), and format fights (drafts in a voice agents rewrite). Each gets one owner and one evaluator.

**Failure & security review.** Top three early failures: stale-content drift (docs edit 40 articles/day; a stale suggestion is *confidently wrong policy* — freshness monitoring is a launch requirement, not a v2 feature); retrieval misses on multi-part questions; and edit-rate collapse of trust (one bad suggestion makes agents stop reading — surfaced by per-agent edit-rate telemetry). **The security boundary that never depends on the model**: tool authorization. The assistant's tools (account lookup, article search) are read-only-scoped by the *policy layer* — the model can be fully injected by ticket text and the blast radius stays zero, per the [tool-authorization lab](../labs/tool-authorization/README.md). Ticket text is untrusted input, always.

## Model-selection decision matrix

The question every design must survive: *why this capability set and not simpler/flashier?* Score each option 0–2 per criterion (0 = poor fit, 1 = workable, 2 = strong); justify scores with the brief, not preference:

| Option | Grounding needs | Freshness (40 edits/day) | Cost @3k/day | Debuggability | Verdict for the pilot |
|---|---|---|---|---|---|
| Deterministic software only (search + macros) | n/a | ✅ always fresh | ~$0 | ✅ trivial | Right baseline; fails the drafting-gap the brief targets |
| Fine-tuned small model, no retrieval | ❌ facts stale at train time | ❌ retrain cycle vs 40/day | $ low | ❌ opaque facts | Wrong: knowledge changes faster than training |
| Prompting a frontier model, no retrieval | ❌ invents policy | ❌ | $$ | ❌ no provenance | Fails the citations requirement outright |
| **RAG + prompting (chosen)** | ✅ context-borne, citable | ✅ reindex in minutes | $ | ✅ traceable chunks | **Fits every constraint; the pilot's core bet** |
| RAG + fine-tuned voice/style model | ✅ | ✅ | $$ | ⚠️ two moving parts | v2, *if* edit-rate data shows style (not substance) drives the 41% |
| Autonomous agent (sends, refunds) | ✅ | ✅ | $$$ | ❌ probabilistic control flow | Violates the human-in-the-loop mandate; tail-of-distribution risk |

The composed answer is the senior one: **start at the simplest row that meets the brief (RAG), keep the fine-tune and agent rows as evidence-gated evolutions** — with the sample data above as the kind of evidence that would trigger them. "Recommend the most complex approach by default" fails this round in real interviews; the matrix exists to make the simplest-adequate choice *legible*.

## Grading (how an interviewer would score you)

Using the 0–4 scale from the [mastery system](README.md#the-four-learning-modes): **3** = complete pass through the seven sections with the abstention path, the search-baseline honesty, and at least the read-only tool scoping named. **4** = adds the ticket-corpus insight (eval gold, never retrieval poison), the freshness-monitoring launch requirement, and the model-selection matrix reasoning against the brief's constraints. Below 3 usually means the design skipped the baseline question or the evaluation plan — which is where real loops are actually decided.

<!-- nav-footer -->
---

**Navigate:** [Section hub](README.md) · [Mock interviews →](11-mock-interviews.md) · [System-design bank](questions/04-ai-system-design.md) · [Site index](https://adilshamim8.github.io/AI-Engineering/)
