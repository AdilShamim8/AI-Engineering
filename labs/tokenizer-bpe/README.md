# Lab 9 — Build a Tokenizer: Byte-Pair Encoding From Scratch

> Part of [the interview coding labs](../../labs/README.md) · Competency C · 45–60 minutes · CPU only · standard library. Pairs with the [tokenizer topics](../../interview/questions/01-theory.md) and follows the build-it-yourself ordering that Stanford CS336's assignment 1 uses for the same pedagogical purpose (see the [research log](../../research/external-research-log-2026-12-25.md)).

## Learning objectives

1. Explain *why* LLMs tokenize at all — and what "out of vocabulary" really costs.
2. Implement BPE training (learn merges) and encoding (apply merges) as two separate, testable functions.
3. Reason about tokenization's real failure modes: the `\r\n` bug, the digits problem, the multilingual tax — and answer the interview version: "why does the model do worse on your language?"

## Prerequisites

Strings as sequences, dictionaries, sorting with keys, and the attention lab's comfort with "walk the data by hand." No regex required (we split on fixed whitespace, deliberately — real tokenizers use regex pre-tokenization, and the interview question is *why*).

## Problem statement

You are building the tokenizer for a tiny language model. Given a small training corpus, learn a BPE merge table, then encode/decode arbitrary text with it. The catch that makes this a real exercise: **training learns merges from adjacent-pair counts; encoding must apply merges in learned order; decoding must round-trip exactly.** Those three properties are the whole lab.

## Starter exercise

Implement in `starter.py`:

1. `train_bpe(corpus: str, num_merges: int) -> list[tuple[str, str]]` — return the learned merge list **in order**.
   - Start from the corpus as a list of *words* (split on whitespace), each word a tuple of single characters.
   - Repeatedly: count all adjacent symbol-pairs across all words; pick the most frequent (ties: **lexicographically smallest pair** — determinism is graded); merge it everywhere; append `(left, right)` to the merge list. Stop after `num_merges` or when no pair repeats.
2. `encode(text: str, merges: list[tuple[str, str]]) -> list[str]` — split on whitespace; within each word, apply merges **in learned order** (a merge applies only within a word, never across words); return the token list **with words re-joined by their whitespace** (see the docstring — you must preserve text structure).
3. `decode(tokens: list[str]) -> str` — exact inverse of encode for the same merge table.

## Deterministic fixtures

The test corpus is small and pinned: `"low low low lower newest newest newest newest newest widest"` — the classic BPE teaching corpus (used in its numeric form across BPE explanations since Sennrich et al. 2016; the string form here is original). Expected merges for `num_merges=6` are asserted exactly, so any off-by-one in pair counting or tie-breaking fails loudly.

Edge-case fixtures: the `\r\n` sentence (why GPT-2's tokenizer splits ` .` differently than `.` — a leading-space token family), digit strings (`12345` — why some tokenizers split digits into single characters: stable value arithmetic), and round-trip text with unusual spacing.

## Failure scenarios (the tests grade these)

- **Cross-word contamination:** merging `("e","s")` across word boundaries corrupts decoding — tests catch it with asymmetric whitespace.
- **Wrong merge order at encode time:** applying merges greedily by frequency instead of learned order breaks `lowest`-vs-`newest` fixtures.
- **Non-determinism:** any dict-iteration or sort instability changes the merge table; tests pin the exact table.
- **The empty/degenerate cases:** `num_merges=0`, a corpus with no repeated pairs, encoding text with characters absent from training (they stay as single tokens — the OOV behavior of subword models).

## Evaluation metrics

Exact-match grading: merge table equality, encode output equality, and **round-trip losslessness** (the metric that matters in production: `decode(encode(x)) == x` for every fixture, including trailing spaces).

## Reproduction commands

```bash
python3 labs/run_tests.py tokenizer-bpe        # grade against reference
python3 labs/tokenizer-bpe/starter.py          # run the demo block (prints merges + a round-trip check)
```

## Expected learner deliverables

`starter.py` implementing the three functions; a hand-computed merge trace for the fixture corpus on paper for `num_merges=3`; and one paragraph (in the learner's own notes) answering: *why does an identical model appear "worse" in a language whose words tokenize into more pieces?* (Answer via tokens-per-word arithmetic on a real example, not vibes.)

## Interview connection

- "Walk me through BPE training" — you can now literally do it, including the tie-breaking and the never-across-words rule.
- "Why not character-level?" — you can compute: with the fixture's 6 merges you cut the sequence ~35% at zero vocabulary cost; extrapolate that argument.
- "Why do tokenizer bugs break code models?" — the `\r\n` and digit fixtures are the miniature.
- Follow-up ladder lives in [theory: tokenization topics](../../interview/questions/01-theory.md).

## Troubleshooting

- **Round-trip fails on double spaces:** you dropped whitespace at encode; carry it token-boundary-explicit (the starter's docstring shows the trick: tokenize *with* the following space attached, or emit an explicit marker).
- **Wrong merge table:** check ties first — `("e","s")` vs `("s","t")` at equal counts must resolve lexicographically; then check you're counting within-word pairs only.
- **Infinite loop:** your merge-everywhere step isn't replacing all occurrences, so the count never drops.

## Reference solution & tests

`solution.py` passes `tests.py` (8 tests). Read it **after** your own attempt: [solution.py](solution.py) · [tests.py](tests.py).

## Provenance

Original exercise and fixtures (December 2026). BPE algorithm from Sennrich et al., "Neural Machine Translation of Rare Words with Subword Units" (2016); the CS336 assignment-1 ordering (tokenize → train) informed the lab's structure. Deterministic corpus in string form written for this repository.
