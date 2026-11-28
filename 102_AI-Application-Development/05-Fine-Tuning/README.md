# Fine-Tuning

> Part of [102 · AI Application Development](../README.md) · 13 notes in this unit

The largest unit in the section: when and how to adapt model weights — SFT, preference tuning, PEFT, LoRA/QLoRA, data preparation, evaluation, overfitting, adapter management, and deployment.

## What's covered

- **Fine-Tuning Fundamentals** — what changes, what doesn't, when it's justified
- **Pretraining vs Fine-Tuning** — compute, data, and outcome differences
- **Supervised Fine-Tuning (SFT)** — instruction data and training loop mechanics
- **Preference-Based Tuning (RLHF, DPO)** — aligning to preferences, overview
- **Parameter-Efficient Fine-Tuning (PEFT)** — the adapter family and its economics
- **LoRA** — low-rank adaptation in depth
- **QLoRA** — quantized base + LoRA: consumer-GPU fine-tuning
- **Data Preparation for Fine-Tuning** — collection, cleaning, formatting, splits
- **Fine-Tuning vs RAG vs Prompt Engineering** — the decision framework
- **Evaluation of Fine-Tuned Models** — held-out sets, regressions, contamination
- **Overfitting & Catastrophic Forgetting** — symptoms, detection, mitigation
- **Adapter Management & Versioning** — naming, lineage, reproduction
- **Deployment of Fine-Tuned Models** — serving adapters, merges, rollouts

## How to study this unit

A 13-note arc — read 1, 9, and 5–7 first (decision framework, then the PEFT mechanics), then fill in data, evaluation, and operations. Run the QLoRA notebook path on a small open model before claiming fine-tuning experience in interviews.

## Interview relevance

The classic trap question 'fine-tune vs RAG — which?' lives here; the winning answer is a decision framework (data type, latency, drift, cost), never a favorite tool. Deeper probes in the [theory bank](../../interview/questions/01-theory.md).

<!-- nav-footer -->
---

*Open the [interactive site index](https://adilshamim8.github.io/AI-Engineering/) — every note, course, and guide in this repository on one page.*
