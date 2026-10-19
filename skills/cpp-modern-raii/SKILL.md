---
name: cpp-modern-raii
id: ISS-002
token_budget: 700
chain_with: [rust-ownership-nostd, c-systems-kernel, roofline-ilp-simd-optimization]
description: "Modern C++20/C++23 zero-cost abstractions, RAII ownership, constexpr invariants, std::span bounds safety, and lock-free atomics."
---
# `cpp-modern-raii` (ISS-002)

## 1. First-Principles Invariant
- Stroustrup Zero-Overhead & RAII Law: Every resource (memory, socket, mutex, GPU stream) is tied to a lexical stack object with a `noexcept` destructor and deleted copy operations (`= delete`).

## 2. Fast-Pass Low-Token Protocol (Web & Coding Agents)
- Prefer value semantics, `std::span<const T>`, and `std::expected<T, E>` over raw pointers or deep inheritance hierarchies; avoid RTTI and exceptions in real-time hot paths.

## 3. Zero-Bug & Zero-Vulnerability Guards
1. Enforce Rule of Zero/Five: mark single-argument constructors `explicit` and move constructors/assignments `noexcept`.
2. Replace raw pointer + length pairs with `std::span<T>` or `std::string_view` and validate lifetimes against dangling temporaries.
3. Evaluate lookup tables, bitmasks, and state-machine transitions at compile time via `consteval`/`constexpr` and `static_assert`.
4. Align cache-critical atomics with `alignas(std::hardware_destructive_interference_size)` (`64` bytes) to prevent false sharing.
5. Ban `std::shared_ptr` reference-count contention where unique ownership (`std::unique_ptr`) or arena indices suffice.

## 4. Verification Gate
- `g++ -std=c++20 -O2 -Wall -Wextra -Werror -Wpedantic -Wconversion -fno-exceptions -fsanitize=address,undefined`
