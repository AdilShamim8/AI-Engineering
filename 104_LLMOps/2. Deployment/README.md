# Deployment

> Part of [104 · LLMOps](../README.md) · 6 notes in this unit

Shipping and running the serving layer: deployment architectures, backend integration, containers and infrastructure, self-hosted model serving, scaling and performance, and CI/CD for AI components.

## What's covered

- **Deployment Architectures** — API-first, gateway, hybrid patterns
- **Backend Deployment** — services, queues, state management around models
- **Containerization & Infrastructure** — images, GPUs, orchestration
- **Model Serving (Self-Hosted)** — vLLM, TGI, SGLang; batching and quotas
- **Scaling & Performance** — autoscaling, caches, load testing
- **CI-CD for AI Systems** — pipelines with eval gates, blue-green, rollbacks

## How to study this unit

Read in order. The CI/CD note is the differentiator — eval-gated deploys are what interviewers mean by 'production experience with AI.' For inference mechanics depth (KV cache, continuous batching), see the [theory bank](../../interview/questions/01-theory.md).

## Interview relevance

Deployment questions are classic system design with AI specifics: multi-tenant gateways, model versioning, rollback-with-eval. The [system design bank](../../interview/questions/04-ai-system-design.md) drills these.

<!-- nav-footer -->
---

*Open the [interactive site index](https://adilshamim8.github.io/AI-Engineering/) — every note, course, and guide in this repository on one page.*
