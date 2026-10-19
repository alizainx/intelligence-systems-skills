---
name: deterministic-css-xpath-locators
id: ISS-122
token_budget: 800
chain_with: [accessibility-tree-dom-distillation, self-healing-selector-fallback-graphs, spa-hydration-network-idle-sync]
description: "Resilient semantic web locators (`getByRole`, `data-testid`, ARIA attributes, anchored XPath), strict single-element resolution, and shadow-DOM piercing."
---
# `deterministic-css-xpath-locators` (ISS-122)

## 1. Skill-Chain Routing (`O(1)` Hop)
- **Trigger**: Resilient semantic web locators (`getByRole`, `data-testid`, ARIA attributes, anchored XPath), strict single-element resolution, and shadow-DOM piercing.
- **Chain (`chain_with`)**: `accessibility-tree-dom-distillation` (ISS-121) -> `self-healing-selector-fallback-graphs` (ISS-130) -> `spa-hydration-network-idle-sync` (ISS-123) (load via `agents/skill-graph.json`; max 3 skills/turn).

## 2. First-Principles Invariant
- Semantic-Locator Priority Law: Rank element selectors by structural stability: (1) explicit test/automation contracts (`[data-testid='...']`, `[data-qa='...']`), (2) WAI-ARIA role + accessible name (`role=button[name='Submit']`), (3) semantic form attributes (`label`, `name`, `placeholder`, `type`), and (4) relational XPath anchored to stable headings (`//section[h2='Billing']//button`) — NEVER brittle auto-generated CSS classes (`.css-1dbjc4n`) or absolute XPaths (`/html/body/div[3]/div[2]/button[1]`).

## 3. Fast-Pass Low-Token Protocol (Web & Coding Agents)
- Enforce Strictness (`strict: true`): a locator must resolve to exactly `1` visible, enabled target element before actuation; if `count > 1`, disambiguate via parent scope (`within(card)`).

## 4. Zero-Bug & Zero-Vulnerability Guards
1. Check actionability invariants automatically before clicking or typing: element is attached to DOM, visible, stable (bounding box unchanged across 2 animation frames), enabled (`!disabled`), and not obscured by a modal/sticky header (`elementFromPoint(cx, cy)`).
2. Pierce Shadow DOM boundaries using semantic/CSS locators rather than legacy XPath (which cannot cross shadow roots).
3. Scope dialog and toast interactions to the active `[role='dialog']` or `[aria-modal='true']` container to avoid clicking background buttons with identical labels.
4. Escape user-supplied strings inside CSS (`CSS.escape(val)`) and XPath literals (`concat(...)`) to prevent selector injection errors.
5. Verify locator uniqueness (`count == 1`) against live DOM snapshots before emitting automation scripts.

## 5. Verification Gate
- `python3 -c 'import re; ...'`
