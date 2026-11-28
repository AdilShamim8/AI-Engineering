# Memory

> Part of [102 · AI Application Development](../README.md) · 8 notes in this unit

Memory beyond the context window: types of memory, storage mechanisms, retrieval strategies, compression, memory in agentic systems, and how memory fails.

## What's covered

- **Introduction to Memory in AI Systems** — why context alone doesn't persist
- **Types of Memory** — working, episodic, semantic, procedural
- **Memory Storage Mechanisms** — files, vector stores, databases, summaries
- **Memory Retrieval Strategies** — recency, relevance, hybrid scoring
- **Memory Compression & Pruning** — summarization and decay policies
- **Memory in Agentic Systems** — per-session, cross-session, shared memory
- **Memory Failure Modes** — stale facts, memory poisoning, retrieval misses
- **Tools & Frameworks for Memory Management** — mem0, Letta, LangGraph stores

## How to study this unit

The eight notes build a design vocabulary. Apply it: design the memory architecture for a personal assistant — what's remembered, for how long, and how it's retrieved. Compare with the [agentic planning unit](../../103_Agentic%20AI/01-Planning%20&%20Reasoning/).

## Interview relevance

'How would you give an agent memory?' is a rising question; interviewers want storage choices, forgetting policies, and poisoning risks — not 'add a vector store.'

<!-- nav-footer -->
---

*Open the [interactive site index](https://adilshamim8.github.io/AI-Engineering/) — every note, course, and guide in this repository on one page.*
