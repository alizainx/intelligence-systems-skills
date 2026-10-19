---
name: opencl-heterogeneous-kernels
id: ISS-045
token_budget: 800
chain_with: [cuda-cpp-warp-tensor, glsl-hlsl-gpu-shaders, roofline-ilp-simd-optimization]
description: "OpenCL C / SYCL heterogeneous compute, work-group local memory barriers, vector load/store (`vload4`/`vstore4`), and event DAG synchronization."
---
# `opencl-heterogeneous-kernels` (ISS-045)

## 1. Skill-Chain Routing (`O(1)` Hop)
- **Trigger**: OpenCL C / SYCL heterogeneous compute, work-group local memory barriers, vector load/store (`vload4`/`vstore4`), and event DAG synchronization.
- **Chain (`chain_with`)**: `cuda-cpp-warp-tensor` (ISS-044) -> `glsl-hlsl-gpu-shaders` (ISS-046) -> `roofline-ilp-simd-optimization` (ISS-199) (load via `agents/skill-graph.json`; max 3 skills/turn).

## 2. First-Principles Invariant
- Khronos Work-Group Barrier Uniformity Law: Every work-item in a work-group must execute identical `barrier(CLK_LOCAL_MEM_FENCE)` calls inside uniform control flow (`get_local_id(0)` must never branch around a barrier).

## 3. Fast-Pass Low-Token Protocol (Web & Coding Agents)
- Separate global bounds checking (`if (gid < N)`) from uniform tile-loading + `barrier()` phases so edge work-groups never deadlock.

## 4. Zero-Bug & Zero-Vulnerability Guards
1. Check `cl_int err == CL_SUCCESS` on every host API call (`clCreateBuffer`, `clBuildProgram`, `clEnqueueNDRangeKernel`) and dump `clGetProgramBuildInfo(..., CL_PROGRAM_BUILD_LOG)` on build failure.
2. Annotate non-overlapping kernel pointer parameters with `restrict` (`__global const float * restrict in`) to enable vector load reordering.
3. Choose local work-group sizes (`local_work_size`) as multiples of device preferred warp/wavefront width (`32` or `64`).
4. Release all `cl_mem`, `cl_kernel`, `cl_program`, `cl_command_queue`, and `cl_context` handles deterministically.
5. Use `cl_event` dependency lists for out-of-order queue execution instead of blocking `clFinish` between every kernel.

## 5. Verification Gate
- `clang -x cl -cl-std=CL2.0 -Wall -Wextra -Werror -fsyntax-only`
