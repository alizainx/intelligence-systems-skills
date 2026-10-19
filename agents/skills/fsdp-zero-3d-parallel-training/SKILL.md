---
name: fsdp-zero-3d-parallel-training
id: ISS-115
token_budget: 800
chain_with: [triton-cutlass-fused-gpu-kernels, moe-routing-load-balancing, io-uring-epoll-zero-copy-networking]
description: "Distributed GPU training across 3D Parallelism (Data/ZeRO-3/FSDP, Tensor Parallelism, Pipeline Parallelism 1F1B), Ring-Attention, and NCCL collectives."
---
# `fsdp-zero-3d-parallel-training` (ISS-115)

## 1. Skill-Chain Routing (`O(1)` Hop)
- **Trigger**: Distributed GPU training across 3D Parallelism (Data/ZeRO-3/FSDP, Tensor Parallelism, Pipeline Parallelism 1F1B), Ring-Attention, and NCCL collectives.
- **Chain (`chain_with`)**: `triton-cutlass-fused-gpu-kernels` (ISS-116) -> `moe-routing-load-balancing` (ISS-106) -> `io-uring-epoll-zero-copy-networking` (ISS-166) (load via `agents/skill-graph.json`; max 3 skills/turn).

## 2. First-Principles Invariant
- Shoeybi/Rajbhandari 3D-Parallelism Topology Law: Map Tensor Parallelism (`TP`, high-frequency `AllReduce`/`AllGather` + `ReduceScatter` per layer) strictly within NVLink/NVSwitch intra-node domains, Pipeline Parallelism (`PP`, point-to-point `Send`/`Recv` microbatches) across inter-node InfiniBand/RoCE hops, and FSDP/ZeRO Data Parallelism across remaining replica groups.

## 3. Fast-Pass Low-Token Protocol (Web & Coding Agents)
- Overlap communication with computation by prefetching step $l+1$'s `AllGather` weights asynchronously on a dedicated CUDA communication stream while computing layer $l$, and overlapping backward `ReduceScatter` gradient shards.

## 4. Zero-Bug & Zero-Vulnerability Guards
1. Enforce identical collective call ordering across all ranks inside every conditional branch to make NCCL deadlocks structurally impossible.
2. In Sequence + Tensor Parallelism (`Megatron-SP`), shard LayerNorm and Dropout activations along the sequence dimension (`T / TP`) and fuse `AllGather`/`ReduceScatter` with column/row-parallel GEMMs.
3. Use `BF16` mixed precision (or `FP8` Transformer Engine with delayed scaling) paired with `FP32` master weights and `FP32` gradient accumulation.
4. Seed dropout RNGs distinctly per `(tp_rank, pp_rank)` while keeping weight initialization seeds synchronized across data-parallel ranks.
5. Implement asynchronous distributed checkpointing (`torch.distributed.checkpoint`) and deterministic step-level loss/grad-norm parity against single-GPU execution.

## 5. Verification Gate
- `python3 -c 'import numpy as np; ...'`
