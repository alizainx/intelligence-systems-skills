---
name: vision-language-multimodal-fusion
id: ISS-108
token_budget: 800
chain_with: [transformer-flash-attention-math, pinhole-fisheye-camera-calibration]
description: "Vision-Language Models (VLMs), ViT patchify/2D-RoPE dynamic resolution, Perceiver/MLP projector alignment, and contrastive InfoNCE loss."
---
# `vision-language-multimodal-fusion` (ISS-108)

## 1. Skill-Chain Routing (`O(1)` Hop)
- **Trigger**: Vision-Language Models (VLMs), ViT patchify/2D-RoPE dynamic resolution, Perceiver/MLP projector alignment, and contrastive InfoNCE loss.
- **Chain (`chain_with`)**: `transformer-flash-attention-math` (ISS-104) -> `pinhole-fisheye-camera-calibration` (ISS-134) (load via `agents/skill-graph.json`; max 3 skills/turn).

## 2. First-Principles Invariant
- Contrastive Temperature & Dynamic-Aspect Law: Bound learnable InfoNCE log-temperature $\ln(1/\tau) \le \ln(100.0)$ (`clamp(max=4.6052)`) to prevent logit explosion, and preserve native image aspect ratios via dynamic high-resolution tiling + pixel-shuffle token compression (`4x` reduction).

## 3. Fast-Pass Low-Token Protocol (Web & Coding Agents)
- Normalize image tensors using the exact vision encoder training statistics (`mean`, `std`, RGB channel order, bicubic antialiasing) before patch projection.

## 4. Zero-Bug & Zero-Vulnerability Guards
1. In distributed contrastive training (CLIP/SigLIP), gather embeddings across all GPU ranks (`all_gather` with gradient preservation on the local shard) or use pairwise sigmoid loss (`SigLIP`) to decouple batch-size memory.
2. Apply 2D Rotary Position Embeddings (`(row_pos, col_pos)`) to visual patch tokens so variable-resolution grids extrapolate cleanly.
3. Mask instruction prompt and visual system tokens (`labels = -100`) during autoregressive SFT so cross-entropy loss is computed strictly on assistant response tokens.
4. Sanitize image decoding pipelines against decompression bombs (`Image.MAX_IMAGE_PIXELS`) and truncated EXIF headers.
5. Verify multimodal spatial grounding accuracy on bounding-box coordinate normalization (`[0, 1000]` integer bins).

## 5. Verification Gate
- `python3 -c 'import numpy as np; ...'`
