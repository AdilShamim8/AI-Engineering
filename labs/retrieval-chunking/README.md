# Lab 7 — Mini-Retrieval: Chunking, Similarity, Top-k, Recall@k

> Part of [the interview coding labs](../README.md) · Competency D/E · 45–60 minutes · CPU only · standard library; zero ML dependencies.

## The problem

"Build retrieval" in interviews usually means a whiteboard version: chunk a document, score chunks against a query, return the top k, and *measure whether the right chunk survived*. This lab builds that pipeline end-to-end with a **deterministic stand-in for embeddings** (bag-of-words + cosine) — so every score is hand-checkable and every ranking is reproducible, while the code shape is exactly what a real vector pipeline has: chunker → encoder → scorer → ranker → evaluator.

The last step is the one that matters: `recall@k` turns "seems to retrieve well" into a number — and it's the same `recall@k` every RAG evaluation actually reports (see lab 2 and [deep-dive 3](../../interview/questions/00-deep-dives.md)).

## The fixture

A synthetic 40-word refund-policy paragraph — written for this repository, no external data, no PII, deterministic by construction. Queries ("manager approval exceptions", "refund window thirty days") are also original.

## Input / output requirements

In `starter.py`:

1. `chunk_by_words(text, size, overlap)` — step = `size - overlap`; chunk *i* starts at `step·i`; the last chunk may be short; exact fits emit no empty tail; `ValueError` for `size < 1` or `overlap >= size`.
2. `bag_of_words(text_or_words)` — lowercase word-count dict; accepts a string (tokenizes on non-alphanumerics) or a list (lowercases).
3. `cosine_similarity(a, b)` — dot over shared keys over L2 norms; empty vector → `0.0`, never a crash.
4. `retrieve(query, chunks, k)` — top-k `(index, score)`, score descending, **ties by lower index** (deterministic ranking matters — nondeterministic tie-breaks are a classic eval bug).
5. `recall_at_k(ranked_indices, gold_indices, k)` — fraction of gold present in the first k.

## Edge cases the tests cover

- Overlap correctness: consecutive chunks share exactly `overlap` words (checked by content, not just lengths).
- Exact-fit boundary: 4 words at size 2 → exactly two chunks, no third.
- Invalid `(size, overlap)` combinations raise, including `overlap == size`.
- Empty-vector cosine; order-independence; word-count determinism.
- `k > corpus size` returns everything.
- The end-to-end promise: the query's gold chunk is found by *content search on the fixture*, not a hard-coded index — then `recall@k` is computed against it.

## Progressive hints

<details><summary>Hint 1 — step, not slice</summary>

Overlap is not "re-slice at size with a fixed lag": chunk i starts at `i * (size - overlap)`. Writing the loop as `while i < len(words): ... i += step` with a proper exit handles the tail and the exact fit in one structure.

</details>
<details><summary>Hint 2 — ties decide reproducibility</summary>

Sort by `(-score, index)`. If you sort by score alone, Python's stable sort happens to preserve input order — until someone feeds you a different iteration order and your eval numbers move. Deterministic tie-breaks are part of the contract.

</details>
<summary>Hint 3 — recall@k divides by gold, not by k</summary>

The denominator is `len(gold)`; retrieved-but-not-gold items don't count. That asymmetry is why recall can be 1.0 with k=1 (one gold, found) and 0.5 with k=10 (two gold, one found).

</details>

## Reference solution & tests

```bash
python3 labs/run_tests.py retrieval-chunking
```

## Interview follow-ups

1. "Bag-of-words fails for synonyms — what's the real-system fix?" (Dense embeddings: the *same pipeline* with a different `bag_of_words`; then hybrid BM25+dense because exact terms — part numbers, statute names — still beat dense on lexical queries; see the [RAG unit](../../102_AI-Application-Development/03-RAG/README.md).)
2. "Chunk size 10 words here — production?" (256–1k tokens with 10–15% overlap, structure-aware at boundaries; the *reason* is answer-atomicity, not a magic number.)
3. "Your recall@5 is 0.92 but end answers still fail." (Presence ≠ use: rank and position still matter — deep-dive [10](../../interview/questions/00-deep-dives.md); and generation may ignore context — deep-dive 3's groundedness category.)

## Complexity & Trade-offs

Chunking O(n); scoring O(#chunks × query overlap) with dict lookups — the naive-scan cost that ANN indexes (HNSW) exist to remove at ~log scale. The trade-off interviewers want named: **overlap buys recall at the price of duplicate retrieval and storage** — overlap raises the chance the gold sentence survives a boundary split, and doubles some chunks' storage/cost; 10–15% is the usual compromise, measured, not assumed.

## Provenance

Original exercise, 40-word fixture, and tests written for this repository (November 2026). Recall@k/precision@k conventions follow standard IR evaluation (BEIR-style); the deterministic-embedding substitution is a teaching device of this lab, not a production recommendation.
