---
name: multi-tab-parallel-extraction-pipelines
id: ISS-126
token_budget: 700
chain_with: [anti-bot-resilient-navigation-etik, accessibility-tree-dom-distillation, go-concurrent-runtime]
description: "Bounded parallel browser tab/context orchestration, network response interception (`page.on('response')`), streaming pagination, and deduplicated extraction."
---
# `multi-tab-parallel-extraction-pipelines` (ISS-126)

## 1. First-Principles Invariant
- Bounded-Concurrency & Network-Tap Law: When extracting structured data across $N$ item/detail pages, bound concurrent browser tabs via a semaphore (`max_concurrent_tabs = 4..6`), intercept underlying JSON API responses directly via `page.on('response')` where available, and recycle pages cleanly to prevent Chromium renderer OOM.

## 2. Fast-Pass Low-Token Protocol (Web & Coding Agents)
- Deduplicate discovered URLs using a canonicalized URL set (stripping `utm_*`, `fbclid`, fragment `#` parameters, and sorting query keys) before enqueuing.

## 3. Zero-Bug & Zero-Vulnerability Guards
1. Close every child tab (`await page.close()`) inside a `finally` block and unregister route/response listeners to prevent memory leaks in long-running browser processes.
2. Set strict per-page navigation timeouts (`15s`) and retry transient network errors (`ERR_NETWORK_CHANGED`, `502`/`503`) at most twice with jittered backoff.
3. Extract listings in a single batch DOM evaluation (`page.$$eval` / single JS serialize call) rather than issuing $K$ separate round-trip CDP calls per row (`O(1)` IPC vs `O(K)` IPC).
4. Detect pagination termination deterministically by checking: (1) disabled `Next` button (`aria-disabled='true'`), (2) zero new canonical item IDs on page $p+1$, or (3) `current_page >= total_pages`.
5. Stream validated records incrementally to JSONL/SQLite checkpoints so partial progress is never lost.

## 4. Verification Gate
- `python3 -c 'import urllib.parse, json; ...'`
