---
name: structured-grammar-constrained-decoding
id: ISS-119
token_budget: 800
chain_with: [lexer-pratt-lr-glr-parsers, paged-attention-kv-cache-engine, web-agent-token-budget-compression]
description: "FSM/PDA grammar-constrained token decoding (JSON Schema / CFG / Regex), vocabulary bitmask compilation, and zero-syntax-error tool calls."
---
# `structured-grammar-constrained-decoding` (ISS-119)

## 1. Skill-Chain Routing (`O(1)` Hop)
- **Trigger**: FSM/PDA grammar-constrained token decoding (JSON Schema / CFG / Regex), vocabulary bitmask compilation, and zero-syntax-error tool calls.
- **Chain (`chain_with`)**: `lexer-pratt-lr-glr-parsers` (ISS-071) -> `paged-attention-kv-cache-engine` (ISS-111) -> `web-agent-token-budget-compression` (ISS-129) (load via `agents/skill-graph.json`; max 3 skills/turn).

## 2. First-Principles Invariant
- Willard/Outlines Token-Mask Automaton Law: Compile target JSON Schemas, regular expressions, or context-free grammars into a deterministic finite/pushdown automaton over the tokenizer's subword vocabulary upfront so at each decoding step $t$, invalid token logits are masked to `-inf` in `O(1)` bitmask lookup before sampling.

## 3. Fast-Pass Low-Token Protocol (Web & Coding Agents)
- Precompute the `state -> allowed_token_bitmask` table offline per schema and apply the bitmask in-place on GPU (`logits = torch.where(mask, logits, -inf)`) with zero CPU-GPU synchronization stalls.

## 4. Zero-Bug & Zero-Vulnerability Guards
1. Handle subword boundary healing (where a single token spans `": "` across JSON structural boundaries) by indexing the tokenizer's exact byte-level BPE trie.
2. Bound maximum string lengths, array cardinalities (`maxItems`), and object recursion depth in the schema so constrained decoding is guaranteed to terminate before `max_tokens`.
3. Order JSON schema properties so reasoning/analysis fields precede final classification or action fields (`chain-of-thought before decision`).
4. Validate the final decoded payload against the full semantic schema (numeric ranges, cross-field invariants) immediately after `EOS`.
5. Verify 100% syntax validity across random temperature sampling ($T = 1.0$) stress tests.

## 5. Verification Gate
- `python3 -c 'import json, re; ...'`
