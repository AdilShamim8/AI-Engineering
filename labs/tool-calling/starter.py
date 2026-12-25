"""Lab 13 starter — the tool-calling loop around a deterministic mock model.

Run tests:  python3 labs/run_tests.py tool-calling
"""
import json


class ProposalError(Exception):
    """Malformed tool proposal. .message is sent back to the model."""


# ---------------------------------------------------------------- fixtures

WEATHER_DB = {
    "lisbon": {"temp_c": 21, "wind": "windy"},
    "tokyo": {"temp_c": 14, "wind": "calm"},
}

TOOLS = {
    "get_weather": {
        "description": "Weather for a city",
        "parameters": {
            "city": {"type": "string", "required": True},
        },
    },
    "lookup_order": {
        "description": "Order status by id",
        "parameters": {
            "order_id": {"type": "string", "required": True},
        },
    },
    "boom": {
        "description": "Always raises (tests error handling)",
        "parameters": {},
    },
}

ORDERS = {"A-100": "shipped", "B-200": "processing"}


def make_impls():
    def get_weather(city):
        return WEATHER_DB[city.lower()]

    def lookup_order(order_id):
        return ORDERS[order_id]

    def boom():
        raise RuntimeError("kaboom")

    return {"get_weather": get_weather, "lookup_order": lookup_order,
            "boom": boom}


class MockModel:
    """Scripted, deterministic. next() receives the conversation so far
    (list of dicts) and returns the next proposal or answer.

    Scripts are keyed by prompt; each script is a list of turns consumed in
    order. A turn is either {"type": "tool", ...} or {"type": "answer", ...}.
    When the script is exhausted, repeats its last tool turn (loop trap)."""

    def __init__(self, script):
        self.script = list(script)
        self.i = 0
        self.conversation = []

    def next(self):
        turn = self.script[min(self.i, len(self.script) - 1)]
        self.i += 1
        return turn


# ------------------------------------------------------------ the runtime

def validate_proposal(proposal, tools):
    """Return (name, args). Raise ProposalError with a message that names the
    expected schema (the model reads it to self-repair)."""
    raise NotImplementedError


def execute_tool(name, args, tool_impls):
    """Run the tool; return a JSON observation string:
    {"ok": true, "result": ...} or {"ok": false, "error": ..., "error_type": ...}.
    Never let an exception escape."""
    raise NotImplementedError


def truncate_observation(result, limit):
    """Return the JSON observation string, truncated with '...[truncated N]'
    if over limit. The output must remain parseable JSON."""
    raise NotImplementedError


def run_loop(model, tools, tool_impls, prompt, max_turns, obs_limit=500):
    """Drive the loop. Return a dict with:
      type: 'answer' | 'max_turns'
      text: the final answer text (answer only)
      turns: number of model invocations used
      calls: list of (name, args) EXECUTED in order (rejected proposals
             are recorded with name '<rejected>')
      observations: list of observation strings sent back to the model
    """
    raise NotImplementedError
