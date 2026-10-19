---
name: self-healing-selector-fallback-graphs
id: ISS-130
token_budget: 800
chain_with: [deterministic-css-xpath-locators, accessibility-tree-dom-distillation, web-agent-token-budget-compression]
description: "Self-healing web automation: multi-attribute selector fingerprints, weighted similarity recovery, layout-shift resilience, and deterministic audit logs."
---
# `self-healing-selector-fallback-graphs` (ISS-130)

## 1. Skill-Chain Routing (`O(1)` Hop)
- **Trigger**: Self-healing web automation: multi-attribute selector fingerprints, weighted similarity recovery, layout-shift resilience, and deterministic audit logs.
- **Chain (`chain_with`)**: `deterministic-css-xpath-locators` (ISS-122) -> `accessibility-tree-dom-distillation` (ISS-121) -> `web-agent-token-budget-compression` (ISS-129) (load via `agents/skill-graph.json`; max 3 skills/turn).

## 2. First-Principles Invariant
- Multi-Attribute Fingerprint Recovery Law: Store every target element as a weighted feature vector $F = (\text{testid}, \text{role}, \text{aria\_label}, \text{text}, \text{name}, \text{tag}, \text{neighbor\_heading}, \text{relative\_bbox})$ so if the primary selector breaks after a frontend deploy, the fallback resolver scores candidate visible elements via $S(e, F) = \sum_k w_k \text{sim}_k(e, F)$ and heals deterministically iff $\max_e S(e, F) \ge 0.85$ with margin $\Delta S \ge 0.15$.

## 3. Fast-Pass Low-Token Protocol (Web & Coding Agents)
- Refuse to auto-heal on destructive or financial actions (`Delete`, `Pay`, `Transfer`) unless semantic role and visible label match 100%.

## 4. Zero-Bug & Zero-Vulnerability Guards
1. Verify the post-condition of every healed action (e.g., expected modal opened, URL changed, or cart count incremented) before committing the updated selector to the cache.
2. Log every self-healing event (`old_selector -> new_selector`, similarity score $S$, and DOM diff) so frontend contract changes are auditable.
3. Use anchor-relative resolution (finding the stable section header or label text first, then resolving the nearest interactive input/button within that subtree) to survive CSS class refactors.
4. Normalize whitespace, case, and dynamic counts (`'Cart (3)' -> 'Cart'`) when matching accessible names.
5. Test fallback resolvers against synthetic DOM mutations (renamed classes, wrapped `<div>` containers, reordered sibling tabs).

## 5. Verification Gate
- `python3 -c 'import difflib; ...'`
