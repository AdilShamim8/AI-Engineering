# The Foundation Diagnostic — Find Your Weakest Competency in 20 Minutes

> Added November 29, 2026. Sixteen questions, two per competency (A–H) of the [competency framework](00-competency-framework.md). Closed-book: answer each out loud or on paper in under 90 seconds, then score yourself against the criteria. This is a **self-assessment learning tool** — it estimates where your study time pays off best; it predicts nothing about hiring outcomes.

## How to take it

1. For each question, note **0–4** using the scale below (from the [mastery system](README.md#the-four-learning-modes)).
2. Tally per competency (each is the average of its two questions).
3. Anything under **2.5** routes you to that competency's study path in the [map](00-competency-framework.md#competency-map--where-to-study-what).
4. Retest with *different questions* (the [banks](02-questions.md) per competency) — never by re-reading these.

| Score | Meaning |
|---|---|
| 0 | Cannot answer |
| 1 | Partial recognition, major errors |
| 2 | Basic answer, limited reasoning |
| 3 | Correct explanation with a useful example |
| 4 | Correct reasoning, an example, **and** trade-off analysis |

---

## A — Programming & CS

**A1.** You must count token frequencies across 50,000 documents and report the 20 most common tokens. Sketch the approach and give its big-O in documents and vocabulary size. *(3: hash-map counting, O(total tokens); 4: notes vocabulary-size memory, streaming vs. loading all, tie-handling with a heap.)*

**A2.** An API client you wrote failed with a `ConnectionResetError` mid-request. What do you check before retrying, and what do you check before *not* retrying? *(3: transient vs. permanent classification, idempotency concern; 4: the request's side effects decide — idempotency key or no retry.)*

## B — ML foundations

**B1.** A classifier has 99% accuracy on a task where 98% of labels are negative. Is it good? What do you report instead? *(3: the majority-class trap, precision/recall pair; 4: cost-based operating point and the majority baseline reported alongside.)*

**B2.** Define data leakage in one sentence, then give the sneakiest example you can from a *text* pipeline. *(3: future information reaching the model; 4: e.g. near-duplicate documents split across train/eval, or a feature derived from the label.)*

## C — Deep learning & LLMs

**C1.** Write softmax(QKᵀ/√d)V and explain every symbol — then say what breaks if you drop the √d_k. *(3: correct narration, saturating logits; 4: dot-product variance ~d_k reasoning, gradient vanishing through softmax.)*

**C2.** Why does a transformer need positional information at all, and where does it enter — Q, K, V, or the output? *(3: attention is permutation-invariant; encodings added to embeddings. 4: position enters the key/query path (RoPE rotates Q/K), never the values — and can say why that's enough.)*

## D — Applied AI engineering

**D1.** Your RAG answers cite articles that don't contain the claim. Name the three most likely causes and rank them by how you'd check. *(3: retrieval miss vs. generation drift vs. stale index; 4: checks per cause — gold-passage eval, claim-entailment check, freshness audit — in that order of cost.)*

**D2.** When is fine-tuning the wrong answer even though you have 100k labeled examples? *(3: if the failures are knowledge/freshness — facts belong in retrieval; 4: plus: if the behavior is reachable by prompting, or the distribution shifts faster than retraining.)*

## E — Evaluation

**E1.** You have 40 failure traces and one hour. What exactly do you produce, and what do you deliberately not build yet? *(3: open-code → group → count taxonomy; 4: deliberately not build: metrics — evaluators come only for persistent categories.)*

**E2.** Your LLM judge agrees with humans 95% of the time. What two numbers are missing before you trust it? *(3: TPR/TNR on labeled samples; 4: what a 95% could hide — e.g. 99% TNR + 40% TPR means it misses most real failures on imbalanced sets.)*

## F — Production engineering

**F1.** A request's p50 latency is 1.2s and p99 is 11s. Give the two most likely causes of the gap and the first fix for each. *(3: queueing and long-tail prompts; 4: fixes — admission control/batching, prompt trimming/prefix caching; and says why adding GPUs is the wrong first move.)*

**F2.** Why can't you "just retry" a streamed generation that died mid-answer, and what do you do instead? *(3: tokens already delivered — retry re-bills and duplicates; 4: idempotency keys, surfacing partials, or resumable protocols.)*

## G — Safety & security

**G1.** An agent reads customer-uploaded PDFs. Where does an injection attempt live, and what single control contains it best? *(3: in the retrieved content; least-privilege tool scoping; 4: prevention is impossible — containment via scopes, allowlists, approval gates; plus detection loop.)*

**G2.** Why is "we sanitize the input" not a security boundary for LLM prompts? *(3: natural language has no reliable distinction between instruction and data; 4: an instruction is only an instruction to a reader — intent isn't a token property.)*

## H — Interview communication

**H1.** Your interviewer asks something you genuinely don't know. Say your actual next sentence out loud. *(3: honest "I don't know, but here's how I'd reason/find out"; 4: then *demonstrates* the reasoning aloud instead of stopping at the deflection.)*

**H2.** In two sentences: how would you explain *why* your RAG system sometimes refuses to answer? *(3: threshold → abstain → show closest docs; 4: frames refusal as a designed quality feature with its own metrics — false-refusal rate included.)*

---

## Scoring & routing

- **Per competency, average of two questions.** Under 2.5 → study; under 2.0 → start with the linked curriculum note, not the bank.
- **Illustrative mastery thresholds** (learning targets, not hiring predictions): overall ≥ 80% (i.e., ≥ 3.2/4 average) *and* no competency below 60% (2.4/4) before you invest in [mock interviews](11-mock-interviews.md).
- Log your two worst competencies; they become days 26–30 of the [30-day roadmap](../roadmap/interview-30-day.md).

**Route map** — every "under 2.5" sends you to one place: the [competency map](00-competency-framework.md#competency-map--where-to-study-what) row for study notes, labs, and bank questions for that competency, in that order.

<!-- nav-footer -->
---

**Navigate:** [← Competency framework](00-competency-framework.md) · [Section hub](README.md) · [Mock interviews →](11-mock-interviews.md) · [Site index](https://adilshamim8.github.io/AI-Engineering/)