---
name: llm-eval-harnesses-contamination-audit
id: ISS-120
token_budget: 800
chain_with: [ablation-power-p-hacking-audit, ppo-grpo-dpo-rlhf-alignment, honest-evidence-verification-gate]
description: "Rigorous LLM evaluation harnesses, n-gram/minhash benchmark decontamination, `pass@k` unbiased estimator, Bradley-Terry Elo, and deterministic judge rubrics."
---
# `llm-eval-harnesses-contamination-audit` (ISS-120)

## 1. Skill-Chain Routing (`O(1)` Hop)
- **Trigger**: Rigorous LLM evaluation harnesses, n-gram/minhash benchmark decontamination, `pass@k` unbiased estimator, Bradley-Terry Elo, and deterministic judge rubrics.
- **Chain (`chain_with`)**: `ablation-power-p-hacking-audit` (ISS-190) -> `ppo-grpo-dpo-rlhf-alignment` (ISS-117) -> `honest-evidence-verification-gate` (ISS-200) (load via `agents/skill-graph.json`; max 3 skills/turn).

## 2. First-Principles Invariant
- Chen Unbiased `pass@k` & Decontamination Law: Compute code/reasoning `pass@k` from $n \ge k$ samples ($c$ passing) using the exact unbiased estimator $\text{pass@}k = 1 - \frac{\binom{n-c}{k}}{\binom{n}{k}}$ (`1.0 - np.prod(1.0 - k / np.arange(n - c + 1, n + 1))`), never naive $1 - (1 - c/n)^k$.

## 3. Fast-Pass Low-Token Protocol (Web & Coding Agents)
- Audit training corpora against all evaluation benchmarks using 13-gram exact match + MinHash LSH semantic similarity before claiming generalization.

## 4. Zero-Bug & Zero-Vulnerability Guards
1. Execute model-generated code evaluations inside network-isolated, time-bounded (`timeout 5s`), memory-capped sandboxes against hidden adversarial test suites.
2. Eliminate position, length, and self-preference biases in pairwise LLM-as-a-Judge evaluations by running both `(A, B)` and `(B, A)` permutations and requiring both to agree.
3. Report paired bootstrap or McNemar significance tests ($p$-values and 95% CIs) across shared prompt sets.
4. Log exact prompt templates, stop sequences, tokenizer versions, quantization formats, and sampling parameters (`temperature`, `top_p`, `seed`).
5. Never tune hyperparameters or prompt templates on the final benchmark test split.

## 5. Verification Gate
- `python3 -c 'import numpy as np; ...'`
