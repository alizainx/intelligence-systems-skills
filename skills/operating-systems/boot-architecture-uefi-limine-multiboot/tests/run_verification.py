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
CODE = '#include <assert.h>\n#include <stddef.h>\n#include <stdint.h>\n#include <stdio.h>\n#include <stdbool.h>\n\n#define MEM_USABLE   1U\n#define MEM_RESERVED 2U\n\ntypedef struct {\n    uint64_t base;\n    uint64_t length;\n    uint32_t type;\n} boot_mmap_entry_t;\n\n/* Sanitizes overlapping E820/UEFI memory map intervals:\n * If a [base, base+len) range overlaps any MEM_RESERVED region, it MUST NOT be allocated as usable RAM!\n */\nstatic bool boot_range_is_strictly_usable(const boot_mmap_entry_t *map, size_t n, uint64_t req_base, uint64_t req_len) {\n    if (!map || req_len == 0ULL || req_base > UINT64_MAX - req_len) return false;\n    uint64_t req_end = req_base + req_len;\n    bool covered_by_usable = false;\n    for (size_t i = 0U; i < n; ++i) {\n        uint64_t e_start = map[i].base;\n        uint64_t e_end = e_start + map[i].length;\n        bool overlaps = (req_base < e_end) && (req_end > e_start);\n        if (overlaps && map[i].type != MEM_USABLE) {\n            return false; /* Reserved/ACPI region takes strict precedence! */\n        }\n        if (map[i].type == MEM_USABLE && req_base >= e_start && req_end <= e_end) {\n            covered_by_usable = true;\n        }\n    }\n    return covered_by_usable;\n}\n\nint main(void) {\n    boot_mmap_entry_t e820[2] = {\n        {.base = 0x100000ULL, .length = 0x800000ULL, .type = MEM_USABLE},\n        {.base = 0x400000ULL, .length = 0x010000ULL, .type = MEM_RESERVED} /* Overlapping firmware hole! */\n    };\n    assert(boot_range_is_strictly_usable(e820, 2U, 0x100000ULL, 0x200000ULL) == true);\n    assert(boot_range_is_strictly_usable(e820, 2U, 0x3F0000ULL, 0x020000ULL) == false);\n    puts("BOOT E820/UEFI MEMORY MAP OVERLAP SANITIZER VERIFIED");\n    return 0;\n}\n'
with tempfile.TemporaryDirectory() as tmp:
    p = Path(tmp) / "boot.c"
    p.write_text(CODE)
    subprocess.run(["gcc", "-std=c11", "-O2", "-Wall", "-Wextra", "-Werror", "-Wconversion", "-fanalyzer", *SAN, str(p), "-o", str(p.with_suffix(""))], check=True)
    subprocess.run([str(p.with_suffix(""))], check=True)
if not SAN:
    print("PARTIALLY VERIFIED: ASan/UBSan runtime not installed; built and ran without sanitizers")
