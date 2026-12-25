"""Lab 19 starter — AI observability: spans, traces, percentiles, cost.

Run tests:  python3 labs/run_tests.py observability-tracing

The fixture is a synthetic request log (deterministic): 12 traces, each
with spans (retrieve, generate, stream). You implement the analysis a
production dashboard actually runs — the OTel-flavored semantics
(trace = one request; span = one operation with duration and attributes)
without any dependency.
"""

import json

TRACES_JSON = """
[
 {"trace_id": "t01", "spans": [
   {"name": "retrieve", "ms": 40, "tokens": 0,   "status": "ok"},
   {"name": "generate", "ms": 900, "tokens": 210, "status": "ok"}]},
 {"trace_id": "t02", "spans": [
   {"name": "retrieve", "ms": 35, "ms_retry": 1, "tokens": 0, "status": "ok"},
   {"name": "generate", "ms": 880, "tokens": 190, "status": "ok"}]},
 {"trace_id": "t03", "spans": [
   {"name": "retrieve", "ms": 45, "tokens": 0, "status": "ok"},
   {"name": "generate", "ms": 1500, "tokens": 480, "status": "timeout"}]},
 {"trace_id": "t04", "spans": [
   {"name": "retrieve", "ms": 200, "tokens": 0, "status": "retry_then_ok"},
   {"name": "generate", "ms": 870, "tokens": 200, "status": "ok"}]},
 {"trace_id": "t05", "spans": [
   {"name": "retrieve", "ms": 38, "tokens": 0, "status": "ok"},
   {"name": "generate", "ms": 910, "tokens": 220, "status": "ok"}]},
 {"trace_id": "t06", "spans": [
   {"name": "retrieve", "ms": 42, "tokens": 0, "status": "ok"},
   {"name": "generate", "ms": 4200, "tokens": 900, "status": "timeout"}]},
 {"trace_id": "t07", "spans": [
   {"name": "retrieve", "ms": 36, "tokens": 0, "status": "ok"},
   {"name": "generate", "ms": 890, "tokens": 205, "status": "ok"}]},
 {"trace_id": "t08", "spans": [
   {"name": "retrieve", "ms": 41, "tokens": 0, "status": "ok"},
   {"name": "generate", "ms": 895, "tokens": 215, "status": "ok"}]},
 {"trace_id": "t09", "spans": [
   {"name": "retrieve", "ms": 300, "tokens": 0, "status": "retry_then_ok"},
   {"name": "generate", "ms": 905, "tokens": 230, "status": "ok"}]},
 {"trace_id": "t10", "spans": [
   {"name": "retrieve", "ms": 37, "tokens": 0, "status": "ok"},
   {"name": "generate", "ms": 915, "tokens": 225, "status": "ok"}]},
 {"trace_id": "t11", "spans": [
   {"name": "retrieve", "ms": 39, "tokens": 0, "status": "ok"},
   {"name": "generate", "ms": 885, "tokens": 195, "status": "ok"}]},
 {"trace_id": "t12", "spans": [
   {"name": "retrieve", "ms": 44, "tokens": 0, "status": "ok"},
   {"name": "generate", "ms": 1200, "tokens": 350, "status": "ok"}]}
]
"""

TRACES = json.loads(TRACES_JSON)
PRICE_PER_1K = 0.005  # synthetic teaching price: $0.005 per 1k tokens


def span_total_ms(trace):
    """Total duration of a trace: sum of span durations. (In real OTel you
    would subtract nested child spans; these spans are sequential.)"""
    raise NotImplementedError


def percentile(values, p):
    """Nearest-rank percentile (no numpy): sort ascending; the value at
    index ceil(p/100 * n) - 1. p in (0, 100]."""
    raise NotImplementedError


def latency_report(traces):
    """Return dict with p50, p95, p99 of span_total_ms across traces."""
    raise NotImplementedError


def token_report(traces):
    """Return dict(total_tokens=..., est_cost=..., per_trace_avg=...) where
    est_cost uses PRICE_PER_1K and per_trace_avg is the mean tokens."""
    raise NotImplementedError


def error_report(traces):
    """Return dict(timeout_rate=..., retry_rate=..., worst=...) where:
      timeout_rate: fraction of traces with any span status 'timeout'
      retry_rate: fraction of traces with any retry marker
        ('retry_then_ok' or a span with ms_retry)
      worst: trace_id with the largest total duration"""
    raise NotImplementedError


def slo_check(traces, *, p95_ms=2500, timeout_max=0.25):
    """Return dict(meets: bool, reasons: [..]) — collects ALL violations:
      - p95 latency above p95_ms
      - timeout_rate above timeout_max"""
    raise NotImplementedError
