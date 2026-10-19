---
name: lora-qlora-dora-peft-finetuning
id: ISS-114
token_budget: 800
chain_with: [awq-gptq-fp8-int4-quantization, ppo-grpo-dpo-rlhf-alignment, transformer-flash-attention-math]
description: "Parameter-Efficient Fine-Tuning (LoRA, QLoRA NF4 double-quantization, DoRA magnitude-direction decomposition, rsLoRA scaling) and NEFTune/packing."
---
# `lora-qlora-dora-peft-finetuning` (ISS-114)

## 1. Skill-Chain Routing (`O(1)` Hop)
- **Trigger**: Parameter-Efficient Fine-Tuning (LoRA, QLoRA NF4 double-quantization, DoRA magnitude-direction decomposition, rsLoRA scaling) and NEFTune/packing.
- **Chain (`chain_with`)**: `awq-gptq-fp8-int4-quantization` (ISS-113) -> `ppo-grpo-dpo-rlhf-alignment` (ISS-117) -> `transformer-flash-attention-math` (ISS-104) (load via `agents/skill-graph.json`; max 3 skills/turn).

## 2. First-Principles Invariant
- Hu/Kalajdzievski Rank-Stabilized LoRA Law: Parameterize weight updates as $W' = W_0 + \frac{\alpha}{\sqrt{r}} B A$ (`rsLoRA` scaling $\alpha/\sqrt{r}$ prevents gradient collapse at higher ranks $r \ge 32$), initializing $A \sim \mathcal{N}(0, \sigma^2)$ and $B = 0$ so the fine-tuned model starts at exact step-0 equivalence ($B A = 0$) with the pretrained base model.

## 3. Fast-Pass Low-Token Protocol (Web & Coding Agents)
- Apply LoRA adapters across ALL linear projections (`q_proj, k_proj, v_proj, o_proj, gate_proj, up_proj, down_proj`), keeping base weights frozen in 4-bit `NF4` (`QLoRA`) and computing adapter gradients and optimizer states in `BF16`/`FP32`.

## 4. Zero-Bug & Zero-Vulnerability Guards
1. When adding new special tokens (`<|im_start|>`, `<|tool_call|>`), resize `embed_tokens` and `lm_head`, initialize new rows to the mean of existing embeddings, and mark `embed_tokens`/`lm_head` trainable (`modules_to_save`).
2. Verify chat-template label masking: set `labels = -100` on all system/user prompt tokens and padding tokens so loss is averaged strictly over valid assistant target tokens.
3. In sequence packing, pass document-boundary `position_ids` and block-diagonal 2D FlashAttention `cu_seqlens` so packed examples never cross-attend.
4. Verify adapter merging accuracy (`W_merged = W_0 + (alpha / sqrt(r)) * B @ A`) by asserting `max_abs_diff(unmerged_out, merged_out) < 1e-4`.
5. Monitor validation loss and gradient L2 norms every $N$ steps with `max_grad_norm = 1.0` clipping.

## 5. Verification Gate
- `python3 -c 'import numpy as np; ...'`
