---
name: spa-hydration-network-idle-sync
id: ISS-123
token_budget: 800
chain_with: [deterministic-css-xpath-locators, accessibility-tree-dom-distillation, javascript-v8-eventloop]
description: "Event-driven SPA synchronization (React/Next.js/Vue/Angular hydration readiness, MutationObserver settlement, inflight fetch/XHR tracking, zero `sleep()`)."
---
# `spa-hydration-network-idle-sync` (ISS-123)

## 1. Skill-Chain Routing (`O(1)` Hop)
- **Trigger**: Event-driven SPA synchronization (React/Next.js/Vue/Angular hydration readiness, MutationObserver settlement, inflight fetch/XHR tracking, zero `sleep()`).
- **Chain (`chain_with`)**: `deterministic-css-xpath-locators` (ISS-122) -> `accessibility-tree-dom-distillation` (ISS-121) -> `javascript-v8-eventloop` (ISS-022) (load via `agents/skill-graph.json`; max 3 skills/turn).

## 2. First-Principles Invariant
- Zero-Fixed-Sleep Synchronization Law: Never call arbitrary `sleep(3000)` (`waitForTimeout`) in browser automation; synchronize deterministically on explicit state predicates: DOM readiness + framework hydration completion + zero inflight mutating XHR/fetch requests + target element stability.

## 3. Fast-Pass Low-Token Protocol (Web & Coding Agents)
- Detect SSR-to-CSR hydration traps (where server-rendered HTML buttons are visible before React/Next.js attaches event listeners, causing early clicks to be silently dropped) by awaiting framework hydration markers or listener attachment.

## 4. Zero-Bug & Zero-Vulnerability Guards
1. Track inflight `fetch`/`XMLHttpRequest`/GraphQL calls and DOM `MutationObserver` quiet windows (`>= 150ms` of zero subtree mutations after an action) instead of waiting for global `networkidle` (which hangs on analytics/SSE/WebSocket streams).
2. Wait for explicit URL/route transitions (`waitForURL`), response predicates (`waitForResponse(r => r.url().includes('/api/cart') && r.status() === 200)`), or DOM state changes after clicking submit/navigation controls.
3. Disable CSS transitions and animations (`*{transition:none !important; animation:none !important;}`) in automated browser contexts to eliminate animation-frame race conditions.
4. Handle lazy-loaded virtualized lists (`react-window` / infinite scroll) by scrolling incrementally until the target item predicates match or scrollHeight plateaus.
5. Bound every wait predicate with an explicit deadline (`timeout: 10000ms`) that surfaces a diagnostic DOM snapshot on timeout.

## 5. Verification Gate
- `node --check || python3 -c 'import json; ...'`
