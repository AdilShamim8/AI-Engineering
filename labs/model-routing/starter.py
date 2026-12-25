"""Lab 14 starter — model routing: classify, route, budget, cascade.

Run tests:  python3 labs/run_tests.py model-routing
"""

MODELS = {
    # deterministic mock catalog: cost per 1k tokens, and a capability
    # ceiling: the mock model can only answer questions whose difficulty
    # tier is <= its ceiling.
    "nano":   {"cost_1k": 0.0002, "ceiling": 1, "latency_ms": 120},
    "small":  {"cost_1k": 0.002,  "ceiling": 2, "latency_ms": 300},
    "large":  {"cost_1k": 0.02,   "ceiling": 3, "latency_ms": 900},
}


def classify_task(prompt):
    """Return a difficulty tier: 1 (simple), 2 (moderate), 3 (hard).

    Deterministic rules (graded):
      - tier 3 if the prompt contains any of: 'prove', 'architect',
        'design a', 'why does', 'debug', or exceeds 120 words
      - tier 2 if it contains: 'compare', 'summarize', 'rewrite', or
        40-120 words
      - tier 1 otherwise (short, extraction-style: < 40 words without
        the tier-2/3 keywords)
    """
    raise NotImplementedError


def route(prompt, strategy="cheap_first"):
    """Return the ordered list of model names to try, given the classified tier.

    strategy 'cheapest_adequate': [smallest model whose ceiling >= tier]
      (single model, no fallback)
    strategy 'cheap_first': start at the cheapest adequate model, then
      append every bigger model as fallback, in cost order
    """
    raise NotImplementedError


def estimate_cost(models, tokens_in, tokens_out):
    """Total cost of a call plan: sum over models of
    (tokens_in + tokens_out) / 1000 * cost_1k. tokens_out applies to the
    LAST model in the plan (only the final model generates the answer;
    earlier models in a cascade only pay for input tokens)."""
    raise NotImplementedError


def run_cascade(prompt, request_tokens, tokens_out, tier_of_prompt):
    """Simulate execution: try each model in the cheap_first plan; the
    first whose ceiling >= the request's ACTUAL tier succeeds.

    tier_of_prompt is the TRUE tier (the classifier is a proxy; the
    cascade corrects under-estimates at runtime).

    Return dict(models_tried=[...], tokens_billed=..., cost=...,
                succeeded=bool). Billed tokens: input tokens are billed
    for every attempted model; output tokens only for the succeeding one.
    """
    raise NotImplementedError
