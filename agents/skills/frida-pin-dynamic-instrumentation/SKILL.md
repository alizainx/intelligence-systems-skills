---
name: frida-pin-dynamic-instrumentation
id: ISS-084
token_budget: 800
chain_with: [elf-pe-macho-binary-triage, mba-control-flow-deobfuscation, kernel-crash-dump-kprobes]
description: "Dynamic Binary Instrumentation (DBI) with Frida/Pin/DynamoRIO, inline trampolines, GDB/QEMU hardware watchpoints, and anti-debug-safe tracing."
---
# `frida-pin-dynamic-instrumentation` (ISS-084)

## 1. Skill-Chain Routing (`O(1)` Hop)
- **Trigger**: Dynamic Binary Instrumentation (DBI) with Frida/Pin/DynamoRIO, inline trampolines, GDB/QEMU hardware watchpoints, and anti-debug-safe tracing.
- **Chain (`chain_with`)**: `elf-pe-macho-binary-triage` (ISS-081) -> `mba-control-flow-deobfuscation` (ISS-087) -> `kernel-crash-dump-kprobes` (ISS-060) (load via `agents/skill-graph.json`; max 3 skills/turn).

## 2. First-Principles Invariant
- Zero-Side-Effect Instrumentation Law: Inline hooks and stalker trampolines must preserve 100% of caller/callee volatile registers, SIMD registers, CPU flags (`EFLAGS`/`NZCV`), and thread-local `errno`/`GetLastError()` across instrumentation callbacks.

## 3. Fast-Pass Low-Token Protocol (Web & Coding Agents)
- Use Stalker/code-cache basic-block instrumentation or hardware breakpoint registers (`DR0-DR3`) instead of modifying `.text` pages with `0xCC` (`INT3`) when targets self-check code integrity (`CRC32` over `.text`).

## 4. Zero-Bug & Zero-Vulnerability Guards
1. Relocate RIP-relative instructions (`lea`, `jmp rel32`, `call rel32`) accurately when copying overwritten prologue bytes into an executable trampoline island within `+-2 GiB`.
2. Batch telemetry events inside native CModule/shared-memory ring buffers rather than invoking JavaScript/IPC callbacks per instruction inside tight loops.
3. Use hardware read/write watchpoints (`watch -l *(uint64_t*)addr` in GDB/QEMU) to pinpoint the exact instruction corrupting heap/stack state.
4. Hook cryptographic or serialization boundaries (`SSL_read`/`SSL_write`, `send`/`recv`) to capture plaintext protocol payloads before encryption.
5. Verify hook stability under multi-threaded concurrency (atomic instruction patching aligned to cache lines).

## 5. Verification Gate
- `gdb -batch -ex 'file binary' -ex 'disassemble main'`
