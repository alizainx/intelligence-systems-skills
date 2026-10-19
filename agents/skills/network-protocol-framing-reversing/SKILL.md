---
name: network-protocol-framing-reversing
id: ISS-086
token_budget: 800
chain_with: [length-prefixed-binary-parsers, frida-pin-dynamic-instrumentation, elf-pe-macho-binary-triage]
description: "Proprietary binary & encrypted network protocol reverse engineering, length/TLV/varint framing inference, state-machine reconstruction, and Wireshark dissectors."
---
# `network-protocol-framing-reversing` (ISS-086)

## 1. Skill-Chain Routing (`O(1)` Hop)
- **Trigger**: Proprietary binary & encrypted network protocol reverse engineering, length/TLV/varint framing inference, state-machine reconstruction, and Wireshark dissectors.
- **Chain (`chain_with`)**: `length-prefixed-binary-parsers` (ISS-095) -> `frida-pin-dynamic-instrumentation` (ISS-084) -> `elf-pe-macho-binary-triage` (ISS-081) (load via `agents/skill-graph.json`; max 3 skills/turn).

## 2. First-Principles Invariant
- Framing & Entropy Partition Law: Partition captured packet streams by byte-position variance and Shannon entropy: constant bytes are magic/version headers, monotonic bytes are sequence counters/timestamps, bytes correlated with `packet_len - offset` are length fields, and uniform high-entropy (`~8.0` bits/byte) regions are compressed or encrypted payloads.

## 3. Fast-Pass Low-Token Protocol (Web & Coding Agents)
- Trace the binary's `recv()`/`read()` buffer directly via dataflow taint or hardware watchpoints to recover the exact parser state machine (`switch (opcode)`) and CRC/checksum polynomial.

## 4. Zero-Bug & Zero-Vulnerability Guards
1. Distinguish stream framing strategies: Length-Prefixed (`u16`/`u32` BE/LE, protobuf `LEB128` varint), Delimiter-Framed (`\r\n`, SLIP/COBS `0x00`), or TLV (`Type-Length-Value`).
2. Identify CRC algorithms (`CRC-16-CCITT`, `CRC-32C`) and AEAD tags (`16-byte` AES-GCM/ChaCha20-Poly1305 trailers) by testing differential bit-flips or locating lookup tables (`0xedb88320`, `0x82f63b78`) in the binary.
3. Construct a deterministic grammar/schema and verify it by parsing 100% of captured PCAP frames with zero unparsed trailing bytes.
4. Audit reconstructed protocol state machines for authentication-bypass state skips, replay attacks, and integer-overflow length fields.
5. Generate a clean, bounds-checked reference parser or Wireshark/Scapy dissector for regression testing.

## 5. Verification Gate
- `python3 -c 'import struct; ...'`
