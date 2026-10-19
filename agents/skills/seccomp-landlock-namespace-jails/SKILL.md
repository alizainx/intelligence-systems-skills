---
name: seccomp-landlock-namespace-jails
id: ISS-098
token_budget: 800
chain_with: [os-microkernel-capabilities, immutable-os-init-containers, linux-kernel-modules-ebpf-lsm]
description: "Linux kernel sandboxing: `seccomp-bpf` syscall allowlists, Landlock unprivileged FS ACLs, user/mount/net/pid namespaces, Capabilities, and cgroups v2."
---
# `seccomp-landlock-namespace-jails` (ISS-098)

## 1. Skill-Chain Routing (`O(1)` Hop)
- **Trigger**: Linux kernel sandboxing: `seccomp-bpf` syscall allowlists, Landlock unprivileged FS ACLs, user/mount/net/pid namespaces, Capabilities, and cgroups v2.
- **Chain (`chain_with`)**: `os-microkernel-capabilities` (ISS-051) -> `immutable-os-init-containers` (ISS-065) -> `linux-kernel-modules-ebpf-lsm` (ISS-062) (load via `agents/skill-graph.json`; max 3 skills/turn).

## 2. First-Principles Invariant
- Irreversible Privilege-Drop Law: Before parsing any untrusted input, execute the strict sequence: (1) open required descriptors/listeners, (2) `unshare` namespaces + `pivot_root` + drop supplementary groups (`setgroups(0, NULL)`) + `setresgid`/`setresuid` (verifying `setuid(0)` fails afterwards!), (3) `prctl(PR_SET_NO_NEW_PRIVS, 1)`, (4) apply `Landlock` FS rules, and (5) install `seccomp-bpf` syscall filter LAST.

## 3. Fast-Pass Low-Token Protocol (Web & Coding Agents)
- Validate `seccomp_data.arch == AUDIT_ARCH_X86_64` (and block x32 ABI `syscall_nr & __X32_SYSCALL_BIT`) at the very top of every `seccomp-bpf` program so 32-bit `int 0x80` syscall-number confusion is impossible.

## 4. Zero-Bug & Zero-Vulnerability Guards
1. Never inspect pointer arguments (such as `openat` filename pointers) inside `seccomp-bpf`: another thread in the same process can mutate the user-space buffer after the BPF check (`TOCTOU`); use `Landlock` or broker file descriptors (`SCM_RIGHTS`) instead.
2. Deny dangerous syscalls unconditionally in worker sandboxes: `execve`, `execveat`, `ptrace`, `process_vm_readv/writev`, `bpf`, `userfaultfd`, `io_uring_setup`, `keyctl`, `mount`, `kexec_load`.
3. Restrict `mmap` and `mprotect` in `seccomp-bpf` so `prot & (PROT_WRITE | PROT_EXEC) == (PROT_WRITE | PROT_EXEC)` fails with `EPERM` (`W^X` enforcement).
4. Drop all Linux capabilities (`CapEff = 0`, `CapPrm = 0`, `CapInh = 0`, `CapAmb = 0`) after initialization.
5. Verify sandbox enforcement by running exploit-primitive self-tests (attempting `open("/etc/shadow")`, `socket()`, `fork()`) and asserting `EACCES`/`SIGSYS`.

## 5. Verification Gate
- `gcc -std=c11 -O2 -Wall -Wextra -Werror`
