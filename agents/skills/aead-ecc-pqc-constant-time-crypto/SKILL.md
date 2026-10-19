---
name: aead-ecc-pqc-constant-time-crypto
id: ISS-094
token_budget: 800
chain_with: [oauth2-mtls-zero-trust-auth, spatial-temporal-memory-mitigations, c-systems-kernel]
description: "Modern cryptographic engineering: AEAD (AES-256-GCM, ChaCha20-Poly1305, XChaCha20), Ed25519/X25519, ML-KEM/ML-DSA (PQC), Argon2id, and constant-time execution."
---
# `aead-ecc-pqc-constant-time-crypto` (ISS-094)

## 1. Skill-Chain Routing (`O(1)` Hop)
- **Trigger**: Modern cryptographic engineering: AEAD (AES-256-GCM, ChaCha20-Poly1305, XChaCha20), Ed25519/X25519, ML-KEM/ML-DSA (PQC), Argon2id, and constant-time execution.
- **Chain (`chain_with`)**: `oauth2-mtls-zero-trust-auth` (ISS-097) -> `spatial-temporal-memory-mitigations` (ISS-092) -> `c-systems-kernel` (ISS-001) (load via `agents/skill-graph.json`; max 3 skills/turn).

## 2. First-Principles Invariant
- Constant-Time & Authenticate-Before-Decrypt Law: Never branch on secret bits, never index memory arrays using secret indices (`cache-timing side channel`), and never parse or act upon any decrypted plaintext byte until the AEAD authentication tag (`128-bit` Poly1305/GHASH) has been verified in constant time.

## 3. Fast-Pass Low-Token Protocol (Web & Coding Agents)
- Use misuse-resistant primitives from audited libraries (`libsodium`, `RustCrypto`, `BoringSSL`/`OpenSSL EVP`, `Go crypto/*`): `XChaCha20-Poly1305` or `AES-256-GCM`, `X25519` + `ML-KEM-768` hybrid key exchange, `Ed25519`, `HKDF-SHA256`, and `Argon2id`.

## 4. Zero-Bug & Zero-Vulnerability Guards
1. Never reuse a `(Key, Nonce)` pair under AES-GCM or ChaCha20-Poly1305; use `192-bit` random nonces (`XChaCha20-Poly1305`), monotonic counter nonces tied to key rotation, or nonce-misuse-resistant `AES-GCM-SIV`.
2. Compare MACs, signatures, and secret tokens exclusively via constant-time comparison (`CRYPTO_memcmp`, `hmac.compare_digest`, `subtle.ConstantTimeCompare`).
3. Generate all keys, salts, and nonces from the OS CSPRNG (`getrandom(2)`, `/dev/urandom`, `secrets`, `OsRng`) — never `rand()`, `mt19937`, or `Math.random()`.
4. Bind protocol metadata (version, sender ID, recipient ID, packet sequence number) into the AEAD Associated Data (`AAD`) parameter so ciphertext cannot be transplanted across contexts.
5. Zeroize secret key material from memory (`sodium_memzero` / `zeroize` crate) immediately after use.

## 5. Verification Gate
- `python3 -c 'import hmac, hashlib, secrets; ...' && gcc -std=c11 -O2 -Wall -Wextra -Werror`
