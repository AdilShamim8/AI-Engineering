"""Lab 6 reference solution — tool authorization gate + audit line."""
import re


def check_tool_call(call, policy, session):
    reasons = []
    tool = call.get("tool")
    if tool not in policy:
        return dict(action="deny", reasons=[f"unknown tool: {tool}"])
    spec = policy[tool]
    if session.get("role") not in spec.get("roles", []):
        return dict(action="deny",
                    reasons=[f"role '{session.get('role')}' not permitted on {tool}"])
    for arg, value in call.get("args", {}).items():
        rule = spec.get("arg_rules", {}).get(arg)
        if not rule:
            continue
        allowed = rule.get("allowed")
        if allowed is not None and value not in allowed:
            return dict(action="deny", reasons=[f"arg {arg}={value!r} not in allowed set"])
        pat = rule.get("deny_regex")
        if pat is not None and re.search(pat, str(value)):
            return dict(action="deny", reasons=[f"arg {arg} matches deny pattern"])
    if spec.get("consequential") and not session.get("approved_consequential"):
        return dict(action="needs_approval", reasons=[f"{tool} is consequential"])
    return dict(action="allow", reasons=[])


def audit_log(session, verdict, call):
    reasons = ",".join(verdict.get("reasons", []))
    return f"{session.get('user')}|{call.get('tool')}|{verdict.get('action')}|{reasons}"
