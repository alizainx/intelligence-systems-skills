---
name: rtos-rma-edf-schedulability
id: ISS-069
token_budget: 800
chain_with: [arm-cortex-m-baremetal-cmsis, smp-scheduler-cfs-eevdf, iso26262-asil-fmea-fault-watchdogs]
description: "Real-Time Operating Systems (FreeRTOS/Zephyr/ThreadX), Rate-Monotonic & Response-Time Analysis (RTA), Priority Inheritance mutexes, and zero-jitter tasks."
---
# `rtos-rma-edf-schedulability` (ISS-069)

## 1. Skill-Chain Routing (`O(1)` Hop)
- **Trigger**: Real-Time Operating Systems (FreeRTOS/Zephyr/ThreadX), Rate-Monotonic & Response-Time Analysis (RTA), Priority Inheritance mutexes, and zero-jitter tasks.
- **Chain (`chain_with`)**: `arm-cortex-m-baremetal-cmsis` (ISS-066) -> `smp-scheduler-cfs-eevdf` (ISS-054) -> `iso26262-asil-fmea-fault-watchdogs` (ISS-160) (load via `agents/skill-graph.json`; max 3 skills/turn).

## 2. First-Principles Invariant
- Liu-Layland & Exact RTA Schedulability Law: A periodic task set $\{\tau_i = (C_i, T_i, D_i)\}$ with $D_i \le T_i$ is schedulable under fixed-priority preemptive scheduling iff every task's smallest positive fixed point $R_i^{(k+1)} = C_i + B_i + \sum_{j \in hp(i)} \lceil R_i^{(k)} / T_j \rceil C_j$ satisfies $R_i \le D_i$, where $B_i$ is the maximum priority-inheritance blocking time.

## 3. Fast-Pass Low-Token Protocol (Web & Coding Agents)
- Execute periodic control loops using `vTaskDelayUntil(&last_wake, period_ticks)` (absolute deadline wake) — never relative `vTaskDelay(period_ticks)` which accumulates phase drift.

## 4. Zero-Bug & Zero-Vulnerability Guards
1. Use static allocation (`xTaskCreateStatic`, `xQueueCreateStatic`) exclusively after scheduler start (`vTaskStartScheduler()`) to guarantee zero heap fragmentation and deterministic `O(1)` memory bounds.
2. Protect shared resources across tasks using Priority Inheritance Mutexes (`xSemaphoreCreateMutex`) — never binary semaphores which suffer unbounded priority inversion.
3. Inside ISRs, call only `*FromISR` API variants (`xQueueSendFromISR(..., &pxHigherPriorityTaskWoken)`) followed by `portYIELD_FROM_ISR(pxHigherPriorityTaskWoken)`.
4. Enable stack-overflow checking (`configCHECK_FOR_STACK_OVERFLOW = 2`) and size task stacks with `>= 25%` safety margin above measured high-water mark.
5. Verify schedulability mathematically via exact Response-Time Analysis before deploying task priorities.

## 5. Verification Gate
- `python3 -c 'import math; ...' && gcc -std=c11 -O2 -Wall -Wextra -Werror`
