---
name: fortran-modern-hpc
id: ISS-013
token_budget: 800
chain_with: [svd-qr-cholesky-conditioned-linalg, rk45-bdf-symplectic-pde-integrators, roofline-ilp-simd-optimization]
description: "Modern Fortran (F2008/F2018/F2023) column-major array kernels, `implicit none`, pure/elemental routines, and OpenMP/Coarray HPC."
---
# `fortran-modern-hpc` (ISS-013)

## 1. Skill-Chain Routing (`O(1)` Hop)
- **Trigger**: Modern Fortran (F2008/F2018/F2023) column-major array kernels, `implicit none`, pure/elemental routines, and OpenMP/Coarray HPC.
- **Chain (`chain_with`)**: `svd-qr-cholesky-conditioned-linalg` (ISS-171) -> `rk45-bdf-symplectic-pde-integrators` (ISS-172) -> `roofline-ilp-simd-optimization` (ISS-199) (load via `agents/skill-graph.json`; max 3 skills/turn).

## 2. First-Principles Invariant
- Backus Contiguous Column-Major Law: Traverse multi-dimensional arrays in column-major order (innermost loop increments leftmost index `A(i, j, k)`) so cache-line spatial locality and SIMD stride-1 loads saturate memory bandwidth.

## 3. Fast-Pass Low-Token Protocol (Web & Coding Agents)
- Start every module and program with `implicit none (type, external)` and use `iso_fortran_env` kinds (`real64`, `int64`) — never bare `REAL` or `DOUBLE PRECISION`.

## 4. Zero-Bug & Zero-Vulnerability Guards
1. Declare explicit `intent(in)`, `intent(out)`, or `intent(inout)` on every dummy argument.
2. Mark mathematical kernels `pure` or `elemental` and pass contiguous assumed-shape arrays (`real(real64), contiguous, intent(in) :: A(:,:)`).
3. Guard all `allocate(A(N,M), stat=ierr, errmsg=msg)` calls and check `ierr == 0`.
4. Use `do concurrent (i = 1:n)` or `!$omp parallel do simd` for loop-carried-dependency-free parallelization.
5. Interoperate with C strictly via `use iso_c_binding` and `bind(C, name='...')`.

## 5. Verification Gate
- `gfortran -std=f2018 -O3 -march=native -Wall -Wextra -Werror -fcheck=all -ffpe-trap=invalid,zero,overflow`
