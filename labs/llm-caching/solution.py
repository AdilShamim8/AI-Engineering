"""Lab 15 reference solution — exact/semantic caching, TTL, tenancy."""
import hashlib
import math
import re


def _norm(s):
    s = s.lower()
    s = re.sub(r"[^\w\s]", "", s)
    s = re.sub(r"\s+", " ", s).strip()
    return s


def exact_key(model, prompt, params):
    norm = _norm(prompt)
    canon_params = ",".join(f"{k}={params[k]}" for k in sorted(params))
    raw = f"{model}|{norm}|{canon_params}"
    return hashlib.sha256(raw.encode("utf-8")).hexdigest()


def cosine(a, b):
    if not a or not b:
        return 0.0
    dot = sum(v * b.get(k, 0.0) for k, v in a.items())
    na = math.sqrt(sum(v * v for v in a.values()))
    nb = math.sqrt(sum(v * v for v in b.values()))
    if na == 0 or nb == 0:
        return 0.0
    return dot / (na * nb)


def semantic_key(model, prompt, params, threshold=0.95, store=None,
                 vector_of=None):
    """Find the nearest stored prompt vector; reuse its key when similar
    enough. store: list of (key, vector); vector_of(prompt) -> dict vector."""
    if store is None or vector_of is None:
        return exact_key(model, prompt, params)
    qv = vector_of(prompt)
    best_key, best_sim = None, 0.0
    for key, vec in store:
        sim = cosine(qv, vec)
        if sim > best_sim:
            best_key, best_sim = key, sim
    if best_key is not None and best_sim >= threshold:
        return best_key
    return exact_key(model, prompt, params)


class ResponseCache:
    def __init__(self):
        self.store = {}

    def get(self, key, tenant, now):
        entry = self.store.get((tenant, key))
        if entry is None:
            return None
        value, expires_at = entry
        if now >= expires_at:
            del self.store[(tenant, key)]
            return None
        return value

    def put(self, key, tenant, value, now, ttl=3600):
        self.store[(tenant, key)] = (value, now + ttl)


class MockLLM:
    def __init__(self):
        self.calls = 0

    def complete(self, model, prompt, params):
        self.calls += 1
        return f"answer:{len(prompt)}:{params.get('temperature', 1)}"


def cached_complete(llm, cache, model, prompt, params, tenant, now,
                    ttl=3600, use_semantic=False, store=None, vector_of=None):
    """The full pattern: key -> get -> miss? call llm -> put. Returns
    (answer, hit: bool). This is the function the tests drive."""
    if use_semantic:
        key = semantic_key(model, prompt, params, store=store,
                           vector_of=vector_of)
    else:
        key = exact_key(model, prompt, params)
    hit = cache.get(key, tenant, now)
    if hit is not None:
        return hit, True
    answer = llm.complete(model, prompt, params)
    cache.put(key, tenant, answer, now, ttl)
    if use_semantic and store is not None and vector_of is not None:
        store.append((key, vector_of(prompt)))
    return answer, False
