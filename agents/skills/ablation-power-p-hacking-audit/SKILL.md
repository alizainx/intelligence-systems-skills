---
name: ablation-power-p-hacking-audit
id: ISS-190
token_budget: 800
chain_with: [mcmc-variational-bayesian-inference, llm-eval-harnesses-contamination-audit, zero-leakage-feature-pipelines]
description: "Experimental design & statistical rigor: statistical power analysis, multiple-hypothesis FWER/FDR correction (Holm-Bonferroni / Benjamini-Hochberg), Simpson's Paradox, and ablations."
---
# `ablation-power-p-hacking-audit` (ISS-190)

## 1. Skill-Chain Routing (`O(1)` Hop)
- **Trigger**: Experimental design & statistical rigor: statistical power analysis, multiple-hypothesis FWER/FDR correction (Holm-Bonferroni / Benjamini-Hochberg), Simpson's Paradox, and ablations.
- **Chain (`chain_with`)**: `mcmc-variational-bayesian-inference` (ISS-174) -> `llm-eval-harnesses-contamination-audit` (ISS-120) -> `zero-leakage-feature-pipelines` (ISS-101) (load via `agents/skill-graph.json`; max 3 skills/turn).

## 2. First-Principles Invariant
- Ioannidis Anti-p-Hacking & Ablation-Isolation Law: Lock the primary evaluation metric, sample size $N$ (sized for statistical power $1 - \beta \ge 0.80$ at effect size $d$ and $\alpha = 0.05$), and test split BEFORE running experiments; when testing $m > 1$ hypotheses or metrics, control Family-Wise Error Rate (`Holm-Bonferroni`) or False Discovery Rate (`Benjamini-Hochberg`), and report effect sizes with 95% confidence intervals rather than bare $p < 0.05$ claims.

## 3. Fast-Pass Low-Token Protocol (Web & Coding Agents)
- In engineering and ML ablations, hold total compute budget (FLOPs, parameter count, training tokens, hyperparameter tuning trials) strictly constant between baseline and proposed method so gains cannot come from unequal tuning.

## 4. Zero-Bug & Zero-Vulnerability Guards
1. Check for Simpson's Paradox and confounding variables by reporting disaggregated metrics across key strata (size, difficulty, latency tier, subgroup) alongside the global aggregate.
2. Use paired non-parametric tests (Wilcoxon signed-rank, permutation test, or paired bootstrap) when comparing two algorithms across the same benchmark instances.
3. Run multi-seed evaluations ($K \ge 5$ random seeds) and report `mean +- std` (or `median [IQR]` under heavy-tailed outliers).
4. Include both Leave-One-Out (removing one component at a time from the full system) and Add-One-In (adding one component at a time to the minimal baseline) rows in ablation tables.
5. Publish negative results and failure modes transparently alongside positive metrics.

## 5. Verification Gate
- `python3 -c 'import math, numpy as np; ...'`
