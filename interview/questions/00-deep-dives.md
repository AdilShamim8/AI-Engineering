# Deep-Dive Questions — The Ten Highest-Yield Interview Questions, Fully Worked

> Added November 29, 2026. Each question here is answered in the 14-point deep-dive format: competency, difficulty, prerequisites, first-principles intuition, a 30–90 second interview answer, a concrete example, math or implementation where relevant, common wrong answers, trade-offs, follow-ups, an exercise, scoring criteria, and references. These are the questions that decide the most interviews; the [main banks](01-theory.md) cover breadth, this file adds depth. **These are original practice questions** — no claim is made that any specific company asks them.

## How to use this file

Do not read the answers first. Each question has an **exercise** and **scoring criteria**; attempt the exercise before the answer, and score yourself honestly against the criteria — the scoring scale is defined in the [mastery system](../README.md#the-four-learning-modes): 0 cannot answer · 1 major errors · 2 basic but shallow · 3 correct with example · 4 correct with trade-off analysis. Under 3 on any of these ten means the underlying competency needs the linked curriculum note before your next mock interview.

---

## 1. How does attention work? Walk me through one attention head with actual numbers.

**Competency:** C — Deep learning & LLMs · **Difficulty:** core, asked at every level · **Prerequisites:** matrix multiplication, softmax, [101's transformer note](../../101_LLM-Literacy/01-LLM%20101/2.%20Transformer%20Architecture%20%28System%20Layer%29.md)

### First-principles intuition

Before attention, a network processed a sequence position by position, so information had to *travel* across positions to be combined. Attention removes that bottleneck in one step: every token formulates a **query** ("what am I looking for?"), advertises a **key** ("what do I contain?"), and carries a **value** ("what I contribute if you attend to me"). Each token's output is a weighted average of all values, where the weights come from how well its query matches each key — a differentiable, learned lookup table over the whole sequence.

### The 60-second interview answer

"A token's embedding x is projected by three learned matrices into query, key and value vectors. Attention scores are the dot products of the query with every key, divided by √d_k — the square root keeps the dot products from growing with dimension, which would saturate the softmax and kill gradients. Softmax normalizes the scores into weights that sum to 1, and the output is the weight-sum of the value vectors. Every token does this simultaneously — the whole thing is one batched matrix multiply, softmax(QKᵀ/√d)V. Multi-head attention runs h of these in parallel on channel slices so different heads can track different relationships — one might follow syntax, another positional adjacency — then concatenates the results. The causal mask sets future positions' scores to −∞ before the softmax so a token can only look left."

### Worked example — 2 tokens, d_k = 2, one head

Take two token embeddings after the QKV projection (numbers chosen by hand to be clean):

```
Q = [[1, 0],     K = [[1, 0],     V = [[1, 2],
     [0, 1]]          [0, 2]]          [3, 4]]
      ↑"je" wants      ↑what each      ↑what each
       position 0        token offers    token passes on

Scores = QKᵀ/√2 = [[1/√2, 0],        Token 0's query [1,0] dot
                    [0,     2/√2]]     key of token 0 = 1, key of
                                       token 1 = 0 → attends fully
                                       to itself: [1, 0]
Softmax row 0 = softmax([0.707, 0]) ≈ [0.669, 0.331]
Softmax row 1 = softmax([0, 1.414]) ≈ [0.194, 0.806]
Output row 0 = 0.669·[1,2] + 0.331·[3,4] ≈ [1.66, 2.66]
```

Verify in your head: row 0's query points exactly at token 0's key, so its weight (≈0.67) dominates but token 1 still contributes ≈33% — softmax never fully zeroes anything unless told to (that's what the −∞ mask is for).

### Common incorrect answers

- **"Attention is a lookup of similar words"** — similarity is *learned*, not lexical; the model learns what to find, which is why heads track syntax, not word overlap.
- **Omitting the 1/√d_k** — then can't explain *why* it's there (logit variance control). Interviewers specifically probe this.
- **"Softmax happens per token over values"** — it's over scores per query position, weights always sum to 1 across keys.
- **"Q, K, V come from different inputs"** — in self-attention all three project from the same sequence (they differ only in cross-attention, e.g. encoder→decoder).

### Trade-offs worth raising unprompted

- **O(n²) cost** in sequence length — the direct motivation for long-context techniques (see the [long-context note](../../101_LLM-Literacy/01-LLM%20101/README.md) and inference [KV-cache topic](01-theory.md)).
- **Multi-head vs. wide single head**: h heads cost the same FLOPs as one big head but specialize; too many heads at small d_k loses per-head expressiveness.
- **GQA/MQA** shrink K/V heads to shrink the KV cache — the memory-throughput trade interviewers love at inference-focused companies.

### Follow-up questions to expect

1. Why divide by √d_k and not d_k or d_model? (Logits scale ~√d_k under unit-variance assumptions; dividing by √d keeps them O(1).)
2. Where does positional information enter if attention itself is permutation-invariant? (Positional encodings/RoPE — position enters Q/K, never V.)
3. What breaks if you remove the causal mask? (Each position sees the future — generation becomes impossible to run incrementally.)
4. Implement it — see the lab below.

### Exercise (do before reading the scoring line)

Given Q, K, V above and a causal mask, compute the output by hand, then modify the code in the [attention lab](../../labs/attention-softmax/README.md) to verify. Then answer: what is the memory cost of storing the full score matrix for a 4,096-token sequence with 32 heads at d_k=128 in fp16?

### Scoring criteria

- **3:** correct softmax(QKᵀ/√d)V narration with the √d_k rationale and the worked example right.
- **4:** adds multi-head mechanics, the causal-mask-before-softmax order, and at least one inference consequence (KV cache size, GQA) with numbers.

### References

- "Attention Is All You Need", Vaswani et al., 2017 — §3.2 defines scaled dot-product attention and multi-head attention.
- PyTorch scaled-dot-product attention docs, pytorch.org — the production form with fused kernels.
- This repository's [transformer architecture note](../../101_LLM-Literacy/01-LLM%20101/2.%20Transformer%20Architecture%20%28System%20Layer%29.md).
