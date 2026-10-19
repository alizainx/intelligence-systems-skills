---
name: session-cookie-oauth-state-persistence
id: ISS-124
token_budget: 800
chain_with: [oauth2-mtls-zero-trust-auth, multi-tab-parallel-extraction-pipelines, web-agent-token-budget-compression]
description: "Browser context storage-state serialization (`cookies`, `localStorage`, `IndexedDB`), OAuth/SSO token reuse, and multi-tenant context isolation."
---
# `session-cookie-oauth-state-persistence` (ISS-124)

## 1. Skill-Chain Routing (`O(1)` Hop)
- **Trigger**: Browser context storage-state serialization (`cookies`, `localStorage`, `IndexedDB`), OAuth/SSO token reuse, and multi-tenant context isolation.
- **Chain (`chain_with`)**: `oauth2-mtls-zero-trust-auth` (ISS-097) -> `multi-tab-parallel-extraction-pipelines` (ISS-126) -> `web-agent-token-budget-compression` (ISS-129) (load via `agents/skill-graph.json`; max 3 skills/turn).

## 2. First-Principles Invariant
- Authenticate-Once Storage-State Law: Never waste web-agent turns and tokens repeating login/MFA flows on every task; authenticate once, serialize the verified browser `storageState` (`cookies` + origin `localStorage` + `IndexedDB`), and inject it into fresh isolated `BrowserContext` instances in `< 5ms`.

## 3. Fast-Pass Low-Token Protocol (Web & Coding Agents)
- Validate session freshness before launching a task by checking cookie expiration timestamps (`expires > now + 300s`) or issuing a lightweight authenticated `HEAD`/`GET /api/me` probe.

## 4. Zero-Bug & Zero-Vulnerability Guards
1. Isolate every concurrent user or tenant task inside its own ephemeral `BrowserContext` so cookies, `localStorage`, service workers, and cache entries never leak across sessions.
2. Encrypt persisted `storageState.json` files at rest (`AES-256-GCM`) and set `chmod 0600`, stripping session tokens from agent logs and error traces.
3. Preserve `HttpOnly`, `Secure`, `SameSite`, and `partitionKey` (CHIPS) cookie attributes accurately during state serialization and restoration.
4. When a `401 Unauthorized` or login-redirect is detected mid-task, trigger an atomic single-flight re-authentication lock so parallel tabs do not race to refresh tokens.
5. Never hardcode credentials in prompts or scripts; inject via runtime credential vaults or browser-saved profiles.

## 5. Verification Gate
- `python3 -c 'import json; ...'`
