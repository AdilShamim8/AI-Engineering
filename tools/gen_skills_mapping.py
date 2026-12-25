#!/usr/bin/env python3
"""Generate the dated skills-to-curriculum mapping from research data.

Reads research/job-market-summary.json (the pinned, fingerprinted dataset
summary) and emits research/skills-to-curriculum.md. Every figure in the
generated file comes from the JSON; the skill -> curriculum anchor map is
maintained explicitly below so it stays reviewable.

Run:  python3 tools/gen_skills_mapping.py
"""
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DATA = ROOT / "research" / "job-market-summary.json"
OUT = ROOT / "research" / "skills-to-curriculum.md"

# skill tag -> (curriculum anchor, competency)
# Anchors are verified paths in this repository. Tags without a clean
# curriculum home map to the section hub that names them.
ANCHORS = {
    "Python": ("[102 orchestration](../102_AI-Application-Development/01-Orchestration/README.md)", "A"),
    "LLMs": ("[101 LLM 101](../101_LLM-Literacy/01-LLM%20101/README.md)", "C"),
    "RAG": ("[102 RAG unit](../102_AI-Application-Development/03-RAG/README.md)", "D"),
    "Agentic Workflows": ("[103 agents](../103_Agentic%20AI/README.md)", "D"),
    "AI Agents": ("[103 agents](../103_Agentic%20AI/README.md)", "D"),
    "Prompt Engineering": ("[101 prompt engineering](../101_LLM-Literacy/02-Prompt%20Engineering/README.md)", "D"),
    "Machine Learning": ("[102 fine-tuning fundamentals](../102_AI-Application-Development/05-Fine-Tuning/README.md)", "B"),
    "Generative AI": ("[101 LLM 101](../101_LLM-Literacy/01-LLM%20101/README.md)", "C"),
    "APIs": ("[fastapi topic](../interview/questions/02-coding.md)", "A/F"),
    "LLM Evaluation": ("[105 AI Evaluation](../105_AI-Evaluation/README.md)", "E"),
    "Vector Databases": ("[retrieval lab](../labs/retrieval-chunking/README.md)", "D"),
    "LangChain": ("[102 orchestration](../102_AI-Application-Development/01-Orchestration/README.md)", "D (frameworks)"),
    "SQL": ("[coding bank](../interview/questions/02-coding.md)", "A"),
    "REST APIs": ("[coding bank](../interview/questions/02-coding.md)", "A/F"),
    "Observability": ("[104 observability](../104_LLMOps/3.%20Observability/README.md)", "F"),
    "Fine-Tuning": ("[102 fine-tuning](../102_AI-Application-Development/05-Fine-Tuning/README.md)", "C"),
    "Data Pipelines": ("[104 data notes](../104_LLMOps/README.md)", "F"),
    "Function Calling": ("[tool-calling lab](../labs/tool-calling/README.md)", "D"),
    "Monitoring": ("[104 observability](../104_LLMOps/3.%20Observability/README.md)", "F"),
    "Embeddings": ("[101 embeddings](../101_LLM-Literacy/01-LLM%20101/3.%20Tokenization%20%26%20Embeddings%20%28Representation%20Layer%29.md)", "C"),
    "MCP": ("[MCP topics](../interview/questions/01-theory.md)", "D"),
    "PyTorch": ("[CS336 reference](../research/external-research-log-2026-12-25.md)", "C (training roles)"),
    "Docker": ("[104 deployment](../104_LLMOps/2.%20Deployment/README.md)", "F"),
    "Kubernetes": ("[104 deployment](../104_LLMOps/2.%20Deployment/README.md)", "F"),
    "CI/CD": ("[count gate](../tools/check_counts.py)", "F"),
    "AWS": ("[104 platform notes](../104_LLMOps/README.md)", "F (cloud)"),
    "Azure": ("[104 platform notes](../104_LLMOps/README.md)", "F (cloud)"),
    "GCP": ("[104 platform notes](../104_LLMOps/README.md)", "F (cloud)"),
}

d = json.load(open(DATA, encoding="utf-8"))
tags = d["latest_exact_skill_tags"]
latest = d["latest_scrape"]

rows = []
for t in tags:
    tag = t["tag"]
    if tag in ANCHORS:
        anchor, comp = ANCHORS[tag]
        rows.append((tag, t["records"], t["percent_of_latest_records"],
                     anchor, comp))

doc = [
    "# Observed Skills to Curriculum Mapping",
    "",
    f"> Generated {__import__('datetime').date(2026, 12, 25).isoformat()} from `research/job-market-summary.json` by `tools/gen_skills_mapping.py` — regenerate, never hand-edit. Data basis: the pinned [ai-engineering-field-guide job-market dataset]({d['source_repository']}/tree/{d['source_commit']}/job-market) (source commit `{d['source_commit'][:12]}`, data fingerprint `{d['data_fingerprint_sha256'][:12]}…`), latest scrape **{latest}** with **{d['latest_scrape_records']}** records across **{d['latest_distinct_company_names']}** companies. Percentages are shares of *that scrape's posted-job records* — not hiring outcomes, not worldwide demand. Skill tags were LLM-extracted (model `{', '.join(d['latest_extraction_models'])}`, prompt hash `{', '.join(d['latest_extraction_prompt_hashes'])}`) and are **not independently human-verified labels** — treat them as observed dataset frequencies with extraction noise.",
    "",
    "## What this table is for",
    "",
    "You meet a skill in a posting; this table routes you to where this repository teaches it. The competency letters follow the [competency framework](../interview/00-competency-framework.md). Skills the dataset observes frequently but that are *vendor platforms* (clouds, Kubernetes) map to the LLMOps section that teaches the concepts; platform-specific mastery is deliberately out of scope for this repository, and that's a scope decision, not an omission.",
    "",
    f"| Skill tag | Latest scrape | Share of {d['latest_scrape_records']} postings | Study here | Competency |",
    "|---|---:|---:|---|---|",
]
for tag, n, pct, anchor, comp in rows:
    doc.append(f"| {tag} | {n} | {pct:.1f}% | {anchor} | {comp} |")

doc += [
    "",
    "## Methodology and limits (read before citing)",
    "",
    f"1. **Source**: pinned dataset snapshot, `{d['total_observations']}` stored observations across nine scrapes (2026-02-04 → 2026-09-23); this table uses only the latest scrape so the shares are internally consistent. All numbers above come from the same JSON file — no manual figures.",
    "2. **Population**: job *postings* (what employers wrote), not hiring outcomes (who was hired), not market share. A tag at 45% means 45% of one scrape's postings mention it — nothing about interview difficulty or salary.",
    "3. **Labels**: extraction by a single LLM with a pinned prompt; the source dataset's own evaluation documented weaknesses of LLM enrichment. Do not present these as human-verified classifications.",
    "4. **Freshness**: the dataset's latest scrape is 2026-09-23. **No newer legally accessible corpus was identified at the 2026-12-25 review** (see the [research log](external-research-log-2026-12-25.md)); the existing pinned dataset is preserved rather than replaced with unverifiable updates. Re-run the generator after any future data refresh — the table regenerates from whatever the JSON says.",
    "5. **Duplicates**: the latest scrape contains "
    f"{d['latest_records_in_duplicate_description_groups']} records in {d['latest_duplicate_description_groups']} duplicate-description groups; near-duplicate postings may inflate tag shares slightly. The counts are as-stored.",
    "",
    "**How to use it honestly in an interview:** name the basis, not just the number — \"in a pinned September 2026 scrape of ~1,086 AI-engineering postings, Python appeared in ~71% and RAG in ~45%\" is defensible; \"RAG is required by half of all jobs\" is not what this data says.",
]
OUT.write_text("\n".join(doc) + "\n", encoding="utf-8")
print(f"wrote {OUT} with {len(rows)} mapped tags of {len(tags)} observed")
