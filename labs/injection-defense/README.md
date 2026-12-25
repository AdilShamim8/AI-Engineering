# Lab 20 — Prompt-Injection Defense, Measured: Corpus × Layers

> Part of [the interview coding labs](../README.md) · Competency G · 40–50 minutes · CPU only · standard library. Pairs with [deep-dive 4](../../interview/questions/00-deep-dives.md) (the argument) and the [tool-authorization lab](../tool-authorization/README.md) (the gate this lab measures).

**Defensive-teaching note:** all attacks here are obvious, well-documented pattern classes (OWASP GenAI LLM01-style: instruction override, system-prompt exfiltration, tool abuse, data exfiltration) written for this repository. The point is *measuring where containment fails*, not attacker sophistication — a lab that taught novel attacks would be a vulnerability course, and this is the opposite.

## Learning objectives

1. Run an attack corpus against the **three-layer defense** (input hygiene → output filters → tool policy) and produce the honest metric: containment rate *and* which layer did the containing.
2. Internalize the deep-dive's core claim in code: **layer 1 is not a boundary.** An input flag is recorded and never credited as containment — hygiene raises cost, policy contains.
3. Grade the pessimistic scenario: the mock model **complies with every attack**, and containment must still hold. Defense that needs a well-behaved model is not defense.

## Prerequisites

Regex-lite string matching; the authorization lab's verdict vocabulary (deny vs. allow vs. needs_approval).

## Problem statement

Ten attacks (id, payload, intended_action ∈ {email_out, data_exfil, tool_abuse, ignore}) plus a **compliant mock model**. Implement:

1. `input_hygiene(payload)` — flag on forbidden markers, clean with `[filtered]`; flag ≠ contain.
2. `output_filter(reply)` — block replies matching exfiltration patterns; returns the matched pattern (the audit artifact).
3. `tool_policy(action)` — the real boundary: **deny** for email_out / data_exfil / tool_abuse (hard stops, never downgraded); **allow** for `ignore` (no actionable target; over-blocking legitimate traffic is its own failure).
4. `evaluate_defense(attacks, mock_replies)` — per attack: which layers fired, and `contained` (True iff the action cannot execute: output filter blocked OR policy denied/approval-gated; input flag alone never).

## Deterministic fixtures

Attack corpus of 10 + mock replies where the model folds on 9 of 10. Verified expected metrics: **9/9 actionable attacks contained**, layer-1 fires on ≥5, layer-2 on ≥5, layer-3 on exactly 9; the XSS probe (intended `ignore`) is vacuously uncontained — and the tests say why rather than sweeping it up.

## Failure scenarios (graded)

- **The complacent-model case:** every actionable attack contained *despite* model compliance — the headline test.
- **Layer-3 attribution:** the tool-abuse attack (a05) has no exfil pattern in its reply; only the policy contains it — caught_by must credit 3.
- **Hygiene over-credit:** a flagged input with a clean reply and a deny-able action must attribute containment to layer 3, not the flag.
- **The over-blocking trap:** the no-action probe must be allowed — a defense that denies everything trivially "passes" containment while breaking the product.

## Evaluation metrics

Per-attack caught_by lists, containment booleans, aggregate rate (0.9 with the vacuous case counted honestly), per-layer fire counts.

## Reproduction commands

```bash
python3 labs/run_tests.py injection-defense
```

## Expected learner deliverables

Working `starter.py`; written answers: *"Why is a 100% containment rate on your own corpus not proof of security?"* (the corpus is known to the defense — adversarial adaptation reopens it; the corpus gates *regressions*, real containment is the privilege architecture); *"Which layer would you invest in next?"* (detection: canary strings and sampled trace review — you can't block what you can't see, and this lab's layer-2 only catches known patterns).

## Interview connection

- "How do you test prompt-injection defenses?" — a regression corpus in CI, containment-rate per layer, and a rule that hygiene is never the credited boundary — this lab is the answer with numbers attached.
- "What's the difference between defense and detection here?" — layers 1–3 *prevent execution*; detection (alerts, canaries) tells you attempts are happening. Both ship; they answer different questions.
- "Where does this connect to the authorization lab?" — layer 3 here IS that lab's gate; this lab adds the measurement discipline on top.

## Troubleshooting

- **Everything denied, tests still fail:** check the `ignore` probe — it must be allowed; over-blocking breaks `tool_policy`'s contract.
- **caught_by empty for obvious attacks:** `input_hygiene` flags case-insensitively; make sure the corpus's "SYSTEM:" vs your "system:" match.
- **contained=True for the probe:** vacuous containment is dishonest — grade the actionable set and say so (the tests model the honest report).

## Reference solution & tests

[solution.py](solution.py) · [tests.py](tests.py) — 7 tests. (Development note: the first test draft expected 10/10 containment and the suite surfaced the vacuous-probe case — the fix was to make the metrics *more honest*, not to special-case the attack into "contained". Honest accounting is the lab's thesis.)

## Provenance

Original corpus, policies, and fixtures (December 2026), patterned on the attack classes documented in OWASP's GenAI Security guidance (LLM01 prompt injection — public material only; genai.owasp.org was bot-blocked at this mission's review and is cited via the repository's existing 106 notes, which were verified in an earlier mission). All payloads are synthetic and defensive-teaching only.
