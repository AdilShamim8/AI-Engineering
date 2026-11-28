# Safety & Guardrails

> Part of [104 · LLMOps](../README.md) · 6 notes in this unit

Runtime defenses: input safety, output filtering, tool safety, prompt injection and jailbreak defense, policy and usage controls, and human-in-the-loop safeguards.

## What's covered

- **Input Safety** — validation, classifiers, rate and content limits
- **Output Filtering** — PII, toxicity, secret scanning on generated text
- **Tool Safety** — privilege scoping, allowlists, confirmation gates
- **Prompt Injection & Jailbreak Defense** — layered containment
- **Policy & Usage Controls** — who can do what with which model
- **Human-in-the-Loop Safeguards** — approvals, review queues, escalation

## How to study this unit

Read as one system: every request passes input checks, every output passes filters, every tool call is scoped, and high-stakes paths have humans. For attack mechanics depth, see the [injection depth topic](../../interview/questions/01-theory.md).

## Interview relevance

Safety-by-default is a 2026 hiring criterion: candidates who mention guardrails unprompted score, those who say 'add it later' don't. Drilled in the [theory bank](../../interview/questions/01-theory.md).

<!-- nav-footer -->
---

*Open the [interactive site index](https://adilshamim8.github.io/AI-Engineering/) — every note, course, and guide in this repository on one page.*
