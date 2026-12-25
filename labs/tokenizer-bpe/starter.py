"""Lab 9 starter — byte-pair encoding: train merges, encode, decode.

Run tests:  python3 labs/run_tests.py tokenizer-bpe
"""
import re


def train_bpe(corpus: str, num_merges: int) -> list:
    """Learn a BPE merge table from a corpus.

    Algorithm:
      1. Split corpus on whitespace into words; each word is a tuple of chars.
      2. Repeat up to num_merges times:
         a. Count adjacent (left, right) symbol pairs WITHIN each word.
         b. Pick the pair with the highest count; ties -> lexicographically
            smallest (left, right). If no pair has count >= 2, stop.
         c. Merge that pair everywhere (within words only), append it to
            the merge list.

    Return the merge list IN ORDER: [(a, b), (c, d), ...]
    """
    raise NotImplementedError


def encode(text: str, merges: list) -> list:
    """Encode text into a token list whose concatenation IS the text.

    Contract (tests grade this exactly):
      - Spaces survive as their own tokens, attached to the word boundary
        (GPT-2 style): ''.join(tokens) == text must hold for ANY text,
        including multiple/consecutive spaces.
      - Within each word, apply merges in learned order: for each merge
        (a, b) in merges, repeatedly replace adjacent [a, b] with the
        single symbol a+b until no more occurrences *within the word*.
        Never merge across a word boundary (spaces are never part of a
        merge).

    Hint: one approach — split with re.findall(r"(\s*)(\S*)", text),
    tokenize each (space, word) piece, and let spaces pass through as
    tokens.
    """
    raise NotImplementedError


def decode(tokens: list) -> str:
    """Inverse of encode for the same merge table: ''.join(tokens).

    With spaces carried as tokens, decode is exactly the empty-string
    join — lossless by construction.
    """
    raise NotImplementedError


if __name__ == "__main__":
    corpus = ("low low low lower newest newest newest newest newest widest")
    merges = train_bpe(corpus, 6)
    print("learned merges:", merges)
    text = "low lower newest widest"
    toks = encode(text, merges)
    print("tokens:", toks)
    print("round-trip ok:", decode(toks) == text)
