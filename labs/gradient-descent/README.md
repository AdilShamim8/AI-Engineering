# Lab 10 — Gradient Descent From Scratch: Watch a Model Learn

> Part of [the interview coding labs](../../labs/README.md) · Competency B · 45–60 minutes · CPU only · standard library (math + a tiny hand-rolled linear-regression task; no numpy needed). Pairs with the [ML fundamentals topics](../../interview/questions/01-theory.md) and [deep-dive 6](../../interview/questions/00-deep-dives.md)'s metrics.

## Learning objectives

1. Implement gradient descent **by hand** on the oldest task in ML: fit `y = w·x + b` to data — and watch loss fall monotonically.
2. Feel every knob an interviewer asks about: learning rate (divergence, slowness), convergence criteria, initialization.
3. Derive the gradient on paper and match it in code — the "explain backprop's ancestor" question.

## Prerequisites

Derivatives (d/dx x² = 2x), sums, and comfort with small loops. No ML background needed — this lab *is* the background.

## Problem statement

You have 20 (x, y) points generated from a hidden line plus noise (deterministic, pinned in the fixture). Implement:

1. `loss(w, b, points) -> float` — mean squared error.
2. `gradients(w, b, points) -> (dw, db)` — the partial derivatives of MSE: `dw = (2/n)·Σ(wx_i+b−y_i)·x_i`, `db = (2/n)·Σ(wx_i+b−y_i)`. **Derive these on paper first** — the tests verify them against numerical differentiation, so a sign error fails loudly.
3. `train(points, lr, epochs) -> (w, b, history)` — the loop: compute gradients, step against them, record loss each epoch.
4. `converged(history, tol) -> bool` — True when the last loss improvement is below `tol` (the stopping-criterion question in interviews: "when do you stop?").

## Deterministic fixtures

Points are generated with a fixed formula (no randomness): x = 0, 1, …, 19; y = 2x + 5 + (i % 7 − 3) · 0.1 — so the *generator's* line is `w=2, b=5`, and the noise is small, pinned, and hand-checkable. Two verified facts about this fixture that the tests encode:

- **The stability boundary is real and computable:** for this data, gradient descent diverges unless `lr < 2/λmax(H) = 0.0080` (H = the MSE Hessian scaled by 2/n). The tests run one rate just below the boundary (0.007, monotone descent) and one just above it (0.0081, divergence) — the boundary is measured, not folklore.
- **The dataset's optimum is NOT the generator's parameters:** the least-squares solution is `w=2.0079, b=4.9100` (verified independently via the normal equations) — the pinned noise shifts `b` off 5.0 by −0.09. GD with `lr=0.007` for 20,000 epochs reaches that optimum to 4+ decimal places. This is the lab's second lesson: noisy data's best fit is the fit to the noise you have, not the line you came from.

## Failure scenarios (graded)

- **Divergence:** `lr=0.3` on this data explodes — the loss history must be monotonically *increasing* and reach >1e6; `lr=0.0081` (just past the computed boundary 0.0080) diverges too, just slower — the tests assert both blow-ups.
- **Sign error:** gradient tests compare against central-difference numerical derivatives `(f(x+h)−f(x−h))/2h` — the classic silent bug in interviews is caught mechanically here.
- **Stopping never triggers:** `converged` with a tolerance larger than the remaining improvement must return True; with a tiny tolerance after few epochs, False.
- **Learning-rate × epochs interaction:** with `lr=0.001`, 50 epochs must NOT converge (too slow) — proving you can *predict* the speed/step trade-off, not just observe it.

## Evaluation metrics

Parameter recovery (|w−2|, |b−5| ≤ 0.05), monotone-decreasing loss under the stable rate, verified-blow-up under the unstable rate, gradient correctness to 1e-6 vs. numerical.

## Reproduction commands

```bash
python3 labs/run_tests.py gradient-descent
```

## Expected learner deliverables

Working `starter.py`; a paper derivation of dw/db (photograph or write it in your notes); a one-paragraph answer to: *"Your loss curve is flat at epoch 40 but the model is wrong — name the two causes and the diagnostic for each."* (Answers: learning rate too small — check gradient magnitude; or a local plateau/zero gradient — check gradient norm. In *this* convex task only the first exists — say why.)

## Interview connection

- "Derive gradient descent for linear regression" — you have done it, including the 2/n and both partials.
- "What happens if the learning rate is too high/too low?" — you have watched both, with numbers.
- "How does this relate to backprop?" — backprop is chain-rule'd gradients fed to *this exact* update rule; say that sentence.
- "Why mean *squared* error — why is the square there?" — differentiable everywhere, penalizes outliers super-linearly, and (the deep answer) for Gaussian noise it's the maximum-likelihood estimator.

## Troubleshooting

- **Loss goes up:** check the update sign — you step *against* the gradient (`w -= lr * dw`), not with it.
- **Gradient tests fail but derivation looks right:** ensure you use MSE (2/n factor) not SSE; the numerical check uses the same `loss` you wrote, so a 1/n vs 2/n mismatch shows as exactly 2× off.
- **Convergence never flags:** your `converged` compares history[-1] to history[-2] — the tolerance needs to relate to that delta, not to the absolute loss.

## Reference solution & tests

[solution.py](solution.py) · [tests.py](tests.py) — 8 tests, all passing against the reference.

## Provenance

Original exercise and fixture (December 2026). Gradient descent is textbook material (any ML text; see the repo's 102 fine-tuning notes); the divergence fixture and numerical-derivative verification are original to this lab.
