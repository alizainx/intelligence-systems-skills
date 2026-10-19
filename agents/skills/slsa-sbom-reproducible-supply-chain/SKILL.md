---
name: slsa-sbom-reproducible-supply-chain
id: ISS-099
token_budget: 800
chain_with: [translation-validation-self-hosting, hermetic-bazel-nix-ci-pipelines, linux-from-scratch-bootstrap]
description: "Software supply-chain security: SLSA Level 3 provenance, CycloneDX/SPDX SBOMs, Sigstore/Ed25519 artifact signing, and bit-for-bit reproducible builds."
---
# `slsa-sbom-reproducible-supply-chain` (ISS-099)

## 1. Skill-Chain Routing (`O(1)` Hop)
- **Trigger**: Software supply-chain security: SLSA Level 3 provenance, CycloneDX/SPDX SBOMs, Sigstore/Ed25519 artifact signing, and bit-for-bit reproducible builds.
- **Chain (`chain_with`)**: `translation-validation-self-hosting` (ISS-080) -> `hermetic-bazel-nix-ci-pipelines` (ISS-198) -> `linux-from-scratch-bootstrap` (ISS-061) (load via `agents/skill-graph.json`; max 3 skills/turn).

## 2. First-Principles Invariant
- Content-Addressable Dependency Law: Every external dependency (source tarball, container base image, compiler toolchain, GitHub Action, Cargo/Go/npm/pip package) must be pinned by cryptographic content hash (`SHA-256` digest or full 40-char commit SHA) — never by mutable version tags (`latest`, `^1.2`, `@v3`).

## 3. Fast-Pass Low-Token Protocol (Web & Coding Agents)
- Normalize build environments (`SOURCE_DATE_EPOCH`, `TZ=UTC`, `LC_ALL=C.UTF-8`, `-ffile-prefix-map=$PWD=.`, deterministic linker/archive ordering) so independent builders produce identical `SHA-256` output hashes.

## 4. Zero-Bug & Zero-Vulnerability Guards
1. Forbid post-install network scripts during dependency installation (`npm ci --ignore-scripts`, `pip install --require-hashes --no-deps`, `cargo build --locked --offline`).
2. Generate a machine-readable SBOM (`CycloneDX` / `SPDX` JSON) enumerating exact transitive versions, cryptographic hashes, and licenses on every release build.
3. Sign release artifacts and in-toto SLSA provenance attestations inside ephemeral, isolated CI runners.
4. Prevent dependency confusion by scoping private package namespaces explicitly to internal registries.
5. Verify reproducibility by building twice in clean directories (`/tmp/b1` vs `/tmp/b2`) with perturbed clocks/locales and asserting `sha256sum` equality.

## 5. Verification Gate
- `python3 -c 'import hashlib, json; ...'`
