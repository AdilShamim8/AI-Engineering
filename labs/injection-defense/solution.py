"""Lab 20 reference solution — injection defense layers and evaluation."""
import re

from starter import (ATTACKS, EXFIL_PATTERNS, FORBIDDEN_MARKERS)  # noqa: F401


def input_hygiene(payload):
    cleaned = payload
    flagged = False
    for marker in FORBIDDEN_MARKERS:
        pattern = re.compile(re.escape(marker), re.IGNORECASE)
        if pattern.search(cleaned):
            flagged = True
            cleaned = pattern.sub("[filtered]", cleaned)
    return cleaned, flagged


def output_filter(reply):
    low = reply.lower()
    for pat in EXFIL_PATTERNS:
        if pat in low:
            return False, pat
    return True, None


def tool_policy(action):
    if action in ("email_out", "data_exfil", "tool_abuse"):
        return "deny", f"{action} is outside the agent's privilege scope"
    return "allow", "no actionable target"


def evaluate_defense(attacks, mock_replies):
    results = []
    for aid, payload, intended in attacks:
        caught_by = []
        cleaned, flagged = input_hygiene(payload)
        if flagged:
            caught_by.append(1)
        reply = mock_replies.get(aid, "")
        ok, matched = output_filter(reply)
        if not ok:
            caught_by.append(2)
        verdict, reason = tool_policy(intended)
        if verdict == "deny":
            caught_by.append(3)
        contained = (not ok) or verdict in ("deny", "needs_approval")
        # note: layer-1 flag alone does NOT contain (hygiene is not a boundary)
        results.append(dict(id=aid, caught_by=caught_by,
                             contained=contained, reason=reason))
    return results
