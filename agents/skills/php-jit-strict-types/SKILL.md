---
name: php-jit-strict-types
id: ISS-025
token_budget: 800
chain_with: [sql-query-planner-acid, zero-injection-context-parsers, typescript-sound-types]
description: "PHP 8.3+ `declare(strict_types=1)`, `readonly class` DTOs, backed enums, PDO prepared statements, and Fiber/OPcache optimization."
---
# `php-jit-strict-types` (ISS-025)

## 1. Skill-Chain Routing (`O(1)` Hop)
- **Trigger**: PHP 8.3+ `declare(strict_types=1)`, `readonly class` DTOs, backed enums, PDO prepared statements, and Fiber/OPcache optimization.
- **Chain (`chain_with`)**: `sql-query-planner-acid` (ISS-030) -> `zero-injection-context-parsers` (ISS-093) -> `typescript-sound-types` (ISS-023) (load via `agents/skill-graph.json`; max 3 skills/turn).

## 2. First-Principles Invariant
- Strict-Type & Immutable DTO Law: Start every `.php` file with `<?php declare(strict_types=1);` and encapsulate inputs in `final readonly class` objects with constructor property promotion.

## 3. Fast-Pass Low-Token Protocol (Web & Coding Agents)
- Execute 100% of SQL queries via `PDO` with `PDO::ATTR_EMULATE_PREPARES => false` and `PDO::ATTR_ERRMODE => PDO::ERRMODE_EXCEPTION`.

## 4. Zero-Bug & Zero-Vulnerability Guards
1. Ban `extract()`, `eval()`, `unserialize($untrusted)`, loose `==` comparisons (`in_array(..., true)` strictly required), and `$$var` variable variables.
2. Escape all HTML/attribute/JS contexts explicitly (`htmlspecialchars($val, ENT_QUOTES | ENT_SUBSTITUTE, 'UTF-8')`).
3. Hash passwords with `password_hash($pw, PASSWORD_ARGON2ID)` and compare tokens via `hash_equals($expected, $actual)`.
4. Use `JsonException` (`json_decode($raw, true, 512, JSON_THROW_ON_ERROR)`) to catch malformed payloads deterministically.
5. Verify type coverage at PHPStan Level 9 (`max`) with zero baseline suppressions.

## 5. Verification Gate
- `php -l && phpstan analyse --level=max`
