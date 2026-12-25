"""Lab 9 reference solution — BPE train, encode, decode.

Tokenization contract (GPT-2 style, simplified): tokens carry their
structure. encode() emits one token list whose concatenation IS the text:
spaces are preserved by attaching them to the token that follows them.
decode() is literally ''.join(tokens) — lossless by construction.
"""
import re


def _merge_word(syms, pair):
    out, i = [], 0
    while i < len(syms):
        if i + 1 < len(syms) and (syms[i], syms[i + 1]) == pair:
            out.append(syms[i] + syms[i + 1])
            i += 2
        else:
            out.append(syms[i])
            i += 1
    return out


def train_bpe(corpus: str, num_merges: int) -> list:
    words = [tuple(w) for w in corpus.split()]
    # word frequencies drive merge counts (classic BPE speedup and the
    # interview talking point: frequencies, not strings, drive merges)
    vocab = {}
    for w in words:
        vocab[w] = vocab.get(w, 0) + 1

    merges = []
    for _ in range(num_merges):
        pair_counts = {}
        for w, freq in vocab.items():
            for i in range(len(w) - 1):
                p = (w[i], w[i + 1])
                pair_counts[p] = pair_counts.get(p, 0) + freq
        if not pair_counts:
            break
        # highest count; ties -> lexicographically smallest pair
        best = min(pair_counts.items(), key=lambda kv: (-kv[1], kv[0]))[0]
        if pair_counts[best] < 2:
            break
        merges.append(best)
        new_vocab = {}
        for w, freq in vocab.items():
            nw = tuple(_merge_word(list(w), best))
            new_vocab[nw] = new_vocab.get(nw, 0) + freq
        vocab = new_vocab
    return merges


def encode(text: str, merges: list) -> list:
    """Split on spaces, tokenize each word, and attach its leading space to
    the word's first token — so ''.join(tokens) == text exactly."""
    tokens = []
    # split into (leading-space?, word) pieces; every space belongs to the
    # word that follows it (text starting with a space gets it on token 0)
    pieces = re.findall(r"(\s*)(\S*)", text)
    # re.findall with two groups returns pairs incl. a trailing ('','')
    for space, word in pieces:
        if not space and not word:
            continue
        syms = list(space + word) if word else [space]
        if word:
            for pair in merges:
                if len(syms) < 2:
                    break
                while True:
                    new = _merge_word(syms, pair)
                    if new == syms:
                        break
                    syms = new
        tokens.extend(syms)
    return tokens


def decode(tokens: list) -> str:
    return "".join(tokens)
