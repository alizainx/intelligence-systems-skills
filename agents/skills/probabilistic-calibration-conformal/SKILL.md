---
name: probabilistic-calibration-conformal
id: ISS-103
token_budget: 800
chain_with: [zero-leakage-feature-pipelines, mcmc-variational-bayesian-inference]
description: "Probabilistic model calibration (Platt scaling, Isotonic regression, Temperature scaling), Expected Calibration Error (ECE), Brier score, and Conformal Prediction."
---
# `probabilistic-calibration-conformal` (ISS-103)

## 1. Skill-Chain Routing (`O(1)` Hop)
- **Trigger**: Probabilistic model calibration (Platt scaling, Isotonic regression, Temperature scaling), Expected Calibration Error (ECE), Brier score, and Conformal Prediction.
- **Chain (`chain_with`)**: `zero-leakage-feature-pipelines` (ISS-101) -> `mcmc-variational-bayesian-inference` (ISS-174) (load via `agents/skill-graph.json`; max 3 skills/turn).

## 2. First-Principles Invariant
- Vovk Split-Conformal Coverage Law: Given an exchangeable calibration set $\{(X_i, Y_i)\}_{i=1}^n$ and non-conformity score $s(x, y)$, setting threshold $\hat{q} = \text{Quantile}_{\lceil(n+1)(1-\alpha)\rceil / n}(\{s_i\})$ guarantees finite-sample marginal coverage $P(Y_{\text{test}} \in \hat{C}(X_{\text{test}})) \ge 1 - \alpha$ regardless of the underlying model.

## 3. Fast-Pass Low-Token Protocol (Web & Coding Agents)
- Fit temperature scaling ($p_i = \text{softmax}(z_i / T)$) or isotonic calibrators strictly on a held-out calibration split — never on the training set.

## 4. Zero-Bug & Zero-Vulnerability Guards
1. Decompose predictions using the Proper Scoring Rule Brier Score ($\text{BS} = \frac{1}{N}\sum (p_i - y_i)^2$) and Expected Calibration Error ($\text{ECE}$).
2. Verify that temperature scaling ($T > 0$) preserves top-1 classification accuracy (`argmax(z / T) == argmax(z)`) while reducing negative log-likelihood (NLL).
3. Select decision thresholds via cost-matrix expected utility ($\tau^* = \arg\min_\tau \mathbb{E}[C(\hat{y}(\tau), y)]$) rather than hardcoding `0.5`.
4. Detect Out-of-Distribution (OOD) inputs via Mahalanobis feature distance, Energy scores ($-T \log \sum_c e^{z_c/T}$), or conformal prediction set size $|\hat{C}(x)|$.
5. Assert empirical coverage $|\text{coverage} - (1-\alpha)| \le \epsilon_n$ on held-out test splits.

## 5. Verification Gate
- `python3 -m pytest -q`
