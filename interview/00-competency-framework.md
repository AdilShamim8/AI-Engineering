# The AI Engineering Interview Competency Framework

> Added November 29, 2026. This framework organizes everything in the [interview section](README.md) around eight competencies, so you can diagnose what you're weak in and study that specifically instead of reading files cover to cover. The structure follows the public companion site of Ghashami & Torkamani's *AI Engineering Interviews* (14 listed chapters — pretrained models, prompting, RAG and agents, evaluation, ML foundations, transformers, data preparation, training, fine-tuning, alignment, reasoning models, inference, long context) cross-checked against this repository's own [reproduced job-posting analysis](../research/README.md) and the public evaluation methodology of Shankar & Husain's *Evals for AI Engineers* (error analysis first; judges validated against human labels). The books themselves were not republished here; only the public companion-site topic structure was used, plus independently written explanations.

---

## How to use this framework

1. Take the [foundation diagnostic](10-foundation-diagnostic.md) — 16 quick questions, two per competency.
2. Read your weakest competencies' [study notes](#competency-map) and answer their [bank questions](02-questions.md) closed-book.
3. Do the [coding labs](../labs/README.md) for anything you scored under 60%.
4. Run the [mock interviews](11-mock-interviews.md) for the competencies you've rebuilt.
5. Retest with different questions from the same competency — the [mastery system](README.md#the-four-learning-modes) never lets you pass by recognizing a question you've seen.

The eight competencies below are ordered the way interviews actually draw on them: fundamentals first, systems later. Each lists what a junior AI engineer should control, and — just as important for interviews — what is *not* mandatory at that level. Role labels at the end help you avoid preparing for the wrong loop.

---

## Competency A — Programming and computer science

**What it covers.** Python fluency (data structures, generators, comprehensions, typing), data structures and algorithms at the practical level (hash maps, heaps, trees, graphs as they appear in real AI code), complexity analysis you can say out loud, SQL for feature and log analysis, HTTP and REST/JSON APIs, asynchronous programming (`asyncio`, streaming), error handling and retries, unit testing, and Git hygiene.

**How interviews test it.** Rarely as pure LeetCode. It arrives dressed as AI work: count token frequencies, deduplicate a corpus, implement a retrying API client, write tests for a chunker, parse a streaming SSE response. The [coding bank](questions/02-coding.md) and the [labs](../labs/README.md) teach it through AI-shaped problems.

**Junior bar.** You can write clean, tested Python under a timer, explain its complexity, and read someone else's code aloud. You do **not** need competitive-programming tricks, advanced DP, or language internals.

## Competency B — Machine learning foundations

**What it covers.** Supervised vs. unsupervised learning; classification and regression; features and labels; train/validation/test splits done correctly; **data leakage** and how to spot it; overfitting and underfitting; bias and variance; loss functions; gradient descent by hand on a tiny example; regularization (L1/L2, dropout intuition); precision, recall, F1 and the confusion matrix; baselines and model selection; distribution shift.

**Why beginners cannot skip it.** Interviewers use ML basics to separate "I built a RAG demo" from "I understand what a model is doing." A candidate who cannot define overfitting or compute F1 from a confusion matrix fails senior-adjacent questions no matter how fluent their agent talk is. This repository teaches it from zero in [102's fine-tuning unit](../102_AI-Application-Development/05-Fine-Tuning/README.md) and the [labs](../labs/README.md).

**Junior bar.** You can compute metrics from a confusion matrix by hand, explain train/test discipline and leakage with an example, and describe gradient descent with numbers. You do **not** need to derive backprop or implement SVMs from scratch.

## Competency C — Deep learning and LLMs

**What it covers.** Neural networks and backpropagation intuition; tokenization and embeddings; attention intuition *and* the softmax(QKᵀ/√d)V math with tensor dimensions; self-attention and multi-head attention; positional information (absolute, relative, RoPE intuition); encoder vs. decoder; autoregressive generation and sampling strategies (greedy, temperature, top-p); context windows and their failure modes; pretraining vs. post-training (SFT, RLHF/DPO); fine-tuning and LoRA; reasoning-model trade-offs; KV caching; quantization and inference efficiency.

**Junior bar.** You can draw a transformer block, narrate shapes through one attention head, and explain what LoRA changes and what it doesn't. Full training-loop implementation is *not* required for applied AI roles; it *is* expected for model-training roles (see [role types](#role-types)).

## Competency D — Applied AI engineering

**What it covers.** Prompt engineering as tested artifact; structured outputs and schema validation; context engineering (budgeting, ordering, compression); model and provider selection; embedding search; chunking and retrieval; hybrid search and reranking; grounded generation with citations; conversation state management; tool calling; agent workflows and orchestration; MCP; task decomposition; reliable application design.

**The discipline this bank enforces.** For every technique: **when to use it and when not to.** "Add RAG" is a failing answer; "the corpus changes daily and answers must cite sources, so retrieval beats fine-tuning here; fine-tuning would be right if style or format were the problem" is a passing one. See the [theory bank](questions/01-theory.md) and the [system-design bank](questions/04-ai-system-design.md).

**Junior bar.** You can design and defend one retrieval pipeline end to end and explain where it breaks. Multi-agent orchestration depth is **not** mandatory; honest awareness of its failure modes is.

## Competency E — AI evaluation

**What it covers.** Defining task success; collecting and inspecting representative examples; **error analysis and failure categorization before metrics** (the open-coding → axial-coding → count workflow); reproducible baselines; building evaluation datasets; metric selection; evaluating retrieval separately from generation; deterministic evaluators (exact match, schema validation, unit tests); human evaluation; LLM-as-a-judge **validated against human labels** (true-positive and true-negative rates on a labeled sample — never trusted by default); evaluation leakage; conversation and tool-execution evaluation; held-out comparison; regression testing; production monitoring; prioritizing fixes from evidence.

**Junior bar.** You can take 20 failure traces, group them into a counted taxonomy, and propose one evaluator per persistent failure — the core of the [evaluation competency](../105_AI-Evaluation/README.md) and the [evaluation labs](../labs/README.md).

## Competency F — Production engineering

**What it covers.** API design; model serving and batching; streaming; caching (exact and semantic); rate limiting; timeouts, retries and backoff; idempotency; observability and tracing; latency measurement (TTFT vs. inter-token); token accounting and operating cost; model fallbacks and circuit breakers; deployment strategies (blue-green, canary, eval gates); CI/CD; versioning (prompts, models, datasets); incident response and rollback.

**Junior bar.** You can wrap one model call in production clothing — timeout, retry with backoff, budget cap, structured logging, and a fallback — and explain why each is there. The [production hardening drills](questions/02-coding.md) and [labs](../labs/README.md) are exactly this. Kubernetes depth is **not** required.

## Competency G — Safety and security

**What it covers.** Treating model inputs and outputs as untrusted data; direct and indirect prompt injection; tool authorization and least privilege; personal data protection; tenant isolation; secret management; output validation; human approval for consequential actions; evaluating security controls like any other control.

**Junior bar.** Safety-awareness is table stakes: you raise injection and PII unprompted when designing. Deep red-team tradecraft is a specialization; see [106 — AI Security & Safety](../106_AI-Security-Safety/README.md).

## Competency H — Interview communication

**What it covers.** Clarifying ambiguous questions; making assumptions explicit; concise reasoning out loud; communicating trade-offs; presenting projects with evidence; handling follow-ups; saying "I don't know, but here's how I'd find out"; behavioral storytelling (STAR with honest metrics); take-home defense.

**Junior bar.** Your first sentence answers the question asked. Everything else is polish — but polish matters more at the margin than any single technical fact. See the [behavioral bank](questions/05-behavioral.md) and [mock interviews](11-mock-interviews.md).

---

## Competency map — where to study what

| Competency | Curriculum notes | Bank questions | Labs | Mock rounds |
|---|---|---|---|---|
| A — Programming & CS | [102 orchestration](../102_AI-Application-Development/01-Orchestration/README.md) | [Coding](questions/02-coding.md) | [A-labs](../labs/README.md) | Python & practical coding |
| B — ML foundations | [102 fine-tuning unit](../102_AI-Application-Development/05-Fine-Tuning/README.md) | [Theory: fundamentals](questions/01-theory.md) | metrics/leakage labs | Technical fundamentals |
| C — Deep learning & LLMs | [101 LLM Literacy](../101_LLM-Literacy/README.md) | [Theory: LLM math](questions/01-theory.md) | attention/softmax labs | Technical fundamentals |
| D — Applied AI engineering | [102 + 103 curricula](../102_AI-Application-Development/README.md) | [Theory + System design](questions/01-theory.md) | retrieval/groundedness labs | AI application engineering, AI system design |
| E — Evaluation | [105 AI Evaluation](../105_AI-Evaluation/README.md) + [its course](../105_AI-Evaluation/course/README.md) | [Theory: eval topics](questions/01-theory.md) | eval labs | Evaluation & debugging |
| F — Production engineering | [104 LLMOps](../104_LLMOps/README.md) | [Coding drills](questions/02-coding.md) | production labs | AI system design |
| G — Safety & security | [106 Security & Safety](../106_AI-Security-Safety/README.md) | [Theory: safety](questions/01-theory.md) | authorization lab | — (woven into design rounds) |
| H — Communication | [Get hired](03-get-hired.md) | [Behavioral](questions/05-behavioral.md) + [Deep-dive](questions/03-project-deep-dive.md) | — | Behavioral, project deep-dive |

---

## Role types — prepare for the right loop

| Role | What the loop emphasizes | Which competencies dominate |
|---|---|---|
| **Applied AI engineer** (most "AI engineer" postings) | Build with APIs: RAG, agents, evaluation, production wrapping | A, D, E, F (+ G awareness) |
| **Traditional ML engineer** | Classical ML, pipelines, serving, data | A, B, F (+ C for serving roles) |
| **AI infrastructure / platform** | Serving systems, throughput, cost, observability at scale | A, C (inference depth), F |
| **Model-training / research engineer** | Training loops, alignment, math depth | B, C end to end |

This table is a navigation aid distilled from this repository's [role analysis](../role/README.md), not a hiring survey. Most juniors should optimize for the applied column and borrow depth from others as their target companies demand.

<!-- nav-footer -->
---

**Navigate:** [Section hub](README.md) · [Foundation diagnostic →](10-foundation-diagnostic.md) · [Mock interviews →](11-mock-interviews.md) · [Site index](https://adilshamim8.github.io/AI-Engineering/)
