---
name: julia-multiple-dispatch-llvm
id: ISS-041
token_budget: 800
chain_with: [fortran-modern-hpc, svd-qr-cholesky-conditioned-linalg, cuda-cpp-warp-tensor]
description: "Julia type-stable multiple dispatch (`@code_warntype`), column-major `@views`/`@inbounds`/`@simd` kernels, and zero-allocation StaticArrays."
---
# `julia-multiple-dispatch-llvm` (ISS-041)

## 1. Skill-Chain Routing (`O(1)` Hop)
- **Trigger**: Julia type-stable multiple dispatch (`@code_warntype`), column-major `@views`/`@inbounds`/`@simd` kernels, and zero-allocation StaticArrays.
- **Chain (`chain_with`)**: `fortran-modern-hpc` (ISS-013) -> `svd-qr-cholesky-conditioned-linalg` (ISS-171) -> `cuda-cpp-warp-tensor` (ISS-044) (load via `agents/skill-graph.json`; max 3 skills/turn).

## 2. First-Principles Invariant
- Bezanson Type-Stability Law: Every function's return type must depend exclusively on the types (never runtime values) of its arguments (`Test.@inferred fn(args...)`) with zero `Any` or red `Union` boxes in `@code_warntype`.

## 3. Fast-Pass Low-Token Protocol (Web & Coding Agents)
- Traverse arrays in column-major order, slice with `@views` to avoid heap copies, and use `SVector`/`SMatrix` (`StaticArrays.jl`) for small fixed-dimension vectors (`<= 100` elements).

## 4. Zero-Bug & Zero-Vulnerability Guards
1. Never reference untyped non-`const` globals inside functions; pass parameters explicitly or declare `const`.
2. Make all struct fields concretely typed or parameterized (`struct State{T<:AbstractFloat} x::T end` — never bare `x::Real` or `x::AbstractArray`).
3. Guard `@inbounds` loops with an explicit `axes(A) == axes(B) || throw(DimensionMismatch(...))` pre-check.
4. Pre-allocate output buffers and mutate in-place (`mul!(Y, A, X)`) using bang `!` conventions so inner loops show `0 bytes allocated` (`@allocated`).
5. Fuse elementwise broadcast expressions (`@. y = a * x + b`) into a single loop pass.

## 5. Verification Gate
- `julia --check-bounds=yes -e 'using Test; @inferred ...'`
