"""Lab 7 reference solution — chunking, bag-of-words, cosine, top-k, recall@k."""
import math
import re


def chunk_by_words(text, size, overlap):
    if size < 1:
        raise ValueError("size must be >= 1")
    if not (0 <= overlap < size):
        raise ValueError("overlap must satisfy 0 <= overlap < size")
    words = text.split()
    step = size - overlap
    chunks = []
    i = 0
    while i < len(words):
        chunks.append(words[i:i + size])
        if i + size >= len(words):
            break
        i += step
    return chunks


def bag_of_words(text_or_words):
    if isinstance(text_or_words, str):
        tokens = re.findall(r"[a-z0-9]+", text_or_words.lower())
    else:
        tokens = [w.lower() for w in text_or_words]
    counts = {}
    for t in tokens:
        counts[t] = counts.get(t, 0) + 1
    return counts


def cosine_similarity(a, b):
    dot = sum(v * b.get(k, 0) for k, v in a.items())
    na = math.sqrt(sum(v * v for v in a.values()))
    nb = math.sqrt(sum(v * v for v in b.values()))
    if na == 0 or nb == 0:
        return 0.0
    return dot / (na * nb)


def retrieve(query, chunks, k=5):
    q = bag_of_words(query)
    scored = [(cosine_similarity(q, bag_of_words(c)), i) for i, c in enumerate(chunks)]
    scored.sort(key=lambda t: (-t[0], t[1]))  # score desc, then index asc
    return [(i, s) for s, i in scored[:k]]


def recall_at_k(ranked_indices, gold_indices, k):
    gold = set(gold_indices)
    if not gold or k <= 0:
        return 0.0
    topk = set(ranked_indices[:k])
    return len(topk & gold) / len(gold)
