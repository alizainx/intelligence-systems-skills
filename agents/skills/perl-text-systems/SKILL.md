---
name: perl-text-systems
id: ISS-027
token_budget: 800
chain_with: [bash-posix-hardened, zero-injection-context-parsers, python-deterministic-typing]
description: "Modern Perl 5.38+ (`use v5.38; use strict; use warnings;`), taint mode (`-T`), 3-arg `open`, lexical subroutines, and regex DFA bounds."
---
# `perl-text-systems` (ISS-027)

## 1. Skill-Chain Routing (`O(1)` Hop)
- **Trigger**: Modern Perl 5.38+ (`use v5.38; use strict; use warnings;`), taint mode (`-T`), 3-arg `open`, lexical subroutines, and regex DFA bounds.
- **Chain (`chain_with`)**: `bash-posix-hardened` (ISS-028) -> `zero-injection-context-parsers` (ISS-093) -> `python-deterministic-typing` (ISS-021) (load via `agents/skill-graph.json`; max 3 skills/turn).

## 2. First-Principles Invariant
- Wall Lexical-Discipline Law: Enable `use v5.36; use strict; use warnings; use autodie;` (or explicit return checks) with subroutine signatures and lexical filehandles (`open my $fh, '<:encoding(UTF-8)', $path`).

## 3. Fast-Pass Low-Token Protocol (Web & Coding Agents)
- Eliminate shell invocation in `open` and `system` by using multi-argument list forms (`system($cmd, @args)`) and atomic regex groups (`(?>...)`, `*+`) to prevent ReDoS.

## 4. Zero-Bug & Zero-Vulnerability Guards
1. Forbid 2-argument `open(FH, $file)` and bareword filehandles; always use 3-argument `open my $fh, '<', $path`.
2. Enable taint mode (`perl -T`) for privilege-boundary scripts and untaint only via anchored allowlist regexes (`\A([a-zA-Z0-9_.-]+)\z`).
3. Localize global punctuation variables (`local $/;`, `local $@;`) inside inner blocks before modification.
4. Use `Try::Tiny` or `builtin::try` (5.38+) so `$@` clobbering during destructor cleanup cannot mask exceptions.
5. Check syntax and policy compliance via `perl -c -T` and `perlcritic --brutal`.

## 5. Verification Gate
- `perl -Mstrict -Mwarnings -c`
