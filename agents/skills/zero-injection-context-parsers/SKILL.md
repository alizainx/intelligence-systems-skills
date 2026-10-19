---
name: zero-injection-context-parsers
id: ISS-093
token_budget: 800
chain_with: [length-prefixed-binary-parsers, sql-query-planner-acid, typescript-sound-types]
description: "Structural elimination of SQLi, Command Injection, XSS, Path Traversal, SSRF, and XXE via LangSec parameterized APIs and context-aware encoding."
---
# `zero-injection-context-parsers` (ISS-093)

## 1. Skill-Chain Routing (`O(1)` Hop)
- **Trigger**: Structural elimination of SQLi, Command Injection, XSS, Path Traversal, SSRF, and XXE via LangSec parameterized APIs and context-aware encoding.
- **Chain (`chain_with`)**: `length-prefixed-binary-parsers` (ISS-095) -> `sql-query-planner-acid` (ISS-030) -> `typescript-sound-types` (ISS-023) (load via `agents/skill-graph.json`; max 3 skills/turn).

## 2. First-Principles Invariant
- Bratus LangSec & Parameterization Law: Never construct structured commands (SQL, POSIX processes, HTML/DOM, LDAP, XML, file paths) by concatenating strings; keep code (AST/query plan/argv array) and untrusted data in strictly separate channels.

## 3. Fast-Pass Low-Token Protocol (Web & Coding Agents)
- Canonicalize and validate inputs against strict positive allowlists before domain processing, and apply context-specific output encoding at the exact sink boundary.

## 4. Zero-Bug & Zero-Vulnerability Guards
1. SQL: Use 100% parameterized prepared statements (`$1`, `?`); validate dynamic column/sort identifiers against an explicit compile-time enum map.
2. OS Commands: Invoke `execve` / `subprocess.run([bin, arg1, arg2], shell=False)` with `--` option terminators; never invoke `/bin/sh -c` on user input.
3. Filesystem Paths: Resolve `realpath()` / `os.path.realpath()` (or use Linux `openat2` with `RESOLVE_BENEATH | RESOLVE_NO_SYMLINKS`) and assert the canonical path starts with `base_dir + '/'`.
4. SSRF: Resolve DNS once in a custom dialer, reject RFC 1918 / loopback (`127.0.0.0/8`, `10.0.0.0/8`, `169.254.169.254`, `::1`, `fc00::/7`) IPs, and pin the validated IP on the TCP socket to block DNS-rebinding TOCTOU.
5. XML/Templates: Disable DTDs and external entities (`resolve_entities=False`) and use auto-escaping context-aware templates + strict CSP (`script-src 'nonce-...'`).

## 5. Verification Gate
- `python3 -m pytest -q`
