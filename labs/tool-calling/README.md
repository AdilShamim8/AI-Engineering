# Lab 13 — Tool Calling: The Model Proposes, The Runtime Disposes

> Part of [the interview coding labs](../../labs/README.md) · Competency D/G · 45–60 minutes · CPU only · standard library, deterministic mock model. Pairs with [tool-authorization lab](../tool-authorization/README.md) (which gates *whether* a call runs) and the [agents unit](../../103_Agentic%20AI/README.md).

## Learning objectives

1. Implement the tool-calling loop end to end: **schema → model → call proposal → execution → observation → model again** — the anatomy every agent framework shares.
2. Enforce the separation that makes agents safe: the model only ever *proposes* JSON; the runtime validates, authorizes, executes, and formats the observation.
3. Handle the real failure modes: malformed proposals, unknown tools, wrong arguments, result-overflow, infinite loops.

## Prerequisites

JSON, dicts, exception handling, and the retry lab's error-classification habit. The mock model is deterministic — no API, no keys.

## Problem statement

You build the **runtime** around a deterministic mock model (given in the starter: it returns pre-scripted proposals/answers per turn, so the *loop logic* is what's graded). Implement in `starter.py`:

1. `validate_proposal(proposal, tools) -> (name, args) or raises` — check the proposal dict: tool name exists in the registry, `args` matches the tool's declared parameter schema (types + required). Malformed → `ProposalError` with a useful message (the model gets this back as its observation — your error message IS the repair prompt).
2. `execute_tool(name, args, tool_impls) -> str` — run the registered implementation, catch all exceptions, and return a **JSON observation string**: `{"ok": true, "result": ...}` or `{"ok": false, "error": "...", "error_type": "..."}`. Tools never return raw text — observations are structured so the model can't mistake them for instructions.
3. `run_loop(model, tools, tool_impls, prompt, max_turns) -> dict` — the loop: send prompt → model proposes (or answers) → validate → execute → append observation → repeat until the model returns a final answer (`{"type": "answer", "text": ...}`) or `max_turns` is hit (return `{"type": "max_turns", "turns": n, "last": ...}`). Track and return: turns used, every tool call made (in order), and every observation.
4. `truncate_observation(result, limit) -> str` — observations longer than `limit` characters are truncated with a marker (`...[truncated N chars]`): the context-window discipline that unbounded tool outputs violate.

## Deterministic fixtures

The mock model scripts three scenarios, keyed by prompt: (a) **weather lookup** — proposes `get_weather` with valid args, gets the observation, then answers ("It's 21C and windy in Lisbon"); (b) **bad-args recovery** — proposes `get_weather` with `city: 123` (wrong type), receives your `ProposalError` observation, then re-proposes correctly (the self-repair loop, graded end-to-end); (c) **loop trap** — proposes the same call forever; `max_turns=4` must cut it off with the max_turns result. Tool impls are pure functions over a pinned fixture dict.

## Failure scenarios (graded)

- **Malformed proposal** (missing name, non-dict args, unknown tool) → the loop must NOT crash; the error observation goes back to the model (and your message must name the expected schema — vague errors fail the recovery fixture).
- **Tool exception** (the registry's `boom` tool always raises) → observation is `ok: false`, loop continues.
- **Observation overflow** → `truncate_observation` with limit 40 cuts and appends the exact marker; the model still sees valid JSON.
- **Unbounded looping** → max_turns stops it; the returned dict records the last proposal so the failure is inspectable.
- **Args mutation** — your execute must pass the validated args, not the raw proposal, to the tool (a tool that sees extra keys must not — least-privilege at the argument level).

## Evaluation metrics

Fixture (a): final answer correct, exactly 1 tool call, 2 turns. Fixture (b): 2 tool calls (1 rejected + 1 executed), 3 turns, final answer correct. Fixture (c): exactly `max_turns` turns, no final answer, last proposal recorded. Observation invariants: always valid JSON, always under limit after truncation.

## Reproduction commands

```bash
python3 labs/run_tests.py tool-calling
```

## Expected learner deliverables

Working `starter.py`; a written answer to: *"Why must tool results go back to the model as data, not instructions?"* (one paragraph — cite the injection stance from the [authorization lab](../tool-authorization/README.md)); and a trace of fixture (b) written out turn by turn (what the model saw at each step).

## Interview connection

- "Walk me through what happens between the model emitting a tool call and the tool running." — you built the entire gap: validation, authorization hook (lab 6), execution, observation formatting.
- "Why do agent frameworks wrap tool results in JSON/structure?" — your `execute_tool` output format is the answer: untrusted data clearly delimited.
- "What's the failure mode of unbounded tool output?" — context exhaustion; your truncation is the standard mitigation, and the trade-off (lost detail) is the interview follow-up.
- "How does this map to MCP?" — the same loop with the registry served by a remote process; validate/authorize/execute stays YOURS ([spec](https://modelcontextprotocol.io/)).

## Troubleshooting

- **Recovery fixture never converges:** your ProposalError message doesn't include the expected schema/arg name — the scripted model "re-proposes" based on seeing the field name in the error.
- **Truncation breaks JSON:** truncate the *value*, not the structure — or truncate the serialized string and append the marker after; both are acceptable, broken JSON is not (the tests parse it).
- **Loop counts off-by-one:** max_turns=4 means at most 4 model invocations; the fifth never happens.

## Reference solution & tests

[solution.py](solution.py) · [tests.py](tests.py) — 10 tests.

## Provenance

Original exercise, mock model, and fixtures (December 2026). The propose→validate→execute→observe loop is the pattern documented across agent runtimes (OpenAI Agents SDK tools, Anthropic tool use, MCP); implementation and all fixture scenarios are original.
