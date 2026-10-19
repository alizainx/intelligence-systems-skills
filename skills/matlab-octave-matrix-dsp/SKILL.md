---
name: matlab-octave-matrix-dsp
id: ISS-043
token_budget: 700
chain_with: [fortran-modern-hpc, fir-iir-fft-kalman-dsp-pipelines, pid-cascade-antiwindup-loops]
description: "MATLAB / GNU Octave column-major vectorization, `arguments` validation blocks, `bsxfun`/implicit expansion, and conditioned matrix solvers."
---
# `matlab-octave-matrix-dsp` (ISS-043)

## 1. First-Principles Invariant
- Moler Matrix-Conditioning & Backslash Law: Solve $Ax = b$ via `x = A \ b` (`mldivide` LU/QR/Cholesky dispatch) after checking `rcond(A) > eps` — never compute `inv(A) * b`.

## 2. Fast-Pass Low-Token Protocol (Web & Coding Agents)
- Pre-allocate output arrays (`zeros(M, N, 'double')`), traverse column-major (rows in inner loop, columns in outer loop), and declare `arguments ... end` validation blocks.

## 3. Zero-Bug & Zero-Vulnerability Guards
1. Use elementwise operators (`.*`, `./`, `.^`) and short-circuit scalar logicals (`&&`, `||`) vs array logicals (`&`, `|`) accurately.
2. Avoid `eval`, `feval` on strings, `clear all` inside functions, and `global` variables; pass state structs explicitly.
3. Use `'` (`ctranspose`, Hermitian conjugate) vs `.'` (`transpose`, non-conjugate) intentionally on complex signal arrays.
4. Design high-order IIR filters in second-order sections (`[z,p,k] = butter(...); sos = zp2sos(z,p,k); sosfilt(sos, x)`) to prevent coefficient quantization instability.
5. Verify Octave/MATLAB cross-compatibility with `octave-cli --norc --quiet --eval`.

## 4. Verification Gate
- `octave-cli --norc --quiet --eval`
