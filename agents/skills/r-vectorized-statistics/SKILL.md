---
name: r-vectorized-statistics
id: ISS-042
token_budget: 800
chain_with: [mcmc-variational-bayesian-inference, ablation-power-p-hacking-audit, python-deterministic-typing]
description: "R vectorized array/matrix computing, `data.table` reference semantics, `vapply` type-safe iteration, and numerical statistical hygiene."
---
# `r-vectorized-statistics` (ISS-042)

## 1. Skill-Chain Routing (`O(1)` Hop)
- **Trigger**: R vectorized array/matrix computing, `data.table` reference semantics, `vapply` type-safe iteration, and numerical statistical hygiene.
- **Chain (`chain_with`)**: `mcmc-variational-bayesian-inference` (ISS-174) -> `ablation-power-p-hacking-audit` (ISS-190) -> `python-deterministic-typing` (ISS-021) (load via `agents/skill-graph.json`; max 3 skills/turn).

## 2. First-Principles Invariant
- Chambers Vectorized & Type-Stable Law: Pre-allocate vectors (`numeric(n)`, `vector('list', n)`) and use vectorized BLAS/C primitives (`rowSums`, `crossprod`, `data.table` `:=`) — never grow vectors inside `for` loops (`x <- c(x, val)` `O(N^2)` copy).

## 3. Fast-Pass Low-Token Protocol (Web & Coding Agents)
- Enforce return-type contracts with `vapply(X, FUN, FUN.VALUE = numeric(1))` instead of type-unstable `sapply()`.

## 4. Zero-Bug & Zero-Vulnerability Guards
1. Always pass `drop = FALSE` when indexing matrices/data.frames (`mat[idx, , drop = FALSE]`) to prevent silent dimension collapse to vectors.
2. Use `seq_len(n)` or `seq_along(x)` instead of `1:length(x)` (which evaluates to `c(1, 0)` when `length(x) == 0`).
3. Use `isTRUE(x)` / `identical(x, y)` in `if (...)` conditions and explicitly specify `na.rm = TRUE/FALSE`.
4. Solve linear systems via `qr.solve(A, b)` or `chol2inv(chol(A))` — never `solve(t(X) %*% X) %*% t(X) %*% y`.
5. Manage external state/RNG restoration via `on.exit(..., add = TRUE)`.

## 5. Verification Gate
- `Rscript --vanilla -e 'stopifnot(...)'`
