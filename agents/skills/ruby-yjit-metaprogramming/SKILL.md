---
name: ruby-yjit-metaprogramming
id: ISS-024
token_budget: 800
chain_with: [elixir-otp-supervision, python-deterministic-typing, sql-query-planner-acid]
description: "Ruby 3.3+ YJIT monomorphic call-site optimization, frozen string literals, Ractor isolation, and deterministic Enumerator pipelines."
---
# `ruby-yjit-metaprogramming` (ISS-024)

## 1. Skill-Chain Routing (`O(1)` Hop)
- **Trigger**: Ruby 3.3+ YJIT monomorphic call-site optimization, frozen string literals, Ractor isolation, and deterministic Enumerator pipelines.
- **Chain (`chain_with`)**: `elixir-otp-supervision` (ISS-034) -> `python-deterministic-typing` (ISS-021) -> `sql-query-planner-acid` (ISS-030) (load via `agents/skill-graph.json`; max 3 skills/turn).

## 2. First-Principles Invariant
- Matz Principle of Least Surprise + YJIT Law: Begin every file with `# frozen_string_literal: true` and keep method call sites monomorphic (`Data.define` immutable value objects) so YJIT compiles straight-line machine code.

## 3. Fast-Pass Low-Token Protocol (Web & Coding Agents)
- Stream large datasets lazily via `Enumerator::Lazy` and wrap external I/O in explicit timeouts (`Timeout` / socket read/write deadlines) with idempotent retry keys.

## 4. Zero-Bug & Zero-Vulnerability Guards
1. Forbid `eval`, `instance_eval` on untrusted strings, `Marshal.load` on untrusted bytes, and unescaped `system("...")` strings.
2. Pass shell arguments as an array (`system('git', 'diff', '--', path)`) to eliminate command injection completely.
3. Use `Data.define(:id, :amount)` (Ruby 3.2+) for immutable value objects instead of mutable hashes.
4. Rescue specific `StandardError` subclasses (`rescue IOError, Timeout::Error => e`) — never bare `rescue Exception`.
5. Prevent N+1 queries in ActiveRecord/Sequel via `.includes(...)` and strict loading (`strict_loading!`).

## 5. Verification Gate
- `ruby -wc && rspec --warnings`
