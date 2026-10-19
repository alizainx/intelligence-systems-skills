---
name: svd-qr-cholesky-conditioned-linalg
id: ISS-171
token_budget: 800
chain_with: [kkt-admm-interior-point-optimization, rk45-bdf-symplectic-pde-integrators, fortran-modern-hpc]
description: "Numerical linear algebra: condition number $\kappa(A)$ auditing, Cholesky/QR/SVD factorizations, Kahan/pairwise summation, and preconditioned Krylov solvers."
---
# `svd-qr-cholesky-conditioned-linalg` (ISS-171)

## 1. Skill-Chain Routing (`O(1)` Hop)
- **Trigger**: Numerical linear algebra: condition number $\kappa(A)$ auditing, Cholesky/QR/SVD factorizations, Kahan/pairwise summation, and preconditioned Krylov solvers.
- **Chain (`chain_with`)**: `kkt-admm-interior-point-optimization` (ISS-173) -> `rk45-bdf-symplectic-pde-integrators` (ISS-172) -> `fortran-modern-hpc` (ISS-013) (load via `agents/skill-graph.json`; max 3 skills/turn).

## 2. First-Principles Invariant
- Higham Conditioning & Factorization Law: Never invert a matrix explicitly (`inv(A) @ b` doubles floating-point roundoff and costs $3\times$ FLOPs) and never form normal equations $A^T A x = A^T b$ directly (which squares the condition number $\kappa(A^T A) = \kappa(A)^2$, losing half the significant digits); solve SPD systems via Cholesky ($A = L L^T$), general square systems via partially pivoted LU ($P A = L U$), least-squares via Householder QR ($A P = Q R$), and rank-deficient/ill-conditioned systems via truncated SVD ($\sigma_i > \epsilon_{\text{mach}} \max(m,n) \sigma_1$).

## 3. Fast-Pass Low-Token Protocol (Web & Coding Agents)
- Verify backward stability after every linear solve by checking the relative backward residual $\frac{\|A \hat{x} - b\|_2}{\|A\|_F \|\hat{x}\|_2 + \|b\|_2} \le c \cdot u$ ($u \approx 1.11 \times 10^{-16}$ in FP64).

## 4. Zero-Bug & Zero-Vulnerability Guards
1. Estimate $\kappa_1(A)$ (`scipy.linalg.lapack.dgecon` / `np.linalg.cond`) before solving: if $\kappa(A) > u^{-1} \approx 10^{15}$, flag numerical singularity or apply Tikhonov regularization $(A^T A + \lambda I)x = A^T b$ via augmented QR $\begin{bmatrix} A \\ \sqrt{\lambda} I \end{bmatrix} x \approx \begin{bmatrix} b \\ 0 \end{bmatrix}$.
2. Eliminate catastrophic cancellation in quadratic/variance/norm formulas (use $x_1 = \frac{-b - \text{sign}(b)\sqrt{b^2 - 4ac}}{2a}, x_2 = \frac{c}{a x_1}$; Welford's one-pass variance; `np.hypot(a, b)` for $\sqrt{a^2 + b^2}$; `log1p(x)` and `expm1(x)` near $x = 0$).
3. Use Kahan compensated summation or pairwise summation when accumulating $> 10^5$ floating-point numbers.
4. Precondition large sparse SPD systems (`CG`) with Incomplete Cholesky (`IC(0)`) or Algebraic Multigrid (`AMG`), and non-symmetric systems (`GMRES`) with ILU.
5. Assert zero `NaN`/`Inf` entries and verify residual norms on every output vector.

## 5. Verification Gate
- `python3 -c 'import numpy as np; ...'`
