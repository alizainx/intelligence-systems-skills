---
name: oauth2-mtls-zero-trust-auth
id: ISS-097
token_budget: 700
chain_with: [aead-ecc-pqc-constant-time-crypto, stride-attack-tree-threat-modeling, zero-injection-context-parsers]
description: "Zero-Trust authentication & authorization: OAuth 2.1 + PKCE, mTLS workload identity (SPIFFE), WebAuthn/Passkeys, JWT/PASETO verification, and RBAC/ABAC."
---
# `oauth2-mtls-zero-trust-auth` (ISS-097)

## 1. First-Principles Invariant
- Algorithm-Pinning & Object-Level Authorization Law: Pin the exact expected signature algorithm (`EdDSA` or `ES256`) inside the server verifier configuration (never trusting the JWT header's `alg` or `jku`/`x5u` fields), and verify object-level ownership (`resource.tenant_id == caller.tenant_id`) on every single request.

## 2. Fast-Pass Low-Token Protocol (Web & Coding Agents)
- Authenticate service-to-service traffic via short-lived mTLS X.509 certificates (`SPIFFE ID` SAN verification) and bind browser/mobile sessions to `HttpOnly; Secure; SameSite=Strict` cookies (`__Host-` prefix) or DPoP/mTLS sender-constrained tokens.

## 3. Zero-Bug & Zero-Vulnerability Guards
1. Validate all JWT claims strictly: cryptographic signature FIRST, then `iss`, `aud` (exact match for this service), `exp` (with `<= 30s` clock skew), and `nbf`.
2. Enforce OAuth 2.1 PKCE (`S256` challenge) and exact `redirect_uri` byte-equality matching to prevent authorization-code interception.
3. Regenerate session identifiers immediately upon login or privilege elevation to eliminate session fixation.
4. Rate-limit authentication and token endpoints per IP and per account using token-bucket middleware before executing expensive password/DB lookups.
5. Write automated authorization matrix tests proving that `Tenant A` cannot read or mutate `Tenant B` resources (`BOLA`/`IDOR` regression suite).

## 4. Verification Gate
- `python3 -m pytest -q`
