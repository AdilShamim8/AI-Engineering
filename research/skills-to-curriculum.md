# Observed Skills to Curriculum Mapping

> Generated 2026-12-25 from `research/job-market-summary.json` by `tools/gen_skills_mapping.py` — regenerate, never hand-edit. Data basis: the pinned [ai-engineering-field-guide job-market dataset](https://github.com/alexeygrigorev/ai-engineering-field-guide/tree/ed590319553252e2b8275486597b144ac55a4f3c/job-market) (source commit `ed5903195532`, data fingerprint `b0eb62c2c1bb…`), latest scrape **2026-09-23** with **1086** records across **651** companies. Percentages are shares of *that scrape's posted-job records* — not hiring outcomes, not worldwide demand. Skill tags were LLM-extracted (model `glm-5.2`, prompt hash `ef6fdeb19af2`) and are **not independently human-verified labels** — treat them as observed dataset frequencies with extraction noise.

## What this table is for

You meet a skill in a posting; this table routes you to where this repository teaches it. The competency letters follow the [competency framework](../interview/00-competency-framework.md). Skills the dataset observes frequently but that are *vendor platforms* (clouds, Kubernetes) map to the LLMOps section that teaches the concepts; platform-specific mastery is deliberately out of scope for this repository, and that's a scope decision, not an omission.

| Skill tag | Latest scrape | Share of 1086 postings | Study here | Competency |
|---|---:|---:|---|---|
| Python | 769 | 70.8% | [102 orchestration](../102_AI-Application-Development/01-Orchestration/README.md) | A |
| LLMs | 672 | 61.9% | [101 LLM 101](../101_LLM-Literacy/01-LLM%20101/README.md) | C |
| RAG | 492 | 45.3% | [102 RAG unit](../102_AI-Application-Development/03-RAG/README.md) | D |
| Agentic Workflows | 450 | 41.4% | [103 agents](../103_Agentic%20AI/README.md) | D |
| AWS | 440 | 40.5% | [104 platform notes](../104_LLMOps/README.md) | F (cloud) |
| AI Agents | 428 | 39.4% | [103 agents](../103_Agentic%20AI/README.md) | D |
| CI/CD | 415 | 38.2% | [count gate](../tools/check_counts.py) | F |
| Prompt Engineering | 393 | 36.2% | [101 prompt engineering](../101_LLM-Literacy/02-Prompt%20Engineering/README.md) | D |
| Azure | 363 | 33.4% | [104 platform notes](../104_LLMOps/README.md) | F (cloud) |
| Machine Learning | 346 | 31.9% | [102 fine-tuning fundamentals](../102_AI-Application-Development/05-Fine-Tuning/README.md) | B |
| GCP | 302 | 27.8% | [104 platform notes](../104_LLMOps/README.md) | F (cloud) |
| Generative AI | 295 | 27.2% | [101 LLM 101](../101_LLM-Literacy/01-LLM%20101/README.md) | C |
| APIs | 286 | 26.3% | [fastapi topic](../interview/questions/02-coding.md) | A/F |
| LLM Evaluation | 282 | 26.0% | [105 AI Evaluation](../105_AI-Evaluation/README.md) | E |
| Kubernetes | 270 | 24.9% | [104 deployment](../104_LLMOps/2.%20Deployment/README.md) | F |
| Docker | 269 | 24.8% | [104 deployment](../104_LLMOps/2.%20Deployment/README.md) | F |
| Vector Databases | 262 | 24.1% | [retrieval lab](../labs/retrieval-chunking/README.md) | D |
| LangChain | 246 | 22.6% | [102 orchestration](../102_AI-Application-Development/01-Orchestration/README.md) | D (frameworks) |
| SQL | 241 | 22.2% | [coding bank](../interview/questions/02-coding.md) | A |
| REST APIs | 212 | 19.5% | [coding bank](../interview/questions/02-coding.md) | A/F |
| Observability | 202 | 18.6% | [104 observability](../104_LLMOps/3.%20Observability/README.md) | F |
| Fine-Tuning | 201 | 18.5% | [102 fine-tuning](../102_AI-Application-Development/05-Fine-Tuning/README.md) | C |
| Data Pipelines | 195 | 18.0% | [104 data notes](../104_LLMOps/README.md) | F |
| Function Calling | 193 | 17.8% | [tool-calling lab](../labs/tool-calling/README.md) | D |
| Monitoring | 192 | 17.7% | [104 observability](../104_LLMOps/3.%20Observability/README.md) | F |
| Embeddings | 187 | 17.2% | [101 embeddings](../101_LLM-Literacy/01-LLM%20101/3.%20Tokenization%20%26%20Embeddings%20%28Representation%20Layer%29.md) | C |
| MCP | 187 | 17.2% | [MCP topics](../interview/questions/01-theory.md) | D |
| PyTorch | 184 | 16.9% | [CS336 reference](../research/external-research-log-2026-12-25.md) | C (training roles) |

## Methodology and limits (read before citing)

1. **Source**: pinned dataset snapshot, `8051` stored observations across nine scrapes (2026-02-04 → 2026-09-23); this table uses only the latest scrape so the shares are internally consistent. All numbers above come from the same JSON file — no manual figures.
2. **Population**: job *postings* (what employers wrote), not hiring outcomes (who was hired), not market share. A tag at 45% means 45% of one scrape's postings mention it — nothing about interview difficulty or salary.
3. **Labels**: extraction by a single LLM with a pinned prompt; the source dataset's own evaluation documented weaknesses of LLM enrichment. Do not present these as human-verified classifications.
4. **Freshness**: the dataset's latest scrape is 2026-09-23. **No newer legally accessible corpus was identified at the 2026-12-25 review** (see the [research log](external-research-log-2026-12-25.md)); the existing pinned dataset is preserved rather than replaced with unverifiable updates. Re-run the generator after any future data refresh — the table regenerates from whatever the JSON says.
5. **Duplicates**: the latest scrape contains 50 records in 22 duplicate-description groups; near-duplicate postings may inflate tag shares slightly. The counts are as-stored.

**How to use it honestly in an interview:** name the basis, not just the number — "in a pinned September 2026 scrape of ~1,086 AI-engineering postings, Python appeared in ~71% and RAG in ~45%" is defensible; "RAG is required by half of all jobs" is not what this data says.
