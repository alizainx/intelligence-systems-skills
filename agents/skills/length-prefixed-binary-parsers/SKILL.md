---
name: length-prefixed-binary-parsers
id: ISS-095
token_budget: 800
chain_with: [zero-injection-context-parsers, spatial-temporal-memory-mitigations, libfuzzer-afl-sanitizer-harnesses]
description: "Hardened zero-copy binary protocol & file format parsers (cursor readers, TLV bounds, varint caps, recursion limits, and state validation)."
---
# `length-prefixed-binary-parsers` (ISS-095)

## 1. Skill-Chain Routing (`O(1)` Hop)
- **Trigger**: Hardened zero-copy binary protocol & file format parsers (cursor readers, TLV bounds, varint caps, recursion limits, and state validation).
- **Chain (`chain_with`)**: `zero-injection-context-parsers` (ISS-093) -> `spatial-temporal-memory-mitigations` (ISS-092) -> `libfuzzer-afl-sanitizer-harnesses` (ISS-096) (load via `agents/skill-graph.json`; max 3 skills/turn).

## 2. First-Principles Invariant
- Forward-Only Cursor Invariant: Wrap every untrusted byte slice in a cursor struct (`struct Reader { const uint8_t *buf; size_t len; size_t pos; }`) where every read primitive (`read_u32_be`, `read_slice(n)`) checks `if (n > r->len - r->pos) return ERR_EOF;` BEFORE advancing `r->pos += n`.

## 3. Fast-Pass Low-Token Protocol (Web & Coding Agents)
- Validate semantic header invariants (magic bytes, supported version, `payload_len <= MAX_FRAME_BYTES`) before allocating any dynamic memory; never size a `malloc(declared_len)` purely from an untrusted header field if `declared_len > remaining_wire_bytes`.

## 4. Zero-Bug & Zero-Vulnerability Guards
1. Cap `LEB128` / protobuf varint decoding loops strictly to `<= 10` bytes (for 64-bit integers) and reject overlong encodings or shift overflows (`shift >= 64`).
2. Prevent pointer-offset cycles in offset-based formats (ELF, PE, TIFF, PDF, DNS compression pointers) by requiring forward offsets or tracking visited offsets with a bounded hop counter (`hops <= 64`).
3. Enforce a hard recursion depth limit (`depth <= 64`) and total output expansion ratio (`decompressed_bytes <= 16 * compressed_bytes`, capped at `MAX_OUTPUT`) on nested/compressed containers.
4. Check that `r->pos == r->len` at frame completion when trailing garbage bytes are disallowed by the protocol spec (`canonical encoding`).
5. Fuzz every binary parser entry point with `LLVMFuzzerTestOneInput` under `ASan + UBSan`.

## 5. Verification Gate
- `gcc -std=c11 -O2 -Wall -Wextra -Werror -fsanitize=address,undefined`
