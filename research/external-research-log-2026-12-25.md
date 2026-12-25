# External Research Log — 2026-12-25 Mission

> Inspected December 25, 2026, from the repository sandbox, before implementation began. This log records **what was actually inspected, what was inaccessible, and what each source contributes** to the 2026-12-25 mission's workstreams. It extends the standing [evidence policy](evidence-policy.md) and [sources.json](sources.json) (which pin the repo's historical sources). Nothing in this log licenses reproducing paywalled content; where a source was inaccessible, that fact is recorded and the mission proceeds without it.

## Primary resources (inspected)

| Source | URL | Access | What it contributed |
|---|---|---|---|
| OpenAI Agents SDK (Python) docs | https://openai.github.io/openai-agents-python/ | ✅ fully fetched | Core primitives for Workstream C's agent-lab design: agents (LLM+instructions+tools with a built-in loop), handoffs vs. agents-as-tools, guardrails as parallel input/output checks, sessions/memory backends, MCP integration, tracing → workflow evaluations. Also its own framing: use the SDK if you want the runtime to own the loop; use the raw API if you want to own it — the exact design axis the agent-loop lab teaches. |
| Stanford CS336 (Language Modeling from Scratch) | http://cs336.stanford.edu/ (redirects from https://stanford-cs336.github.io/) | ✅ fully fetched | The 19-lecture structure + 5 assignments (tokenizer/transformer/optimizer from scratch; systems/profiling/Triton; scaling laws; data pipelines; alignment/RLVR). Confirms the fundamentals ladder for Workstream B: tokenizer → architecture → training → scaling → data → alignment, and the "debug on CPU first" constraint our labs adopt. Cited as curriculum reference for the model-training role track, not as content to reproduce. |
| Model Context Protocol docs | https://modelcontextprotocol.io/ | ✅ landing + spec docs index | Current spec state (dated 2026-07-28 docs): build servers/clients, architecture, security best practices, and the newer "MCP Apps" extension. Anchors the MCP mentions in interview banks to a versioned spec URL. |
| Anthropic engineering index | https://www.anthropic.com/engineering | ✅ index fetched (JS-rendered; post titles extracted) | Current post inventory at inspection: "Migrating our Messages API to Rust", "The components of agent memory", "Redesigning source control at Anthropic", plus Frontier Red Team / Interpretability / Societal Impacts sections. **Limitation:** the agent-memory post's own URL 308-redirects to a /research/ path that 404s at inspection time — its content was NOT retrieved and will not be paraphrased here; the memory-lab design draws only on the repo's own 103 notes. |
| OpenTelemetry docs | https://opentelemetry.io/docs/ | ✅ reachable (200) | Span/trace vocabulary for the observability lab (Workstream G): traces, spans, span events, attributes — the lab implements the semantics, not the library. |
| Google SRE books | https://sre.google/books/ | ✅ reachable (200) | Reference for the regression-gate and deployment labs' error-budget/SLO vocabulary. |
| LangChain docs | https://docs.langchain.com/ | ✅ reachable (200) | Checked for overlap: our labs stay framework-free by design; linked as further reading only. |
| PyTorch docs | https://docs.pytorch.org/ | ✅ reachable (200) | Reference for tensor-shape conventions used in the attention/tokenizer labs' READMEs (labs remain stdlib-only). |

## Primary resources (NOT accessible at inspection time — recorded, not worked around)

| Source | URL | Status | Consequence for the mission |
|---|---|---|---|
| Hugging Face Learn | https://huggingface.co/learn | ❌ HTTP 429 (rate-limited) | Not inspected this session; existing 105 course already cites HF course material from the previous missions' verified passes. No new claims added from it. |
| OWASP GenAI Security Project | https://genai.owasp.org/ | ❌ HTTP 403 (bot-blocked) | Existing 106 notes already cite OWASP from earlier verified access; no new OWASP-derived claims are added in this mission beyond what those notes carry. |

## Professional books (availability verified — none accessible in full)

All seven mission-listed O'Reilly titles return **HTTP 403 without a subscription** from this environment (checked individually, December 25, 2026): *AI Engineering Interviews* (9798341623521), *AI Engineering* (9781098166298), *Hands-On Large Language Models* (9781836200957), *Evals for AI Engineers* (9798341660717), *LLM Engineer's Handbook* (9781836200079), *Designing Machine Learning Systems* (9781098107956), *Practical Statistics for Data Scientists* (9781492072935).

**Policy consequence (unchanged from the previous mission, now restated for this one):** the mission proceeds with (a) public companion sites already reviewed in prior missions (aiengineeringinterviews.github.io, hamel.dev evals FAQ, evals-skills archive, aie-book resources index), (b) authoritative free documentation listed above, and (c) original explanations and exercises. No chapter text, proprietary questions, or illustrations from any paywalled book are reproduced. Completeness of book coverage is never claimed.

## Third-party material audit (mission §Phase Two requirement)

The repository's third-party-derived material was re-audited against the standing evidence policy:

- `interview/questions/questions.md` — the consolidated raw question collection carries per-question source footnotes (`[^...]` links to interview reports, Reddit threads, HN, company blogs) as **pointers, not reproductions**; answers were independently written in the October–November 2026 expansion. Attribution is preserved. No action.
- `roadmap/accelerated-roadmap/interview-questions.md` — the 100-question file documents its CampusX adaptation at the head of the file (previously verified). Attribution preserved. No action.
- Curriculum notes (101–106) — link-and-synthesize style with citations; no verbatim chapter reproductions found in prior audits; nothing new flagged by this pass. No action.
- **New material created by this mission** — every lab, exercise, fixture, and mapping table is original work with provenance sections, per the house lab format.

## How this research shaped implementation decisions

1. **Agent-loop lab (Workstream C)** uses the OpenAI SDK's documented distinction (own-the-loop vs. runtime-owned-loop) as its framing interview question, implemented framework-free — the learner builds the loop, then can compare to the SDK's primitives.
2. **Memory lab (Workstream C)** implements compaction/summarization/external-store semantics in pure Python; because the Anthropic agent-memory post was not retrievable, the lab cites the repository's own 103 notes and does not attribute any taxonomy to that post.
3. **MCP mentions** in banks/labs link the versioned spec pages (2026-07-28) rather than the marketing landing page.
4. **Observability lab (Workstream G)** implements OTel's trace/span/event/attribute semantics deterministically from a synthetic request log, citing the OTel docs as the semantic reference.
5. **Tokenizer lab (Workstream B)** follows the CS336 assignment-1 ordering (tokenize → transform → optimize) at toy scale, explicitly CPU-first per that course's own guidance for remote learners.
