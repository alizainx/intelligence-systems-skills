---
name: gradient-boosted-tabular-ensembles
id: ISS-102
token_budget: 800
chain_with: [zero-leakage-feature-pipelines, probabilistic-calibration-conformal, ablation-power-p-hacking-audit]
description: "Gradient Boosted Decision Trees (XGBoost/LightGBM/CatBoost), monotonic/interaction constraints, Optuna purged CV tuning, and SHAP attribution."
---
# `gradient-boosted-tabular-ensembles` (ISS-102)

## 1. Skill-Chain Routing (`O(1)` Hop)
- **Trigger**: Gradient Boosted Decision Trees (XGBoost/LightGBM/CatBoost), monotonic/interaction constraints, Optuna purged CV tuning, and SHAP attribution.
- **Chain (`chain_with`)**: `zero-leakage-feature-pipelines` (ISS-101) -> `probabilistic-calibration-conformal` (ISS-103) -> `ablation-power-p-hacking-audit` (ISS-190) (load via `agents/skill-graph.json`; max 3 skills/turn).

## 2. First-Principles Invariant
- Friedman Additive-Boosting & Early-Stopping Law: Regularize additive tree ensembles ($F_M(x) = \sum_{m=1}^M \eta h_m(x)$) via shrinkage learning rate $\eta \in [0.01, 0.1]$, `colsample_bytree`, $L_1/L_2$ leaf penalties (`reg_alpha`, `reg_lambda`), and out-of-fold early stopping.

## 3. Fast-Pass Low-Token Protocol (Web & Coding Agents)
- Enforce domain monotonicity (`monotone_constraints`) on physical/financial features so tree splits never invert known monotone causal relationships in sparse regions.

## 4. Zero-Bug & Zero-Vulnerability Guards
1. Pass validation sets strictly for `early_stopping_rounds` and evaluate final generalization on an untouched holdout test set.
2. Handle high-cardinality categoricals via ordered target statistics (CatBoost) or smoothed out-of-fold encoding — never naive label-encoding without native categorical split support.
3. Use GroupKFold or Purged/Embargoed TimeSeriesSplit during hyperparameter optimization (`Optuna`) to prevent overfitting validation folds.
4. Verify feature attributions using exact TreeSHAP additivity (`sum(shap_values) + expected_value == raw_margin_pred`).
5. Export models with explicit feature-name and dtype schemas that reject column-order permutations at inference time.

## 5. Verification Gate
- `python3 -m pytest -q`
