---
name: mcmc-variational-bayesian-inference
id: ISS-174
token_budget: 800
chain_with: [probabilistic-calibration-conformal, r-vectorized-statistics, ablation-power-p-hacking-audit]
description: "Bayesian inference & probabilistic programming: HMC/NUTS MCMC, Variational Inference (ELBO), Gelman-Rubin $\hat{R}$ / ESS diagnostics, and Posterior Predictive Checks."
---
# `mcmc-variational-bayesian-inference` (ISS-174)

## 1. Skill-Chain Routing (`O(1)` Hop)
- **Trigger**: Bayesian inference & probabilistic programming: HMC/NUTS MCMC, Variational Inference (ELBO), Gelman-Rubin $\hat{R}$ / ESS diagnostics, and Posterior Predictive Checks.
- **Chain (`chain_with`)**: `probabilistic-calibration-conformal` (ISS-103) -> `r-vectorized-statistics` (ISS-042) -> `ablation-power-p-hacking-audit` (ISS-190) (load via `agents/skill-graph.json`; max 3 skills/turn).

## 2. First-Principles Invariant
- Gelman/Betancourt Non-Centered & Convergence Law: Evaluate all log-priors and log-likelihoods strictly in log space ($\log p(\theta | y) \propto \log p(y | \theta) + \log p(\theta)$), reparameterize hierarchical funnel geometries into Non-Centered Parameterizations ($z_i \sim \mathcal{N}(0, 1),\; \theta_i = \mu + \tau \cdot z_i$) to eliminate Neal's Funnel divergences, and accept MCMC posterior draws ONLY when split-$\hat{R} < 1.01$, Bulk/Tail $\text{ESS} > 400$, and `divergences == 0`.

## 3. Fast-Pass Low-Token Protocol (Web & Coding Agents)
- Transform constrained support parameters ($\sigma \in (0, \infty) \to \eta = \log \sigma$; $p \in (0, 1) \to \eta = \text{logit}(p)$) to unconstrained $\mathbb{R}^d$ and include the log-absolute Jacobian determinant $\log |\det J_{\text{transform}}|$ in the target log-density.

## 4. Zero-Bug & Zero-Vulnerability Guards
1. Run at least `4` independent Markov chains initialized from dispersed starting points to detect multimodality and non-ergodicity.
2. In Variational Inference (`ADVI`/`SVI`), use the reparameterization trick ($\theta = \mu + L \epsilon,\; \epsilon \sim \mathcal{N}(0, I)$) for low-variance ELBO gradients and warn that mean-field VI underestimates posterior marginal variance.
3. Perform Prior Predictive Checks (verifying priors generate physically plausible data orders of magnitude) and Posterior Predictive Checks ($p(y_{\text{rep}} | y)$).
4. Compare competing Bayesian models via Pareto-Smoothed Importance Sampling Leave-One-Out Cross-Validation (`PSIS-LOO`, checking Pareto shape diagnostic $\hat{k} < 0.7$).
5. Report posterior medians and 90%/95% Highest Density Intervals (`HDI`), never bare point estimates.

## 5. Verification Gate
- `python3 -c 'import numpy as np; ...'`
