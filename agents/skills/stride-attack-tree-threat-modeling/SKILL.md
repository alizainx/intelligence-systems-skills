---
name: stride-attack-tree-threat-modeling
id: ISS-091
token_budget: 800
chain_with: [zero-injection-context-parsers, oauth2-mtls-zero-trust-auth, seccomp-landlock-namespace-jails]
description: "STRIDE threat modeling, Trust-Boundary dataflow decomposition, DREAD/CVSS risk quantification, and defense-in-depth security invariants."
---
# `stride-attack-tree-threat-modeling` (ISS-091)

## 1. Skill-Chain Routing (`O(1)` Hop)
- **Trigger**: STRIDE threat modeling, Trust-Boundary dataflow decomposition, DREAD/CVSS risk quantification, and defense-in-depth security invariants.
- **Chain (`chain_with`)**: `zero-injection-context-parsers` (ISS-093) -> `oauth2-mtls-zero-trust-auth` (ISS-097) -> `seccomp-landlock-namespace-jails` (ISS-098) (load via `agents/skill-graph.json`; max 3 skills/turn).

## 2. First-Principles Invariant
- Shostack Trust-Boundary Law: Every datum crossing a Trust Boundary (Network -> Socket, User -> Kernel, Renderer -> Browser Broker, Container -> Host, Untrusted Plugin -> Core) is hostile by definition and must pass through a canonical, stateless parser and authorization gate before reaching domain logic.

## 3. Fast-Pass Low-Token Protocol (Web & Coding Agents)
- Decompose architectures into processes, data stores, data flows, and trust boundaries; enumerate **S**poofing, **T**ampering, **R**epudiation, **I**nformation Disclosure, **D**enial of Service, and **E**levation of Privilege per boundary with a verifiable code-level control for each.

## 4. Zero-Bug & Zero-Vulnerability Guards
1. Enforce Fail-Closed defaults: if authentication, policy evaluation, or signature verification returns an error or times out, deny access immediately.
2. Enforce Least Privilege: split monolithic daemons into an unprivileged parser worker (`seccomp` jailed) and a minimal privilege broker communicating over a typed IPC channel.
3. Eliminate algorithmic complexity DoS (`HashDoS`, `ReDoS`, unbounded decompression zip-bombs, quadratic XML/JSON nesting) at ingress via strict byte, depth, and CPU/time quotas.
4. Ensure audit logs are append-only, tamper-evident (hash-chained or remote write-only sink), and scrub all secrets/PII before emission.
5. Trace every identified STRIDE threat to an automated negative security test.

## 5. Verification Gate
- `python3 -c 'import json; ...'`
