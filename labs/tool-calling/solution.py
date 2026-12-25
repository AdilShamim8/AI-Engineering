"""Lab 13 reference solution — tool-calling loop around the mock model."""
import json

from starter import (MockModel, ORDERS, ProposalError, TOOLS,  # noqa: F401
                     WEATHER_DB, make_impls)


def validate_proposal(proposal, tools):
    if not isinstance(proposal, dict):
        raise ProposalError("proposal must be a JSON object, got: "
                            f"{type(proposal).__name__}")
    name = proposal.get("tool")
    if not name:
        raise ProposalError("missing required field 'tool'; expected "
                            '{"tool": "<name>", "args": {...}}')
    if name not in tools:
        known = ", ".join(sorted(tools))
        raise ProposalError(f"unknown tool {name!r}; available: {known}")
    spec = tools[name]
    args = proposal.get("args", {})
    if not isinstance(args, dict):
        raise ProposalError("'args' must be an object")
    params = spec.get("parameters", {})
    for pname, pdef in params.items():
        if pname not in args:
            if pdef.get("required"):
                raise ProposalError(
                    f"missing required argument {pname!r} for {name}")
        else:
            expected = pdef["type"]
            value = args[pname]
            ok = {"string": isinstance(value, str),
                  "integer": isinstance(value, int) and not isinstance(value, bool),
                  "number": isinstance(value, (int, float)),
                  "boolean": isinstance(value, bool),
                  "array": isinstance(value, list),
                  "object": isinstance(value, dict)}[expected]
            if not ok:
                raise ProposalError(
                    f"argument {pname!r} of {name} must be {expected}, "
                    f"got {value!r}")
    # least-privilege: pass ONLY declared params back
    return name, {k: v for k, v in args.items() if k in params}


def execute_tool(name, args, tool_impls):
    try:
        result = tool_impls[name](**args)
        return json.dumps({"ok": True, "result": result})
    except Exception as e:  # noqa: BLE001 — observations, not crashes
        return json.dumps({"ok": False, "error": str(e),
                           "error_type": type(e).__name__})


def truncate_observation(result, limit):
    # normalize to a JSON envelope first — observations are ALWAYS objects
    if isinstance(result, str):
        try:
            json.loads(result)
            s = result
        except (json.JSONDecodeError, ValueError):
            s = json.dumps({"ok": True, "result": result})
    else:
        s = json.dumps({"ok": True, "result": result})
    if len(s) <= limit:
        return s
    # truncate the payload but keep the envelope parseable
    cut = max(10, limit - 80)
    return json.dumps({"ok": True, "result":
                       (s[:cut] + f"...[truncated {len(s) - cut}]")})


def run_loop(model, tools, tool_impls, prompt, max_turns, obs_limit=500):
    calls, observations = [], []
    turns_used = 0
    last_proposal = None
    text = None
    while turns_used < max_turns:
        turn = model.next()
        turns_used += 1
        if turn.get("type") == "answer":
            text = turn.get("text", "")
            return dict(type="answer", text=text, turns=turns_used,
                        calls=calls, observations=observations)
        last_proposal = turn
        try:
            name, args = validate_proposal(turn, tools)
        except ProposalError as e:
            calls.append(("<rejected>", str(e)))
            obs = json.dumps({"ok": False, "error": str(e),
                              "error_type": "ProposalError"})
        else:
            obs = execute_tool(name, args, tool_impls)
            calls.append((name, args))
        obs = truncate_observation(obs, obs_limit)
        observations.append(obs)
        # feed the observation back so scripted models can react to it
        if hasattr(model, "on_observation"):
            model.on_observation(obs)
    return dict(type="max_turns", text=None, turns=turns_used,
                calls=calls, observations=observations,
                last_proposal=last_proposal)
