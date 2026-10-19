---
name: ppo-grpo-dpo-rlhf-alignment
id: ISS-117
token_budget: 800
chain_with: [lora-qlora-dora-peft-finetuning, llm-eval-harnesses-contamination-audit, web-agent-token-budget-compression]
description: "LLM post-training alignment: DPO (Direct Preference Optimization), GRPO (Group Relative Policy Optimization), PPO with GAE, and verifiable reward environments."
---
# `ppo-grpo-dpo-rlhf-alignment` (ISS-117)

## 1. Skill-Chain Routing (`O(1)` Hop)
- **Trigger**: LLM post-training alignment: DPO (Direct Preference Optimization), GRPO (Group Relative Policy Optimization), PPO with GAE, and verifiable reward environments.
- **Chain (`chain_with`)**: `lora-qlora-dora-peft-finetuning` (ISS-114) -> `llm-eval-harnesses-contamination-audit` (ISS-120) -> `web-agent-token-budget-compression` (ISS-129) (load via `agents/skill-graph.json`; max 3 skills/turn).

## 2. First-Principles Invariant
- Schulman/Rafailov KL-Constrained Policy Law: Optimize policy $\pi_\theta$ against reward $r(x, y)$ subject to a reverse-KL trust region $\mathbb{D}_{\text{KL}}(\pi_\theta \| \pi_{\text{ref}})$: either implicitly via DPO ($\mathcal{L}_{\text{DPO}} = -\log \sigma(\beta \log \frac{\pi_\theta(y_w|x)}{\pi_{\text{ref}}(y_w|x)} - \beta \log \frac{\pi_\theta(y_l|x)}{\pi_{\text{ref}}(y_l|x)})$) or online via GRPO group-normalized advantages $A_i = \frac{r_i - \text{mean}(\mathbf{r})}{\text{std}(\mathbf{r}) + \epsilon}$ with clipped importance ratio $\frac{\pi_\theta}{\pi_{\text{old}}} \in [1-\epsilon, 1+\epsilon]$.

## 3. Fast-Pass Low-Token Protocol (Web & Coding Agents)
- Compute per-token log-probabilities in `FP32` using log-softmax gather and mask prompt tokens strictly (`response_mask`).

## 4. Zero-Bug & Zero-Vulnerability Guards
1. In GRPO/RLVR (Reinforcement Learning with Verifiable Rewards), sample $G \in [8, 64]$ rollouts per prompt, verify answers via deterministic sandboxed compilers/test suites, and add length-penalty/format guards to prevent reward hacking.
2. Compute the KL penalty using the non-negative unbiased estimator $k_3 = (r - 1) - \log r$ where $r = \pi_{\text{ref}}(y|x) / \pi_\theta(y|x)$ so KL estimates never go negative.
3. Filter out zero-variance prompt groups ($\text{std}(\mathbf{r}) < 10^{-6}$, where all $G$ rollouts succeed or all fail) before gradient accumulation.
4. Use Asymmetric Clipping (`DAPO` $\epsilon_{\text{low}} = 0.2, \epsilon_{\text{high}} = 0.28$) to preserve exploration on low-probability reasoning tokens.
5. Track policy entropy, mean response length, KL divergence, and held-out pass@1 accuracy continuously.

## 5. Verification Gate
- `python3 -c 'import numpy as np; ...'`
