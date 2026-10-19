---
name: distributed-tracing-ebpf-flamegraphs
id: ISS-169
token_budget: 800
chain_with: [linux-kernel-modules-ebpf-lsm, grpc-http3-backpressure-load-shedding, roofline-ilp-simd-optimization]
description: "OpenTelemetry W3C `traceparent` context propagation, HDR Histogram tail-latency (`p99`/`p99.9`) analysis, tail-based sampling, and CPU/off-CPU FlameGraphs."
---
# `distributed-tracing-ebpf-flamegraphs` (ISS-169)

## 1. Skill-Chain Routing (`O(1)` Hop)
- **Trigger**: OpenTelemetry W3C `traceparent` context propagation, HDR Histogram tail-latency (`p99`/`p99.9`) analysis, tail-based sampling, and CPU/off-CPU FlameGraphs.
- **Chain (`chain_with`)**: `linux-kernel-modules-ebpf-lsm` (ISS-062) -> `grpc-http3-backpressure-load-shedding` (ISS-167) -> `roofline-ilp-simd-optimization` (ISS-199) (load via `agents/skill-graph.json`; max 3 skills/turn).

## 2. First-Principles Invariant
- Gil Tene Coordinated-Omission & Percentile-Aggregation Law: Never average percentiles across instances or time windows (`mean(p99)` is mathematically invalid) and never measure latency purely from closed-loop load generators that pause sending while waiting for a stalled response (`Coordinated Omission`); aggregate mergeable HDR Histograms / DDSketches across shards and correct benchmarks for expected arrival schedule $t_{\text{scheduled}}$.

## 3. Fast-Pass Low-Token Protocol (Web & Coding Agents)
- Propagate W3C `traceparent` (`00-<128b-trace-id>-<64b-span-id>-<flags>`) across every HTTP, gRPC, Kafka/queue header, and async thread-pool boundary.

## 4. Zero-Bug & Zero-Vulnerability Guards
1. Bound metric label cardinality strictly (`< 1,000` unique series per metric): NEVER put unbounded `user_id`, `request_id`, `email`, `ip_address`, or raw URL paths into Prometheus/OpenTelemetry metric labels (put high-cardinality attributes into Trace Spans or structured logs instead).
2. Use Tail-Based Sampling in the collector to retain 100% of traces containing errors (`status == ERROR`), high latency (`duration > p99`), or explicit debug flags, while downsampling healthy `200 OK` traces to `1-5%`.
3. Pair On-CPU PMU cycle profiling (`perf record -F 99 -g`) with Off-CPU scheduler tracepoints (`sched:sched_switch` / `sched:sched_wakeup`) to see both CPU hotspots and lock/I/O blocking stalls.
4. Emit structured JSON logs containing `trace_id`, `span_id`, `service`, `level`, and monotonic `ts` with non-blocking ringbuffer sinks.
5. Verify zero context-propagation breaks across async/coroutine worker handoffs.

## 5. Verification Gate
- `python3 -c 'import math; ...'`
