---
name: awq-gptq-fp8-int4-quantization
id: ISS-113
token_budget: 800
chain_with: [triton-cutlass-fused-gpu-kernels, paged-attention-kv-cache-engine, lora-qlora-dora-peft-finetuning]
description: "LLM weight & activation quantization (FP8 E4M3, INT8 SmoothQuant, INT4 AWQ/GPTQ group-wise asymmetric/symmetric), calibration, and Marlin dequant GEMM."
---
# `awq-gptq-fp8-int4-quantization` (ISS-113)

## 1. Skill-Chain Routing (`O(1)` Hop)
- **Trigger**: LLM weight & activation quantization (FP8 E4M3, INT8 SmoothQuant, INT4 AWQ/GPTQ group-wise asymmetric/symmetric), calibration, and Marlin dequant GEMM.
- **Chain (`chain_with`)**: `triton-cutlass-fused-gpu-kernels` (ISS-116) -> `paged-attention-kv-cache-engine` (ISS-111) -> `lora-qlora-dora-peft-finetuning` (ISS-114) (load via `agents/skill-graph.json`; max 3 skills/turn).

## 2. First-Principles Invariant
- Lin/Frantar Salient-Channel Preservation Law: Because `< 1%` of activation channels exhibit large outlier magnitudes that dominate quantization error, scale salient weight channels by per-channel activation magnitudes ($s_j = (\bar{|X_j|})^\alpha$, `AWQ`) or compensate quantization residuals via inverse Hessian updates (`GPTQ`: $\delta_F = -\frac{w_q - quant(w_q)}{[H^{-1}]_{qq}} H_{:, q}^{-1}$) using `group_size = 128`.

## 3. Fast-Pass Low-Token Protocol (Web & Coding Agents)
- Keep embedding layers, final `lm_head`, RMSNorm weights, and MoE router gates in `BF16`/`FP16` while quantizing linear projection blocks (`q, k, v, o, gate, up, down`).

## 4. Zero-Bug & Zero-Vulnerability Guards
1. Check for zero-range constant tensors (`w_max == w_min`): set `scale = 1.0` and `zero_point = 0` so division by `(w_max - w_min)` never produces `NaN` or `Inf`.
2. Clamp quantized integers strictly to $[q_{\min}, q_{\max}]$ (`[-128, 127]` for signed INT8, `[0, 15]` or `[-8, 7]` for INT4) after `round(x / scale) + zp`.
3. Pack 8 `INT4` weights into a single `uint32` word with Tensor-Core-interleaved bit ordering (`Marlin` / `LUT` layout) for single-instruction lop3 register unpacking.
4. Calibrate activation/Hessian statistics on `128-512` diverse, domain-representative sequences without any test-set contamination.
5. Gate quantized checkpoints on WikiText-2 / domain perplexity degradation (`Delta PPL < 0.15` for INT4, `< 0.03` for FP8/INT8) and KL-divergence bounds.

## 5. Verification Gate
- `python3 -c 'import numpy as np; ...'`
