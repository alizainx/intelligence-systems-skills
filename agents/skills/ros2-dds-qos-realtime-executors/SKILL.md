---
name: ros2-dds-qos-realtime-executors
id: ISS-158
token_budget: 800
chain_with: [hierarchical-autonomy-architecture, ipc-zero-copy-ringbuffers, rtos-rma-edf-schedulability]
description: "ROS 2 (`rclcpp`/`rclpy`) Lifecycle Managed Nodes, DDS QoS compatibility contracts, lock-free Intra-Process zero-copy comms, and deterministic real-time executors."
---
# `ros2-dds-qos-realtime-executors` (ISS-158)

## 1. Skill-Chain Routing (`O(1)` Hop)
- **Trigger**: ROS 2 (`rclcpp`/`rclpy`) Lifecycle Managed Nodes, DDS QoS compatibility contracts, lock-free Intra-Process zero-copy comms, and deterministic real-time executors.
- **Chain (`chain_with`)**: `hierarchical-autonomy-architecture` (ISS-131) -> `ipc-zero-copy-ringbuffers` (ISS-059) -> `rtos-rma-edf-schedulability` (ISS-069) (load via `agents/skill-graph.json`; max 3 skills/turn).

## 2. First-Principles Invariant
- DDS Request-vs-Offered QoS Compatibility Law: A ROS 2 subscription connects to a publisher iff Offered QoS $\succeq$ Requested QoS across all policies (`Reliable` pub matches `Reliable` or `BestEffort` sub, whereas `BestEffort` pub NEVER matches `Reliable` sub — silently dropping 100% of messages!); always use `SensorDataQoS` (`BestEffort, Volatile, KeepLast(1..5)`) for high-rate sensor streams and `Reliable` for commands/maps.

## 3. Fast-Pass Low-Token Protocol (Web & Coding Agents)
- Implement every production node as an `rclcpp_lifecycle::LifecycleNode` (`Unconfigured -> Inactive -> Active -> Finalized`) that pre-allocates all memory, TF buffers, and publishers inside `on_configure()` before entering the real-time `Active` loop.

## 4. Zero-Bug & Zero-Vulnerability Guards
1. Enable Intra-Process Communication (`use_intra_process_comms(true)`) inside `ComponentManager` containers and publish `std::unique_ptr<MsgT>` to achieve zero-copy pointer handoff without DDS serialization.
2. Separate high-rate control timer callbacks from blocking service/action callbacks using `MutuallyExclusiveCallbackGroup` bound to dedicated pinned real-time threads (`SCHED_FIFO`, `mlockall(MCL_CURRENT | MCL_FUTURE)`).
3. Always pass an explicit timeout duration (`tf_buffer->lookupTransform(target, source, stamp, 10ms)`) inside a `try / catch (const tf2::TransformException&)` block.
4. Configure DDS `DEADLINE` and `LIVELINESS` QoS policies on actuator command topics so hardware drivers automatically zero velocity if the upstream node stalls.
5. Verify zero dynamic heap allocations (`malloc` hook count == 0) inside the `Active` periodic control callback.

## 5. Verification Gate
- `g++ -std=c++20 -O2 -Wall -Wextra -Werror`
