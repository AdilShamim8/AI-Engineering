"""Lab 12 starter — parse, validate, repair, pipeline for model JSON.

Run tests:  python3 labs/run_tests.py structured-outputs
"""
import json
import re


class OutputParseError(Exception):
    """The text is not parseable as JSON (after fence/prose stripping)."""


class OutputValidationError(Exception):
    """The parsed object still violates the schema after repair.

    Carries .violations (list of strings)."""


def parse_model_output(text):
    """Extract and parse JSON from model output.

    Handles, in order:
      1. clean JSON
      2. fenced JSON: ```json ... ``` (or plain ```)
      3. JSON embedded in prose (find the first '{' ... matching last '}')
    Raises OutputParseError when nothing parseable remains.
    """
    raise NotImplementedError


def validate(obj, schema):
    """Return a list of violation strings (empty list = valid).

    Schema subset:
      {"type": "object"|"array"|"string"|"integer"|"number"|"boolean",
       "required": [...],            # object: keys that must exist
       "properties": {...},          # object: sub-schemas per key
       "items": {...},               # array: schema per item
       "minimum": n,                 # number/integer
       "pattern": "regex"}           # string
    Violation strings must include a path like "$.age" or "$.tags[1]".
    """
    raise NotImplementedError


def repair(obj, violations, schema, max_repairs=3):
    """Apply mechanical fixes, at most max_repairs of them.

    Repairable: unknown-key drop, safe int coercion ("42" -> 42),
    dropping an array item that itself violates items.
    NOT repairable: missing required keys, wrong non-coercible types,
    pattern failures, minimum violations on real numbers.
    Returns (repaired_obj, remaining_violations).
    """
    raise NotImplementedError


def pipeline(text, schema, max_repairs=3):
    """parse -> validate -> repair -> re-validate.

    Raises OutputParseError / OutputValidationError; returns the object
    only when the final validation is clean.
    """
    raise NotImplementedError
