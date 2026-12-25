# Lab 14 — Model Routing & Cascades: Pay for Capability, Not for Ceiling

> Part of [the interview coding labs](../../labs/README.md) · Competency F · 30–45 minutes · CPU only · standard library, deterministic mock catalog. Pairs with [deep-dive 5](../../interview/questions/00-deep-dives.md) (latency levers) and the [cost topics](../../interview/questions/01-theory.md).

## Learning objectives

1. Implement the two routing strategies production teams argue about: **cheapest-adequate** (classify once, call one model) vs. **cheap-first cascade** (try cheap, escalate on failure).
2. Bill a cascade *honestly* — failed attempts still cost input tokens; the worst case exceeds direct routing. If you can't state the worst case, you can't defend the strategy.
3. Answer the interview version: *"You have a 100× cost difference between models — how do you decide per request?"*

## Prerequisites

Dict/sort comfort; the retry lab's failure-classification mindset. The mock catalog is given: three models with pinned cost/1k, latency, and a **capability ceiling** (the mock only succeeds when the request's true difficulty ≤ ceiling).

## Problem statement

Implement in `starter.py`:

1. `classify_task(prompt) -> tier` — deterministic rules: tier 3 for hard markers ("prove", "architect", "design a", "why does", "debug", or >120 words); tier 2 for "compare"/"summarize"/"rewrite" or 40–120 words; tier 1 otherwise.
2. `route(prompt, strategy)` — `cheapest_adequate`: the single cheapest model whose ceiling ≥ classified tier. `cheap_first`: that model plus every bigger one, in cost order (the fallback chain).
3. `estimate_cost(models, tokens_in, tokens_out)` — cascade billing: every model pays input; **only the last (succeeding) model pays output**.
4. `run_cascade(prompt, tokens_in, tokens_out, tier_of_prompt)` — execute against the *true* tier (the classifier is a proxy; reality corrects it): try in plan order; first model with ceiling ≥ true tier succeeds. Return tried-list, billed cost, success flag.

## Deterministic fixtures

Catalog: `nano` ($0.0002/1k, ceiling 1), `small` ($0.002/1k, ceiling 2), `large` ($0.02/1k, ceiling 3). Prompts: an extraction (tier 1), a comparison (tier 2), a debugging question (tier 3), and a misclassification case — extraction-shaped but truly tier 2 — where the cascade pays for one failed attempt and recovers.

## Failure scenarios (graded)

- **Misclassification is the normal case, not the exception:** the recovery fixture must bill nano's failed input AND small's full attempt.
- **Over-ceiling requests exhaust the chain:** true tier 4 tries all three, succeeds at none, and bills no output tokens.
- **The honesty check:** a full cascade (nano→small→large) on a tier-3 request costs MORE than calling large directly — the test asserts the cascade loses the worst case. Routing strategies are bets, not free lunches.

## Evaluation metrics

Exact plans, exact billed costs (hand-arithmetic in the tests), success classification.

## Reproduction commands

```bash
python3 labs/run_tests.py model-routing
```

## Expected learner deliverables

Working `starter.py`; a written break-even analysis: *"At what share of tier-1 traffic does cheap_first beat always-large? Compute it from the catalog's prices."* (With 100% tier-1 traffic the cascade is pure win; at what tier-3 share does it flip? Show the arithmetic.)

## Interview connection

- "How do you route between models in production?" — classify by task shape, not prompt length alone; cascade when the cost curve favors it; always know the worst case.
- "What signals escalation mid-cascade?" — refusal/low-confidence detection, validation failure on structured outputs, or an explicit difficulty probe; the lab's `tier_of_prompt` models this.
- "Where does caching enter this picture?" — the [caching lab](../llm-caching/README.md): cache hits skip routing entirely, so measure hit-rate *before* optimizing routing.

## Troubleshooting

- **Cascade bills output per attempt:** only the succeeding model generates; failed attempts pay input only.
- **route(cheap_first) missing fallbacks:** the chain appends every *strictly costlier* model, not just the next one.
- **Classifier off-by-one at word counts:** ≥40 words is tier 2; >120 is tier 3; count with `.split()`, not commas.

## Reference solution & tests

[solution.py](solution.py) · [tests.py](tests.py) — 9 tests.

## Provenance

Original exercise, catalog, and fixtures (December 2026). Prices/ceilings are synthetic teaching values, not any vendor's real pricing; the cascade-vs-direct trade-off analysis is the transferable skill.
