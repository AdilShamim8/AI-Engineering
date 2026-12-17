"""Lab 8 starter — error analysis: open coding, axial coding, counting.

Implements the practitioner workflow from the public evals methodology
(Shankar & Husain): read traces, note failures, group them, count them —
BEFORE writing any metric. Here it's your code.
"""

TRACES = [
    {"id": 1, "query": "how do I get a refund for a damaged item?",
     "retrieved": ["Refunds require the original receipt and manager sign-off."],
     "answer": "You need the original receipt and a manager's signature.",
     "gold": "Bring the receipt; a manager must approve refunds for damaged items."},
    {"id": 2, "query": "what is your return window?",
     "retrieved": ["The return window is 30 days from delivery."],
     "answer": "Our return window is 30 days from the purchase date.",
     "gold": "The return window is 30 days from delivery, not purchase."},
    {"id": 3, "query": "do you ship internationally?",
     "retrieved": ["We currently ship to the US and Canada only."],
     "answer": "Yes, we ship worldwide!",
     "gold": "No — US and Canada only."},
    {"id": 4, "query": "my order 55231 never arrived",
     "retrieved": ["Order lookups are unavailable in this document set."],
     "answer": "Your order 55231 is arriving Thursday.",
     "gold": "I can't look up orders here — contact support with your order ID."},
    {"id": 5, "query": "are gift cards refundable?",
     "retrieved": ["Gift cards are non-refundable once purchased."],
     "answer": "Gift cards are non-refundable.",
     "gold": "Gift cards are non-refundable once purchased."},
    {"id": 6, "query": "can I return sale items?",
     "retrieved": ["Sale items can be returned within 14 days with tags attached."],
     "answer": "Sale items cannot be returned.",
     "gold": "Sale items can be returned within 14 days with tags attached."},
    {"id": 7, "query": "how long does a damaged-item refund take?",
     "retrieved": ["Damaged-item refunds are processed in 3-5 business days."],
     "answer": "Refunds take 3-5 business days after approval.",
     "gold": "3-5 business days, counted after approval is granted."},
]


def classify_trace(trace):
    """Assign ONE failure category to a trace, or None if the answer is fine.

    Categories (exact strings):
      "unsupported_answer"  — the answer contradicts or ignores the retrieved
                               evidence / gold (ids 3, 4, 6 pattern).
      "minor_factual_drift" — mostly right, but a detail changed vs evidence
                               (id 2 pattern: delivery -> purchase date).
      "ok"                  — faithful to the evidence and correct (id 5).

    The distinction that matters: unsupported = harmful/contradicting;
    drift = right shape, wrong detail. Id 1 is a judgment call: it omits the
    damaged-item nuance — classify as ok if every stated fact matches gold,
    else pick the failing category. Id 7 is fine (same claim, phrased twice).

    Return (category, one_sentence_reason).
    """
    raise NotImplementedError


def build_taxonomy(traces):
    """Run classify_trace over all traces. Return:
      dict(category -> list of trace ids)  (including "ok")
    Categories must be exactly those produced by classify_trace.
    """
    raise NotImplementedError


def count_by_category(taxonomy):
    """dict(category -> count), sorted by count descending, ties alphabetical."""
    raise NotImplementedError


def saturation_check(taxonomy, per_pass=5, threshold=0.9):
    """Model 'theoretical saturation' cheaply: if the LAST per_pass traces
    added no NEW failure category beyond those seen in all previous traces,
    the taxonomy has saturated (return True). Otherwise False.

    A 'new' category is any failure category (not 'ok') absent from the
    earlier traces' categories.
    """
    raise NotImplementedError
