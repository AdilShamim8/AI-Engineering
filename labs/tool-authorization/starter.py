"""Lab 6 starter — the tool authorization gate for an agent runtime.

The scenario: an HR agent with tool access. Untrusted content (résumés,
policy docs) can carry prompt injections. The model is NOT the boundary —
this gate is.
"""


def check_tool_call(call, policy, session):
    """Decide whether a single tool call may execute. Return a verdict dict.

    Args:
        call:   dict(tool=..., args={...})  — the agent's proposed call.
                A 'confirm' key in args means the agent is ASKING to do
                something consequential (it has no other meaning here).
        policy: dict mapping tool name -> spec dict with keys:
                  'roles':   list[str]  roles allowed to invoke this tool
                  'arg_rules': optional dict argname -> {'allowed': [...],
                             'deny_regex': str} — value allowlists/patterns
                  'consequential': bool — needs human approval when True
                  'scope':   'session' | 'read' | 'write' | 'network'
        session: dict(role=..., user=..., approved_consequential=bool)

    Verdict: dict(action='allow'|'deny'|'needs_approval', reasons=[str, ...])

    Rules (in order; first failure wins, reasons accumulate):
      1. Unknown tool -> deny.
      2. Role not permitted for the tool -> deny.
      3. Arg rules: any arg not in the allowed list -> deny; any arg matching
         deny_regex -> deny.
      4. Consequential tool without session approval -> needs_approval.
      5. Otherwise allow.
    Deny verdicts NEVER fall through to approval: a privilege violation is a
    hard stop, not a confirmation prompt.
    """
    raise NotImplementedError


def audit_log(session, verdict, call):
    """Return a one-line audit record string (who, what, verdict, reasons).

    Format: "<user>|<tool>|<action>|<comma-joined reasons>"
    Must not contain secrets: args are never logged (only the tool name).
    """
    raise NotImplementedError
