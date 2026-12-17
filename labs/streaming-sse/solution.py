"""Lab 5 reference solution — SSE stream parsing with stops, caps, and aborts."""
import json


def parse_sse_stream(events, *, max_output_tokens=None, stop_sequences=()):
    text = ""
    usage = None
    skipped = 0
    for i, event in enumerate(events):
        for line in event.splitlines():
            if line.startswith(":"):
                continue
            if not line.startswith("data:"):
                if line.startswith("event:"):
                    if "aborted" in line:
                        return dict(text=text, usage=usage, stopped="aborted",
                                    skipped_events=skipped)
                continue
            payload = line[len("data:"):].strip()
            if payload == "[DONE]":
                return dict(text=text, usage=usage, stopped="end",
                            skipped_events=skipped)
            try:
                obj = json.loads(payload)
            except json.JSONDecodeError:
                skipped += 1
                continue
            if obj.get("type") == "content_block_delta":
                text += obj.get("delta", {}).get("text", "")
                for seq in stop_sequences:
                    pos = text.find(seq)
                    if pos != -1:
                        return dict(text=text[:pos], usage=usage, stopped="stop",
                                    skipped_events=skipped)
                if max_output_tokens is not None and len(text) >= max_output_tokens:
                    return dict(text=text[:max_output_tokens], usage=usage,
                                stopped="length", skipped_events=skipped)
            elif obj.get("type") == "usage":
                usage = obj.get("usage")
    return dict(text=text, usage=usage, stopped="end", skipped_events=skipped)


def sse_first_token_latency(events):
    for i, event in enumerate(events, start=1):
        for line in event.splitlines():
            if not line.startswith("data:"):
                continue
            payload = line[len("data:"):].strip()
            if payload == "[DONE]":
                continue
            try:
                obj = json.loads(payload)
            except json.JSONDecodeError:
                continue
            if obj.get("type") == "content_block_delta" and obj.get("delta", {}).get("text"):
                return i
    return None
