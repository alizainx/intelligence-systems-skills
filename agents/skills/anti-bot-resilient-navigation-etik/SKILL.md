---
name: anti-bot-resilient-navigation-etik
id: ISS-125
token_budget: 800
chain_with: [web-agent-token-budget-compression, multi-tab-parallel-extraction-pipelines, accessibility-tree-dom-distillation]
description: "Compliant, resilient web navigation: API/JSON-LD/SSR data-first extraction, RFC 9309 robots/rate-limit etiquette, and human-in-the-loop verification handoff."
---
# `anti-bot-resilient-navigation-etik` (ISS-125)

## 1. Skill-Chain Routing (`O(1)` Hop)
- **Trigger**: Compliant, resilient web navigation: API/JSON-LD/SSR data-first extraction, RFC 9309 robots/rate-limit etiquette, and human-in-the-loop verification handoff.
- **Chain (`chain_with`)**: `web-agent-token-budget-compression` (ISS-129) -> `multi-tab-parallel-extraction-pipelines` (ISS-126) -> `accessibility-tree-dom-distillation` (ISS-121) (load via `agents/skill-graph.json`; max 3 skills/turn).

## 2. First-Principles Invariant
- API & Structured-Data First Law: Before rendering heavy client-side pages or clicking through multi-page UIs, check for structured machine-readable sources in order: (1) official REST/GraphQL endpoints or network XHR JSON responses, (2) embedded `<script id='__NEXT_DATA__' type='application/json'>` / `application/ld+json` state blobs, (3) sitemap/RSS feeds, and (4) lightweight HTML/AXTree parsing.

## 3. Fast-Pass Low-Token Protocol (Web & Coding Agents)
- Enforce token-bucket rate limiting with jittered exponential backoff on `429 Too Many Requests` / `503 Service Unavailable` (`Retry-After` header compliance) and pause cleanly for user confirmation on CAPTCHA, 2FA, or age/cookie consent gates.

## 4. Zero-Bug & Zero-Vulnerability Guards
1. Never attempt to bypass, spoof, or auto-click past age-verification gates, security CAPTCHAs, or unauthorized paywalls; immediately delegate verification to the user.
2. Block unnecessary third-party ad/tracker/video/font payloads (`*.doubleclick.net`, `.mp4`, `.woff2`) during pure data-extraction tasks to cut page load time and bandwidth by `70-90%`.
3. Prefer clean URL query-parameter navigation (`?page=2&sort=price_asc&filter=in_stock`) over fragile multi-click dropdown UI sequences whenever URL parameters are supported.
4. Cache fetched public pages and API responses by canonical URL (`ETag` / `If-None-Match`) to avoid redundant network hits within the same session.
5. Verify extracted records against schema invariants (`price > 0`, valid ISO dates, non-empty titles) before returning results.

## 5. Verification Gate
- `python3 -c 'import json, urllib.parse; ...'`
