---
name: particle-filter-mcl-localization
id: ISS-144
token_budget: 800
chain_with: [semantic-occupancy-grid-mapping, ekf-ukf-esekf-imu-preintegration, pointcloud-voxel-icp-ndt-registration]
description: "Monte Carlo Localization (AMCL / KLD-sampling Particle Filter), log-weight numerical stability, Low-Variance Resampling, and kidnapped-robot recovery."
---
# `particle-filter-mcl-localization` (ISS-144)

## 1. Skill-Chain Routing (`O(1)` Hop)
- **Trigger**: Monte Carlo Localization (AMCL / KLD-sampling Particle Filter), log-weight numerical stability, Low-Variance Resampling, and kidnapped-robot recovery.
- **Chain (`chain_with`)**: `semantic-occupancy-grid-mapping` (ISS-139) -> `ekf-ukf-esekf-imu-preintegration` (ISS-142) -> `pointcloud-voxel-icp-ndt-registration` (ISS-136) (load via `agents/skill-graph.json`; max 3 skills/turn).

## 2. First-Principles Invariant
- Log-Sum-Exp & Effective-Sample-Size Resampling Law: Accumulate particle measurement likelihoods strictly in log space ($\ell_i \leftarrow \ell_i + \log p(z_t | x_t^{(i)}, m)$), normalize via the Log-Sum-Exp trick ($w_i = \exp(\ell_i - \max_j \ell_j) / \sum_k \exp(\ell_k - \max_j \ell_j)$) to prevent floating-point underflow, and resample ONLY when the Effective Sample Size $N_{\text{eff}} = \frac{1}{\sum_{i=1}^N w_i^2} < 0.5 N$.

## 3. Fast-Pass Low-Token Protocol (Web & Coding Agents)
- Execute $O(N)$ Systematic (Low-Variance) Resampling using a single random draw $r \sim \mathcal{U}(0, N^{-1})$ so uniform-weight particle sets experience zero resampling variance.

## 4. Zero-Bug & Zero-Vulnerability Guards
1. Evaluate beam/likelihood-field sensor models using precomputed Euclidean Distance Transforms (`EDT` lookup tables of the occupancy map) with a mixture model ($w_{\text{hit}} p_{\text{hit}} + w_{\text{rand}} p_{\text{rand}} + w_{\text{max}} p_{\text{max}}$) so unmapped dynamic obstacles do not zero out valid particles.
2. Adapt particle count $N \in [N_{\min}, N_{\max}]$ dynamically via Fox's KLD-Sampling based on the number of occupied spatial-angular histogram bins $k$.
3. Implement Augmented-MCL kidnapped-robot recovery by tracking short-term ($w_{\text{fast}}$) vs long-term ($w_{\text{slow}}$) exponential moving averages of measurement likelihood and injecting uniform/feature-seeded particles when $\max(0, 1 - w_{\text{fast}} / w_{\text{slow}}) > 0$.
4. Compute circular mean and covariance for heading $\theta$ using $\text{atan2}(\sum w_i \sin\theta_i, \sum w_i \cos\theta_i)$.
5. Publish a localization covariance/convergence flag so motion planners slow down or halt if particle spread becomes multimodal or exceeds safety bounds.

## 5. Verification Gate
- `python3 -c 'import numpy as np; ...'`
