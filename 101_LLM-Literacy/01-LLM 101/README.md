# LLM 101

> Part of [101 · LLM Literacy](../README.md) · 8 notes in this unit

The absolute starting point: what a large language model is, how the transformer computes, how tokens become representations, how training works, what happens at inference time, and where models fail. Eight notes, each focused on one layer of understanding.

## What's covered

- **What Is a Large Language Model** — the conceptual layer: tokens, distributions, next-token prediction
- **Transformer Architecture** — the system layer: attention, blocks, and why scale works
- **Tokenization & Embeddings** — how text becomes numbers, BPE, embedding geometry
- **Training Paradigm** — pretraining, SFT, RLHF: the three-stage pipeline
- **Inference Mechanics** — decoding, sampling, KV cache at a first-pass level
- **Model Ecosystem & Types** — base vs instruct vs reasoning, open vs frontier
- **Evaluation & Benchmarks** — how the field measures model capability
- **Limitations & Failure Modes** — hallucination, context limits, knowledge cutoffs

## How to study this unit

Read in order — each note assumes the vocabulary of the previous one. Every note ends with prompts to check your understanding; answer them out loud. If you can explain the attention mechanism and the training pipeline to a non-engineer after this unit, you're ready for 02-Prompt Engineering.

## Interview relevance

Foundation questions come from here: 'explain attention to a junior engineer,' 'why do LLMs hallucinate,' 'what does temperature actually change.' These are table stakes for every AI engineering screen. Deeper versions live in the [interview theory bank](../../interview/questions/01-theory.md).

<!-- nav-footer -->
---

*Open the [interactive site index](https://adilshamim8.github.io/AI-Engineering/) — every note, course, and guide in this repository on one page.*
