---
name: smp-scheduler-cfs-eevdf
id: ISS-054
token_budget: 800
chain_with: [interrupt-safe-lockfree-rcu, rtos-rma-edf-schedulability, virtual-memory-cow-slab]
description: "SMP preemptive task scheduling (EEVDF/CFS virtual runtime, O(1) RT bitmap), per-CPU runqueues, work-stealing, and context-switch assembly."
---
# `smp-scheduler-cfs-eevdf` (ISS-054)

## 1. Skill-Chain Routing (`O(1)` Hop)
- **Trigger**: SMP preemptive task scheduling (EEVDF/CFS virtual runtime, O(1) RT bitmap), per-CPU runqueues, work-stealing, and context-switch assembly.
- **Chain (`chain_with`)**: `interrupt-safe-lockfree-rcu` (ISS-057) -> `rtos-rma-edf-schedulability` (ISS-069) -> `virtual-memory-cow-slab` (ISS-053) (load via `agents/skill-graph.json`; max 3 skills/turn).

## 2. First-Principles Invariant
- SMP Runqueue Lock-Ordering Law: When migrating tasks or locking two per-CPU runqueues (`rq_a`, `rq_b`), always acquire spinlocks in strict ascending address/CPU-ID order (`min(cpu_a, cpu_b)` then `max(cpu_a, cpu_b)`) with interrupts disabled (`spin_lock_irqsave`).

## 3. Fast-Pass Low-Token Protocol (Web & Coding Agents)
- Track virtual runtime (`vruntime += delta_exec * NICE_0_LOAD / weight`) and virtual deadline (`vdeadline = veligible + slice / weight`) in an augmented Red-Black tree for `O(1)` minimum-deadline selection.

## 4. Zero-Bug & Zero-Vulnerability Guards
1. Never call `schedule()` or sleep while `preempt_count > 0`, while holding a spinlock, or inside an RCU read-side critical section.
2. Save and restore only callee-saved registers (`rbx, rbp, r12-r15` on x86-64; `x19-x30` on ARM64) in `context_switch(prev, next)` and switch kernel stack pointers atomically.
3. Update TSS `RSP0` (or ARM `SP_EL0`) and address-space `CR3`/`TTBR0_EL1` before returning to user mode.
4. Save FPU/AVX/NEON registers lazily or on context switch using `xsaveopt64`/`xrstor64`.
5. Wake idle CPUs via Reschedule IPI when a higher-priority task is enqueued onto their runqueue.

## 5. Verification Gate
- `gcc -std=c11 -O2 -Wall -Wextra -Werror -pthread -fsanitize=thread`
