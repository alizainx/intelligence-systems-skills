---
name: interrupt-safe-lockfree-rcu
id: ISS-057
token_budget: 800
chain_with: [smp-scheduler-cfs-eevdf, c-systems-kernel]
description: "Kernel synchronization hierarchy (spinlock_irqsave, mutex, rwsem, seqlock, RCU grace periods), lockdep DAG ordering, and memory barriers."
---
# `interrupt-safe-lockfree-rcu` (ISS-057)

## 1. Skill-Chain Routing (`O(1)` Hop)
- **Trigger**: Kernel synchronization hierarchy (spinlock_irqsave, mutex, rwsem, seqlock, RCU grace periods), lockdep DAG ordering, and memory barriers.
- **Chain (`chain_with`)**: `smp-scheduler-cfs-eevdf` (ISS-054) -> `c-systems-kernel` (ISS-001) (load via `agents/skill-graph.json`; max 3 skills/turn).

## 2. First-Principles Invariant
- McKenney RCU & IRQ-Lock Law: If a spinlock can EVER be acquired inside an interrupt handler (hardirq or softirq), every task-context acquisition of that lock MUST disable local interrupts first (`spin_lock_irqsave`), or an interrupt on the same CPU will self-deadlock.

## 3. Fast-Pass Low-Token Protocol (Web & Coding Agents)
- Use Read-Copy-Update (`rcu_read_lock()` / `rcu_dereference()` / `rcu_assign_pointer()` / `call_rcu()`) for read-mostly routing tables, dcache, and credential pointers (`O(1)` zero-atomic read overhead).

## 4. Zero-Bug & Zero-Vulnerability Guards
1. Never sleep, allocate with `GFP_KERNEL`, or copy to/from user space (`copy_to_user`) inside a spinlock, seqlock write, or RCU read-side critical section.
2. Pair every memory barrier (`smp_store_release`, `smp_load_acquire`, `smp_mb`) with a comment naming the exact counterpart barrier and variable ordering.
3. Enforce strict global lock hierarchy (`Lockdep` subclassing) and use `mutex_trylock` + backoff when acquiring locks out of canonical order.
4. In `seqlock_t` readers, never dereference pointers that may be freed by a concurrent writer before `read_seqretry()` succeeds.
5. Verify concurrent state machines with ThreadSanitizer (`-fsanitize=thread`) or CDSChecker/GenMC.

## 5. Verification Gate
- `gcc -std=c11 -O2 -Wall -Wextra -Werror -pthread -fsanitize=thread`
