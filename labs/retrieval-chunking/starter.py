"""Lab 7 starter — deterministic mini-retrieval: chunk, embed-by-trick, rank."""
import re


def chunk_by_words(text, size, overlap):
    """Split text into word chunks with overlap.

    Args:
        text: input string; whitespace separates words.
        size: words per chunk (>= 1).
        overlap: words shared with the PREVIOUS chunk (0 <= overlap < size).

    Yields lists of words (or return a list of lists).

    Rules:
      - The last chunk may be shorter than size.
      - Overlap means chunk i starts at index (size - overlap) * i... NO —
        precisely: chunk i starts where chunk i-1 started + (size - overlap).
      - Raise ValueError for invalid params (size < 1 or not 0 <= overlap < size).
    """
    raise NotImplementedError


def bag_of_words(text_or_words):
    """Deterministic 'embedding': a lowercase word-count dict. No libraries."""
    raise NotImplementedError


def cosine_similarity(a, b):
    """Cosine between two bag-of-words dicts.

    cos = (a · b) / (|a| * |b|), where a·b sums shared keys' products and
    |a| is the L2 norm sqrt(sum v^2). Empty vectors -> 0.0 (never crash).
    """
    raise NotImplementedError


def retrieve(query, chunks, k=5):
    """Rank chunks by cosine similarity to the query; return top-k (index, score),
    highest first. Ties: lower index first. k may exceed len(chunks) — return all."""
    raise NotImplementedError


def recall_at_k(ranked_indices, gold_indices, k):
    """Fraction of gold indices present in the first k of ranked_indices."""
    raise NotImplementedError
