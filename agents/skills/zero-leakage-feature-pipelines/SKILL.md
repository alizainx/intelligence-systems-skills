---
name: zero-leakage-feature-pipelines
id: ISS-101
token_budget: 800
chain_with: [gradient-boosted-tabular-ensembles, probabilistic-calibration-conformal, python-deterministic-typing]
description: "Zero-leakage ML feature engineering, group/temporal train-val-test splitting, out-of-fold target encoding, and deterministic baseline comparison."
---
# `zero-leakage-feature-pipelines` (ISS-101)

## 1. Skill-Chain Routing (`O(1)` Hop)
- **Trigger**: Zero-leakage ML feature engineering, group/temporal train-val-test splitting, out-of-fold target encoding, and deterministic baseline comparison.
- **Chain (`chain_with`)**: `gradient-boosted-tabular-ensembles` (ISS-102) -> `probabilistic-calibration-conformal` (ISS-103) -> `python-deterministic-typing` (ISS-021) (load via `agents/skill-graph.json`; max 3 skills/turn).

## 2. First-Principles Invariant
- Zero-Information-Leakage Law: Partition `Train`, `Validation`, and `Test` splits (respecting entity `group_id` and monotonic timestamp $t_{\text{train}} < t_{\text{val}} < t_{\text{test}}$) BEFORE fitting any imputer, scaler, vocabulary, PCA, or target encoder.

## 3. Fast-Pass Low-Token Protocol (Web & Coding Agents)
- Encapsulate all preprocessing inside an immutable `Pipeline` (`fit(X_train, y_train)` -> `transform(X_val)`) and benchmark against a trivial baseline (`DummyClassifier`/`Ridge`) before adding model complexity.

## 4. Zero-Bug & Zero-Vulnerability Guards
1. Assert disjoint entity/row hashes across splits (`assert set(train_ids).isdisjoint(val_ids) and set(train_ids).isdisjoint(test_ids)`).
2. Compute target statistics and lag/rolling features using strictly past/out-of-fold windows (`shift(1).rolling(w)`) to prevent future lookahead leakage.
3. Pin RNG seeds across `random`, `numpy.random.default_rng(42)`, and framework generators for bit-reproducible cross-validation folds.
4. Check feature-target mutual information (`> 0.99` ROC-AUC on a single feature signals post-outcome proxy leakage).
5. Report stratified metrics (PR-AUC, ROC-AUC, LogLoss, MAE/RMSE) with bootstrap 95% confidence intervals.

## 5. Verification Gate
- `python3 -m pytest -q`
