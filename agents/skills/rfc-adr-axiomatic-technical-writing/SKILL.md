---
name: rfc-adr-axiomatic-technical-writing
id: ISS-188
token_budget: 800
chain_with: [shannon-minimum-token-synthesis, stride-attack-tree-threat-modeling, feynman-first-principles-reduction]
description: "High-density technical writing: Architecture Decision Records (ADRs), IETF-style RFC specifications (MUST/SHOULD/MAY), threat/failure tables, and zero-fluff prose."
---
# `rfc-adr-axiomatic-technical-writing` (ISS-188)

## 1. Skill-Chain Routing (`O(1)` Hop)
- **Trigger**: High-density technical writing: Architecture Decision Records (ADRs), IETF-style RFC specifications (MUST/SHOULD/MAY), threat/failure tables, and zero-fluff prose.
- **Chain (`chain_with`)**: `shannon-minimum-token-synthesis` (ISS-194) -> `stride-attack-tree-threat-modeling` (ISS-091) -> `feynman-first-principles-reduction` (ISS-181) (load via `agents/skill-graph.json`; max 3 skills/turn).

## 2. First-Principles Invariant
- RFC 2119 & Assertion-Evidence Law: Write specifications and architecture documents with zero marketing fluff or vague adjectives ('fast', 'scalable', 'robust'); replace every adjective with a quantified engineering bound (`p99 <= 4.0 ms at 25,000 RPS`, `RPO = 0, RTO <= 15s`, `memory <= 64 MiB`), RFC 2119 requirement keywords (`MUST`, `MUST NOT`, `SHOULD`, `MAY`), and explicit non-goals.

## 3. Fast-Pass Low-Token Protocol (Web & Coding Agents)
- Every Architecture Decision Record (`ADR`) must evaluate at least 3 concrete alternatives across a shared quantitative trade-off matrix and state the exact falsifiable condition under which the chosen design should be revisited.

## 4. Zero-Bug & Zero-Vulnerability Guards
1. Front-load the Executive Decision, System Invariants, and Data Layout / Wire Format before implementation details.
2. Specify exact wire protocols, state transitions, and failure modes using deterministic tables, ASCII/Mermaid state diagrams, and concrete byte-level schemas.
3. Document explicit Backpressure, Timeout, Idempotency, Rollback, and Partial-Failure behavior for every external dependency.
4. Use active voice, concrete actors (`The Leader node MUST fsync...`, never passive `Data should be persisted`), and consistent terminology.
5. Verify that every code snippet, CLI command, and mathematical formula inside the document parses and executes cleanly.

## 5. Verification Gate
- `python3 -c 'import json; ...'`
