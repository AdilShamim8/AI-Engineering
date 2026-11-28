# Prompt Engineering

> Part of [101 · LLM Literacy](../README.md) · 7 notes in this unit

Prompting as an engineering discipline: the mental model of why prompts work, the anatomy of a reliable prompt, instruction design patterns, structured output, robustness testing, evaluation, and prompt security.

## What's covered

- **Mental Model of Prompting** — prompts as context conditioning, not commands
- **Prompt Structure & Anatomy** — role, instruction, context, examples, output contract
- **Instruction Design Patterns** — decomposition, self-check, few-shot selection
- **Structured Output Prompting** — schemas, JSON contracts, validation loops
- **Prompt Robustness & Reliability** — prompt tests, versioning, drift
- **Prompt Evaluation & Metrics** — treating prompts like code with tests and CI
- **Security & Safety in Prompting** — injection basics and safe defaults

## How to study this unit

Read after LLM 101. The practical skill: for each pattern, rewrite one of your own prompts using it and run both against 10 test inputs. The evaluation note is the bridge to the [AI Evaluation section](../../105_AI-Evaluation/README.md).

## Interview relevance

'How do you design a prompt that works reliably?' is a first-round staple. Interviewers expect prompt *testing* (version control, eval sets) — not prompt tricks. See the [theory bank](../../interview/questions/01-theory.md).

<!-- nav-footer -->
---

*Open the [interactive site index](https://adilshamim8.github.io/AI-Engineering/) — every note, course, and guide in this repository on one page.*
