# Orchestration

> Part of [102 · AI Application Development](../README.md) · 4 notes in this unit

The application layer around the model: orchestration patterns for calls, structured output contracts, and tool integration — the code between your product and the model API.

## What's covered

- **Introduction to Orchestration** — single calls, chains, loops, and graphs
- **Core Orchestration Patterns** — prompt chaining, routing, parallel fan-out, map-reduce
- **Structured Output** — schemas, validation, repair loops in practice
- **Tool Integration & Function Calling** — tools as the agent building block

## How to study this unit

Read before the frameworks note in [103 · Agentic AI](../../103_Agentic%20AI/README.md). Build each pattern once as a plain Python function — the frameworks are conveniences over these mechanics.

## Interview relevance

Orchestration questions test whether you can build without a framework: 'design a chain that summarizes 500 documents with rate limits and retries.' See the [coding bank](../../interview/questions/02-coding.md).

<!-- nav-footer -->
---

*Open the [interactive site index](https://adilshamim8.github.io/AI-Engineering/) — every note, course, and guide in this repository on one page.*
