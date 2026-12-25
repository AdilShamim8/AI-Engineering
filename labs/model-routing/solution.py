"""Lab 14 reference solution — model routing and cascade."""
from starter import MODELS


def classify_task(prompt):
    words = prompt.split()
    n = len(words)
    lowered = prompt.lower()
    tier3_marks = ("prove", "architect", "design a", "why does", "debug")
    tier2_marks = ("compare", "summarize", "rewrite")
    if any(m in lowered for m in tier3_marks) or n > 120:
        return 3
    if any(m in lowered for m in tier2_marks) or n >= 40:
        return 2
    return 1


def _cost_order():
    return sorted(MODELS, key=lambda name: MODELS[name]["cost_1k"])


def route(prompt, strategy="cheap_first"):
    tier = classify_task(prompt)
    ordered = _cost_order()
    adequate = [m for m in ordered if MODELS[m]["ceiling"] >= tier]
    first = adequate[0]
    if strategy == "cheapest_adequate":
        return [first]
    # cheap_first: the first adequate model, then bigger ones as fallbacks
    rest = [m for m in ordered if MODELS[m]["cost_1k"] > MODELS[first]["cost_1k"]]
    return [first] + rest


def estimate_cost(models, tokens_in, tokens_out):
    total = 0.0
    for i, name in enumerate(models):
        last = i == len(models) - 1
        toks = tokens_in + (tokens_out if last else 0)
        total += toks / 1000 * MODELS[name]["cost_1k"]
    return total


def run_cascade(prompt, request_tokens, tokens_out, tier_of_prompt):
    plan = route(prompt, strategy="cheap_first")
    tried, billed = [], 0.0
    succeeded = False
    for i, name in enumerate(plan):
        tried.append(name)
        billed += request_tokens / 1000 * MODELS[name]["cost_1k"]
        if MODELS[name]["ceiling"] >= tier_of_prompt:
            billed += tokens_out / 1000 * MODELS[name]["cost_1k"]
            succeeded = True
            break
    return dict(models_tried=tried,
                cost=round(billed, 6),
                succeeded=succeeded,
                tokens_billed=request_tokens * len(tried) + (tokens_out if succeeded else 0))
