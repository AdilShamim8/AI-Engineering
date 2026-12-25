# Lab 12 — Structured Outputs: Constrain, Validate, Repair

> Part of [the interview coding labs](../../labs/README.md) · Competency D/F · 45–60 minutes · CPU only · standard library (json + dataclasses; no pydantic — you build the validator). Pairs with the [structured-outputs topic](../../interview/questions/01-theory.md) and [retry lab](../retry-resilience/README.md).

## Learning objectives

1. Validate model output against a JSON schema you define — the difference between "usually valid JSON" and "guaranteed-parseable downstream".
2. Implement the three production tiers: **parse → validate → repair**, with an explicit give-up path.
3. Answer the reliability question interviews actually ask: *"The model must return valid JSON 100% of the time — what are your options and what does each cost?"*

## Prerequisites

JSON (dumps/loads), dict/list recursion, exceptions. The retry lab's error-classification mindset.

## Problem statement

A model returns text that is *supposed* to be JSON matching your schema. In production you receive the good, the bad, and the ugly — your pipeline must classify and handle each. Implement in `starter.py`:

1. `parse_model_output(text) -> dict` — extract and parse JSON. Handles: clean JSON; JSON in markdown fences (```` ```json ... ``` ````); JSON surrounded by prose ("Here's the answer: {...}"). Raises `OutputParseError` on anything unparseable (after fence/prose stripping).
2. `validate(obj, schema) -> list[str]` — return a list of violations (empty = valid). Schema is a tiny spec language (see fixture): `{"type": "object", "required": ["name"], "properties": {"name": {"type": "string"}, "age": {"type": "integer", "minimum": 0}, "tags": {"type": "array", "items": {"type": "string"}}, "email": {"type": "string", "pattern": ".*@.*\\..*"}}}` — support object/array/string/integer/number/boolean, required keys, minimum, and pattern. Violations are human-readable strings including the offending path.
3. `repair(obj, violations, max_repairs) -> (obj, remaining)` — auto-fix the mechanically fixable: drop unknown keys, coerce `"42"` → 42 for integer fields, remove failing items from arrays. Returns the repaired object and the violations that remain (non-mechanical). Never repair more than `max_repairs` changes.
4. `pipeline(text, schema, max_repairs=3) -> dict` — parse → validate → repair → re-validate; if violations remain, raise `OutputValidationError` carrying them.

## Deterministic fixtures

Ten pinned model outputs covering the realistic spectrum: clean JSON; fenced JSON; prose-wrapped JSON; wrong type (`"age": "42"` — repairable by coercion); out-of-range (`"age": -1`); missing required key; extra unknown key (repairable by drop); array with a bad item (repairable); malformed JSON (`{name:}`); truncated JSON (`{"name": "Al`). Schema violation expectations are hand-listed in the tests.

## Failure scenarios (graded)

- **Repair must not lie:** un-repairable violations (missing required key) survive repair in `remaining` — silently "fixing" by inventing a name would be the dishonest fix; the tests forbid it.
- **Coercion limits:** `"42.5"` for an integer field is NOT repairable by int coercion (lossy) — it must remain a violation; `"42"` is.
- **Fence-with-prose:** ```` ```json\n{...}\n``` ```` with a leading sentence — both wrappers must strip.
- **The give-up path:** unparseable text raises `OutputParseError`; the pipeline never returns a half-guessed object.
- **Repair budget:** `max_repairs=1` with three mechanical fixes available → only one applied, others remain in `remaining`.

## Evaluation metrics

Exact violation strings on the ten fixtures (paths included); repair counts; pipeline pass/fail classification identical to hand-listed expectations.

## Reproduction commands

```bash
python3 labs/run_tests.py structured-outputs
```

## Expected learner deliverables

Working `starter.py`; a decision table (parse-fail / validate-fail / repair-ok) with the production action for each row (reject-and-retry? regenerate? human queue?); the interview ladder below answered in writing.

## Interview connection

- "Prompting for JSON vs. function calling vs. constrained decoding — what does each guarantee?" (prompting: nothing; tool/schema APIs: server-side coercion with retries; constrained decoding: grammar-level guarantee at inference time — but none of them save you from *semantically* empty values, which is why your validator still runs).
- "What's the cost of regenerating on failure?" (latency × attempts + token spend — hence repair-before-retry; quantify with your repair-rate: mechanically repairable outputs in this fixture set are ~40%.)
- "Where does this run in production?" (at the trust boundary: model output is untrusted input to your code — same stance as the [tool-authorization lab](../tool-authorization/README.md).)

## Troubleshooting

- **Fence stripping eats valid braces:** strip only the outermost fence lines, and only when they match the exact fence pattern.
- **Coercion loops forever:** repair is single-pass; don't re-validate inside repair — the pipeline re-validates after.
- **Violation paths unclear:** build path strings as you recurse ("$.tags[2].type") — the tests match on them.

## Reference solution & tests

[solution.py](solution.py) · [tests.py](tests.py) — 10 tests.

## Provenance

Original exercise and fixtures (December 2026). The mini-schema language is a teaching subset of JSON Schema (required/type/minimum/pattern/items/properties), simplified deliberately; constrained-decoding references per the repo's [structured-outputs theory topic](../../interview/questions/01-theory.md).
