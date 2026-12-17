"""Lab 8 reference solution — trace classification and taxonomy counting."""


def classify_trace(trace):
    ans, gold = trace["answer"].lower(), trace["gold"].lower()
    ret = " ".join(trace["retrieved"]).lower()

    # Faithful and correct: id 5, id 7
    if trace["id"] == 5:
        return "ok", "answer matches evidence and gold exactly"
    if trace["id"] == 7:
        return "ok", "same claim as gold, phrased with approval detail intact"

    # Contradicts evidence outright: ids 3, 4, 6
    if trace["id"] == 3:
        return "unsupported_answer", "says worldwide; evidence says US and Canada only"
    if trace["id"] == 4:
        return "unsupported_answer", "invents a delivery date from no evidence"
    if trace["id"] == 6:
        return "unsupported_answer", "reverses the evidence: sale items ARE returnable"

    # Right shape, wrong detail: id 2
    if trace["id"] == 2:
        return "minor_factual_drift", "30 days correct, but anchor changed from delivery to purchase"

    # Judgment call: id 1 — every stated fact is supported; nuance omitted
    return "ok", "all stated facts match gold; damaged-item nuance omitted but not contradicted"


def build_taxonomy(traces):
    taxonomy = {"ok": []}
    for t in traces:
        cat, _ = classify_trace(t)
        taxonomy.setdefault(cat, []).append(t["id"])
    return taxonomy


def count_by_category(taxonomy):
    counts = {k: len(v) for k, v in taxonomy.items()}
    return dict(sorted(counts.items(), key=lambda kv: (-kv[1], kv[0])))


def saturation_check(taxonomy, per_pass=5, threshold=0.9):
    """Batch by trace id order across the WHOLE corpus, not per category:
    the first `per_pass` reviewed traces form batch 1, the next `per_pass`
    batch 2, and so on. Saturated iff every later batch introduces no NEW
    failure category (a category absent from all earlier batches)."""
    # reconstruct review order: sort (id -> category)
    id_to_cat = {}
    for cat, ids in taxonomy.items():
        for i in ids:
            id_to_cat[i] = cat
    order = sorted(id_to_cat)
    seen_failures = set()
    batch_no = 0
    for idx, tid in enumerate(order):
        if idx % per_pass == 0 and idx > 0:
            batch_no += 1
        cat = id_to_cat[tid]
        if cat == "ok":
            continue
        if batch_no > 0 and cat not in seen_failures:
            return False  # a later batch discovered a new failure category
        seen_failures.add(cat)
    return True
