---
name: rust-ownership-nostd
id: ISS-003
token_budget: 800
chain_with: [ownership-borrow-region-checkers, c-systems-kernel, arm-cortex-m-baremetal-cmsis]
description: "Rust 2021/2024 ownership, borrow-checker lifetimes, typestate APIs, zero-copy parsing, and freestanding `#![no_std]` systems code."
---
# `rust-ownership-nostd` (ISS-003)

## 1. Skill-Chain Routing (`O(1)` Hop)
- **Trigger**: Rust 2021/2024 ownership, borrow-checker lifetimes, typestate APIs, zero-copy parsing, and freestanding `#![no_std]` systems code.
- **Chain (`chain_with`)**: `ownership-borrow-region-checkers` (ISS-073) -> `c-systems-kernel` (ISS-001) -> `arm-cortex-m-baremetal-cmsis` (ISS-066) (load via `agents/skill-graph.json`; max 3 skills/turn).

## 2. First-Principles Invariant
- Hoare/Matsakis Affine Type Law: Encode state machines and hardware peripheral modes as zero-sized Typestate generics (`Peripheral<Unconfigured>` -> `Peripheral<Enabled>`) so invalid transitions fail at compile time.

## 3. Fast-Pass Low-Token Protocol (Web & Coding Agents)
- Design borrow-friendly data layouts using arena/slotmap indices (`u32` handles) instead of self-referential lifetimes (`Pin<Box<...>>`) to prevent borrow-checker churn.

## 4. Zero-Bug & Zero-Vulnerability Guards
1. Forbid `.unwrap()` and `.expect()` in library and kernel paths; propagate via `?` with domain-specific `#[non_exhaustive]` error enums.
2. Preceding every `unsafe` block, write a `// SAFETY:` proof verifying alignment, non-null, initialization, bounds, and aliasing invariants.
3. Use `#[repr(C)]` or `#[repr(transparent)]` on all FFI and MMIO structs and validate layout sizes with `const _: () = assert!(size_of::<T>() == N);`.
4. Prevent integer wrap in release builds by using `checked_add`, `saturating_sub`, or `wrapping_add` explicitly.
5. Never hold a `std::sync::MutexGuard` or non-`Send` state across an `.await` suspension point.

## 5. Verification Gate
- `cargo clippy --all-targets -- -D warnings && cargo test --all-targets`
