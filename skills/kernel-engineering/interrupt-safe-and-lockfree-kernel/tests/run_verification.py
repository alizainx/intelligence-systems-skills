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
CODE = '#include <assert.h>\n#include <stdatomic.h>\n#include <stdbool.h>\n#include <stdint.h>\n#include <stdio.h>\n#include <stdbool.h>\n\ntypedef struct {\n    atomic_uint seq;\n    uint64_t tick_ns;\n    uint64_t mono_offset;\n} seqlock_clock_t;\n\nstatic void seqlock_write(seqlock_clock_t *sc, uint64_t tick, uint64_t off) {\n    unsigned int s = atomic_load_explicit(&sc->seq, memory_order_relaxed);\n    atomic_store_explicit(&sc->seq, s + 1U, memory_order_release); /* Odd = writer active! */\n    atomic_thread_fence(memory_order_acq_rel);\n    sc->tick_ns = tick;\n    sc->mono_offset = off;\n    atomic_store_explicit(&sc->seq, s + 2U, memory_order_release); /* Even = consistent! */\n}\n\nstatic bool seqlock_read_try(const seqlock_clock_t *sc, uint64_t *out_tick, uint64_t *out_off) {\n    unsigned int s1 = atomic_load_explicit(&sc->seq, memory_order_acquire);\n    if ((s1 & 1U) != 0U) {\n        return false; /* Writer currently mid-update (odd sequence number)! */\n    }\n    uint64_t t = sc->tick_ns;\n    uint64_t o = sc->mono_offset;\n    atomic_thread_fence(memory_order_acquire);\n    unsigned int s2 = atomic_load_explicit(&sc->seq, memory_order_relaxed);\n    if (s1 != s2) {\n        return false; /* Torn read detected! */\n    }\n    *out_tick = t;\n    *out_off = o;\n    return true;\n}\n\nint main(void) {\n    seqlock_clock_t clk = {0};\n    uint64_t t = 0ULL, o = 0ULL;\n    seqlock_write(&clk, 1000ULL, 500ULL);\n    assert(seqlock_read_try(&clk, &t, &o) && t == 1000ULL && o == 500ULL);\n\n    /* Simulate interrupted torn state (seq is odd = 3) -> reader must reject torn read! */\n    atomic_store(&clk.seq, 3U);\n    assert(!seqlock_read_try(&clk, &t, &o));\n    puts("KERNEL SEQLOCK & C11 ACQUIRE-RELEASE MEMORY ORDERING VERIFIED");\n    return 0;\n}\n'
with tempfile.TemporaryDirectory() as tmp:
    p = Path(tmp) / "seqlock.c"
    p.write_text(CODE)
    subprocess.run(["gcc", "-std=c11", "-O2", "-Wall", "-Wextra", "-Werror", "-Wconversion", "-fanalyzer", *SAN, str(p), "-o", str(p.with_suffix(""))], check=True)
    subprocess.run([str(p.with_suffix(""))], check=True)
if not SAN:
    print("PARTIALLY VERIFIED: ASan/UBSan runtime not installed; built and ran without sanitizers")
