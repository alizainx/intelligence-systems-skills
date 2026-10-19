---
name: glsl-hlsl-gpu-shaders
id: ISS-046
token_budget: 800
chain_with: [cuda-cpp-warp-tensor, opencl-heterogeneous-kernels, odin-data-oriented]
description: "GLSL 460 / HLSL SM 6.6 Vulkan/DX12 compute & graphics shaders, std140/std430 buffer alignment, wave intrinsics, and derivative uniformity."
---
# `glsl-hlsl-gpu-shaders` (ISS-046)

## 1. Skill-Chain Routing (`O(1)` Hop)
- **Trigger**: GLSL 460 / HLSL SM 6.6 Vulkan/DX12 compute & graphics shaders, std140/std430 buffer alignment, wave intrinsics, and derivative uniformity.
- **Chain (`chain_with`)**: `cuda-cpp-warp-tensor` (ISS-044) -> `opencl-heterogeneous-kernels` (ISS-045) -> `odin-data-oriented` (ISS-012) (load via `agents/skill-graph.json`; max 3 skills/turn).

## 2. First-Principles Invariant
- GPU Descriptor & Derivative Uniformity Law: Align UBO (`std140`) and SSBO (`std430`) structs explicitly (avoid `vec3` 16-byte padding traps by using `vec4` or scalar floats) and never call `texture()`/`dFdx()` inside non-uniform control flow.

## 3. Fast-Pass Low-Token Protocol (Web & Coding Agents)
- Replace dynamic shader branches with branchless `mix(a, b, step(edge, x))`, `clamp`, and `fma`, and use ` subgroupAdd` / `WaveActiveSum` for wave reductions.

## 4. Zero-Bug & Zero-Vulnerability Guards
1. In `std140`/`std430` layouts, never place a `vec3`/`float3` before a scalar without explicit pad fields (`vec4` or `float pad0;`).
2. Guard division, `normalize(v)`, `inversesqrt(x)`, and `pow(x, y)` against zero/negative inputs (`max(dot(v,v), 1e-8)`).
3. Use `memoryBarrierShared(); barrier();` in GLSL compute shaders (`GroupMemoryBarrierWithGroupSync()` in HLSL) between shared array writes and reads.
4. Mark non-interpolated integer varyings `flat in`/`flat out`.
5. Validate SPIR-V / DXIL bytecode offline via `glslangValidator -V` and `spirv-val`.

## 5. Verification Gate
- `glslangValidator -V shader.comp && spirv-val comp.spv`
