---
name: web-agent-token-budget-compression
id: ISS-129
token_budget: 800
chain_with: [accessibility-tree-dom-distillation, shannon-minimum-token-synthesis, skill-graph-chaining-router]
description: "Web-agent & tool-agent trajectory token compression: macro-action batching, sliding-window state pruning, loop detection, and O(1) first-pass completion."
---
# `web-agent-token-budget-compression` (ISS-129)

## 1. Skill-Chain Routing (`O(1)` Hop)
- **Trigger**: Web-agent & tool-agent trajectory token compression: macro-action batching, sliding-window state pruning, loop detection, and O(1) first-pass completion.
- **Chain (`chain_with`)**: `accessibility-tree-dom-distillation` (ISS-121) -> `shannon-minimum-token-synthesis` (ISS-194) -> `skill-graph-chaining-router` (ISS-195) (load via `agents/skill-graph.json`; max 3 skills/turn).

## 2. First-Principles Invariant
- Macro-Action & Sliding-State Token Law: Never retain historical full-page DOM snapshots across turns (which causes quadratic $O(T^2)$ token explosion); keep only: (1) compact task goal + extracted facts scratchpad (`<= 250` tokens), (2) the last `2` action-observation summaries (`<= 150` tokens), and (3) the current distilled page AXTree (`<= 1,200` tokens).

## 3. Fast-Pass Low-Token Protocol (Web & Coding Agents)
- Compile deterministic multi-step sequences (`click(search_box) -> type(query) -> press('Enter') -> wait_for_results`) into a single Macro-Action turn so a 4-step workflow executes in `1` LLM call instead of `4`.

## 4. Zero-Bug & Zero-Vulnerability Guards
1. Detect action loops immediately: if the tuple `(canonical_url, dom_structural_hash, action_signature)` repeats `>= 2` times, block the repeated action and switch strategy (e.g., direct URL query, alternative selector, or parent navigation).
2. Prune irrelevant page sidebars, footers, navigation mega-menus, and cookie text from observations once the main content container (`<main>`, `[role='main']`, `#content`) is identified.
3. Terminate and return the answer immediately in the same turn as soon as all user-requested fields are verified in the scratchpad (`0` redundant verification clicks).
4. Emit structured, minimal JSON/DSL action calls (`{"act":"fill_and_submit","fields":[[2,"q"]],"submit":3}`) with zero conversational preamble during intermediate steps.
5. Track cumulative token usage per task (`target <= 4,000` total prompt tokens for standard web tasks).

## 5. Verification Gate
- `python3 -c 'import hashlib, json; ...'`
