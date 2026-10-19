---
name: musl-glibc-relibc-elf-abi
id: ISS-063
token_budget: 800
chain_with: [elf-pe-macho-linker-relocations, c-systems-kernel, linux-from-scratch-bootstrap]
description: "Linux userspace C libraries (musl, glibc, relibc), System V ELF64 dynamic linking (`GOT`/`PLT`, `LD_AUDIT`), thread-local storage (`TLS`), and `vDSO`."
---
# `musl-glibc-relibc-elf-abi` (ISS-063)

## 1. Skill-Chain Routing (`O(1)` Hop)
- **Trigger**: Linux userspace C libraries (musl, glibc, relibc), System V ELF64 dynamic linking (`GOT`/`PLT`, `LD_AUDIT`), thread-local storage (`TLS`), and `vDSO`.
- **Chain (`chain_with`)**: `elf-pe-macho-linker-relocations` (ISS-078) -> `c-systems-kernel` (ISS-001) -> `linux-from-scratch-bootstrap` (ISS-061) (load via `agents/skill-graph.json`; max 3 skills/turn).

## 2. First-Principles Invariant
- ABI Symbol-Visibility & Async-Signal-Safety Law: Export only explicitly annotated public symbols (`-fvisibility=hidden` + `__attribute__((visibility("default")))`), and invoke only POSIX Async-Signal-Safe functions (`write`, `_exit`, atomic flags) inside signal handlers.

## 3. Fast-Pass Low-Token Protocol (Web & Coding Agents)
- Compile hardened ELF binaries as Position-Independent Executables with full RELRO and immediate binding (`-fPIE -pie -Wl,-z,relro,-z,now,-z,noexecstack`).

## 4. Zero-Bug & Zero-Vulnerability Guards
1. Account for `musl` default thread stack size (`128 KiB` vs glibc `8 MiB`): never allocate large stack arrays (`alloca`/`VLA`) in portable POSIX threads.
2. Avoid `dlopen()` unloading (`dlclose` is a no-op in `musl` by design to prevent dangling TLS/atexit pointers).
3. Use `initial-exec` or `local-exec` TLS models (`__thread` / `_Thread_local`) on latency-critical paths to avoid `__tls_get_addr` dynamic lookups.
4. Parse `auxv` (`AT_SYSINFO_EHDR`, `AT_PHDR`, `AT_RANDOM`) cleanly during custom CRT (`_start`) startup.
5. Verify symbol versioning and zero undefined symbols via `ld.lld --no-undefined` and `nm -D`.

## 5. Verification Gate
- `gcc -O2 -fPIE -pie -fstack-protector-strong -Wl,-z,relro,-z,now,-z,noexecstack`
