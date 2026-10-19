---
name: bash-posix-hardened
id: ISS-028
token_budget: 800
chain_with: [linux-from-scratch-bootstrap, immutable-os-init-containers, hermetic-bazel-nix-ci-pipelines]
description: "Hardened Bash / POSIX shell scripting (`set -Eeuo pipefail`), NUL-delimited path handling, atomic lockdirs, and `shellcheck` compliance."
---
# `bash-posix-hardened` (ISS-028)

## 1. Skill-Chain Routing (`O(1)` Hop)
- **Trigger**: Hardened Bash / POSIX shell scripting (`set -Eeuo pipefail`), NUL-delimited path handling, atomic lockdirs, and `shellcheck` compliance.
- **Chain (`chain_with`)**: `linux-from-scratch-bootstrap` (ISS-061) -> `immutable-os-init-containers` (ISS-065) -> `hermetic-bazel-nix-ci-pipelines` (ISS-198) (load via `agents/skill-graph.json`; max 3 skills/turn).

## 2. First-Principles Invariant
- Bourne/Korn Safe-Quoting Law: Start every script with `set -Eeuo pipefail`, `IFS=$'\n\t'`, and `umask 077`, quote 100% of expansions (`"${var}"`), and register `trap cleanup EXIT INT TERM ERR`.

## 3. Fast-Pass Low-Token Protocol (Web & Coding Agents)
- Pass arbitrary filenames and dynamic arguments via Bash arrays (`cmd=("${args[@]}")`) and NUL-delimited streams (`find ... -print0 | while IFS= read -r -d '' f; do ...`).

## 4. Zero-Bug & Zero-Vulnerability Guards
1. Never use `eval`, unquoted `$var`, `for f in $(ls ...)`, or `cat file | grep`; use globs (`for f in ./*.txt`) and `--` option terminators (`rm -f -- "$target"`).
2. Create temporary workspaces exclusively via `tmp_dir="$(mktemp -d)"` cleaned up in the `EXIT` trap.
3. Acquire single-instance locks atomically via `flock -n 9` or `mkdir /var/lock/job.lock` (never `test -f` + `touch` TOCTOU races).
4. Check pipeline statuses explicitly when commands inside `if` or `||` suppress `set -e`.
5. Validate zero warnings under `shellcheck -s bash -o all`.

## 5. Verification Gate
- `bash -n script.sh && shellcheck -s bash script.sh`
