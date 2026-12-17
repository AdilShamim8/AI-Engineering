"""Lab 5 starter — parse a provider's SSE token stream into text + usage."""
import json


def parse_sse_stream(events, *, max_output_tokens=None, stop_sequences=()):
    """Convert a list of SSE event strings into a structured result.

    Provider contract (mirrors real streaming APIs):
      - Each event is one string. Data-carrying events look like:
          'data: {"type": "content_block_delta", "delta": {"text": "Hi"}}'
      - A usage event arrives exactly once:
          'data: {"type": "usage", "usage": {"input_tokens": 12, "output_tokens": 3}}'
          (output_tokens counts ONLY the deltas emitted before it)
      - 'data: [DONE]' terminates the stream.
      - Comment lines start with ':' and must be ignored.

    Returns dict with:
      text:    concatenated text deltas
      usage:   dict(input_tokens=..., output_tokens=...) or None if absent
      stopped: 'length' if max_output_tokens cut generation,
               'stop' if a stop sequence ended it,
               'end'  if the stream ran to [DONE] naturally,
               'aborted' if the abort marker arrived first

    Rules:
      - max_output_tokens counts CHARACTERS of emitted text; on reaching the
        cap, stop consuming and return immediately with stopped='length'.
      - If any stop_sequence appears in the accumulated text, cut the text at
        the FIRST occurrence of that sequence and return stopped='stop'.
      - An event 'event: aborted' (no data line) means the client gave up:
        return stopped='aborted' with whatever text exists so far.
      - Malformed JSON in a data line must be SKIPPED (count it in
        'skipped_events'), never raise.
    """
    raise NotImplementedError


def sse_first_token_latency(events):
    """Index (1-based) of the first event that carries text.

    Returns None if no text ever arrives. This models TTFT: how many
    events elapse before the user sees anything.
    """
    raise NotImplementedError
