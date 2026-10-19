---
name: linux-kernel-modules-ebpf-lsm
id: ISS-062
token_budget: 800
chain_with: [interrupt-safe-lockfree-rcu, seccomp-landlock-namespace-jails, distributed-tracing-ebpf-flamegraphs]
description: "Linux loadable kernel modules (LKM), CO-RE eBPF programs (tracepoints, kprobes, XDP, LSM hooks), verifier bounds proofs, and ringbuf telemetry."
---
# `linux-kernel-modules-ebpf-lsm` (ISS-062)

## 1. Skill-Chain Routing (`O(1)` Hop)
- **Trigger**: Linux loadable kernel modules (LKM), CO-RE eBPF programs (tracepoints, kprobes, XDP, LSM hooks), verifier bounds proofs, and ringbuf telemetry.
- **Chain (`chain_with`)**: `interrupt-safe-lockfree-rcu` (ISS-057) -> `seccomp-landlock-namespace-jails` (ISS-098) -> `distributed-tracing-ebpf-flamegraphs` (ISS-169) (load via `agents/skill-graph.json`; max 3 skills/turn).

## 2. First-Principles Invariant
- eBPF Verifier Bounds Law: Every eBPF loop must be statically bounded (`bpf_for` or bounded counter `< MAX_ITERS`), every map lookup pointer (`bpf_map_lookup_elem`) must be explicitly NULL-checked before dereference, and every packet pointer (`data + offset <= data_end`) must be range-checked before read.

## 3. Fast-Pass Low-Token Protocol (Web & Coding Agents)
- Compile CO-RE eBPF programs once against `vmlinux.h` (`BPF_CORE_READ(task, mm, pgd)`) and stream telemetry to user space via lockless `BPF_MAP_TYPE_RINGBUF` instead of legacy `perf_event_array`.

## 4. Zero-Bug & Zero-Vulnerability Guards
1. Keep eBPF stack frame usage strictly `<= 512 bytes`; allocate larger scratch structures in a `BPF_MAP_TYPE_PERCPU_ARRAY`.
2. In XDP fastpath filters (`XDP_DROP`, `XDP_PASS`, `XDP_REDIRECT`), re-verify `data + sizeof(*hdr) <= data_end` after every `bpf_xdp_adjust_head()`.
3. In LKM `module_exit()`, unregister netfilter/kprobe/char-device hooks FIRST, wait for RCU/workqueue completion (`rcu_barrier()`, `cancel_work_sync()`), and free memory LAST.
4. Use `BPF_PROG_TYPE_LSM` hooks (`file_open`, `bprm_check_security`, `socket_connect`) for low-overhead mandatory access control.
5. Verify eBPF bytecode acceptance via `bpftool prog load` or kernel verifier trace logs.

## 5. Verification Gate
- `clang -O2 -g -target bpf -Wall -Wextra -Werror -c prog.bpf.c`
