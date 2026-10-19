---
name: immutable-os-init-containers
id: ISS-065
token_budget: 800
chain_with: [seccomp-landlock-namespace-jails, linux-from-scratch-bootstrap, slsa-sbom-reproducible-supply-chain]
description: "Immutable Linux OS architectures (dm-verity, Composefs, OverlayFS, OSTree), custom PID 1 init supervisors, and rootless OCI container runtimes."
---
# `immutable-os-init-containers` (ISS-065)

## 1. Skill-Chain Routing (`O(1)` Hop)
- **Trigger**: Immutable Linux OS architectures (dm-verity, Composefs, OverlayFS, OSTree), custom PID 1 init supervisors, and rootless OCI container runtimes.
- **Chain (`chain_with`)**: `seccomp-landlock-namespace-jails` (ISS-098) -> `linux-from-scratch-bootstrap` (ISS-061) -> `slsa-sbom-reproducible-supply-chain` (ISS-099) (load via `agents/skill-graph.json`; max 3 skills/turn).

## 2. First-Principles Invariant
- Cryptographic Rootfs Invariant: Mount `/usr` and `/boot` read-only backed by `dm-verity` Merkle-tree SHA-256 block verification anchored to a signed UKI (Unified Kernel Image) or Secure Boot key, isolating mutable state strictly to `/var` and `/etc`.

## 3. Fast-Pass Low-Token Protocol (Web & Coding Agents)
- Implement PID 1 (`init`) as a deterministic state machine that reaps orphaned zombies (`waitpid(-1, &status, WNOHANG)` on `SIGCHLD`), supervises service DAGs via `cgroups v2` (`cgroup.procs`), and forwards graceful shutdown signals.

## 4. Zero-Bug & Zero-Vulnerability Guards
1. Use atomic A/B partition or OSTree hardlink-tree deployments with automatic boot-counter rollback if the health-check daemon fails to mark the boot successful.
2. Construct OCI containers using `clone3(CLONE_NEWUSER | CLONE_NEWNS | CLONE_NEWPID | CLONE_NEWNET | CLONE_NEWIPC | CLONE_NEWUTS | CLONE_NEWCGROUP)` + `pivot_root` (never `chroot`).
3. Enforce `cgroups v2` resource limits (`memory.max`, `pids.max`, `cpu.max`) on every supervised service unit.
4. Mount `/proc`, `/sys`, and `/dev/pts` inside containers with `MS_NOSUID | MS_NODEV | MS_NOEXEC`.
5. Verify zero writable+executable mounts (`findmnt`) across the booted system.

## 5. Verification Gate
- `gcc -std=c11 -O2 -Wall -Wextra -Werror`
