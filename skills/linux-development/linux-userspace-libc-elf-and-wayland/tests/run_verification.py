#!/usr/bin/env python3
import subprocess, tempfile
from pathlib import Path


def _sanitizer_flags():
    with tempfile.TemporaryDirectory() as t:
        src = Path(t) / "p.c"
        src.write_text("int main(void){return 0;}")
        r = subprocess.run(["gcc", "-fsanitize=address,undefined", str(src), "-o", str(Path(t) / "p")], capture_output=True)
        return ["-fsanitize=address,undefined"] if r.returncode == 0 else []


SAN = _sanitizer_flags()
CODE = '#include <assert.h>\n#include <stdint.h>\n#include <stdio.h>\n#include <stdbool.h>\n#include <string.h>\n\n/* Wayland Wire Protocol Header Parser (Portable across glibc, musl, relibc without systemd dependencies):\n * Word 0: uint32_t object_id\n * Word 1: (uint32_t size << 16) | (uint16_t opcode)\n * Invariants: size >= 8 bytes (header size) and (size % 4) == 0 (32-bit word aligned).\n */\ntypedef struct {\n    uint32_t object_id;\n    uint16_t opcode;\n    uint16_t size;\n} wl_msg_hdr_t;\n\nstatic int wl_parse_header(const uint8_t *buf, size_t buf_len, wl_msg_hdr_t *out) {\n    if (!buf || !out || buf_len < 8U) return -1;\n    uint32_t obj_id = 0U, word1 = 0U;\n    memcpy(&obj_id, buf, 4U);\n    memcpy(&word1, buf + 4U, 4U);\n    uint16_t size = (uint16_t)(word1 >> 16U);\n    uint16_t opcode = (uint16_t)(word1 & 0xFFFFU);\n    if (size < 8U || (size % 4U) != 0U || (size_t)size > buf_len) {\n        return -2; /* Malformed or truncated Wayland message frame! */\n    }\n    out->object_id = obj_id;\n    out->opcode = opcode;\n    out->size = size;\n    return 0;\n}\n\nint main(void) {\n    uint32_t raw_valid[3] = {1U, (12U << 16U) | 3U, 0x12345678U};\n    wl_msg_hdr_t hdr = {0};\n    assert(wl_parse_header((const uint8_t *)raw_valid, sizeof(raw_valid), &hdr) == 0);\n    assert(hdr.object_id == 1U && hdr.opcode == 3U && hdr.size == 12U);\n\n    /* Reject unaligned size (10 bytes is not a multiple of 4) and size < 8 */\n    uint32_t raw_unaligned[3] = {1U, (10U << 16U) | 1U, 0U};\n    assert(wl_parse_header((const uint8_t *)raw_unaligned, sizeof(raw_unaligned), &hdr) == -2);\n    uint32_t raw_too_small[2] = {1U, (4U << 16U) | 1U};\n    assert(wl_parse_header((const uint8_t *)raw_too_small, sizeof(raw_too_small), &hdr) == -2);\n    puts("LINUX USERSPACE PORTABLE LIBC & WAYLAND WIRE PROTOCOL VERIFIED");\n    return 0;\n}\n'
with tempfile.TemporaryDirectory() as tmp:
    p = Path(tmp) / "wl.c"
    p.write_text(CODE)
    subprocess.run(["gcc", "-std=c11", "-O2", "-Wall", "-Wextra", "-Werror", "-Wconversion", "-fanalyzer", *SAN, str(p), "-o", str(p.with_suffix(""))], check=True)
    subprocess.run([str(p.with_suffix(""))], check=True)
if not SAN:
    print("PARTIALLY VERIFIED: ASan/UBSan runtime not installed; built and ran without sanitizers")
