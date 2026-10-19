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
CODE = '#include <assert.h>\n#include <stddef.h>\n#include <stdint.h>\n#include <stdio.h>\n#include <stdbool.h>\n\ntypedef struct {\n    uint32_t tid;\n    uint32_t weight;\n    uint64_t vruntime_ns;\n    bool runnable;\n} cfs_task_t;\n\n/* Picks runnable task with minimum virtual runtime (CFS fairness invariant)\n * and advances its vruntime by delta_exec * (NICE_0_WEIGHT / weight).\n */\nstatic int cfs_schedule_tick(cfs_task_t *tasks, size_t n, uint64_t delta_ns, uint32_t *out_tid) {\n    size_t best_idx = n;\n    for (size_t i = 0U; i < n; ++i) {\n        if (tasks[i].runnable && (best_idx == n || tasks[i].vruntime_ns < tasks[best_idx].vruntime_ns)) {\n            best_idx = i;\n        }\n    }\n    if (best_idx == n) return -1;\n    *out_tid = tasks[best_idx].tid;\n    tasks[best_idx].vruntime_ns += (delta_ns * 1024ULL) / (uint64_t)tasks[best_idx].weight;\n    return 0;\n}\n\nint main(void) {\n    cfs_task_t runq[2] = {\n        {.tid = 1U, .weight = 1024U, .vruntime_ns = 0ULL, .runnable = true},\n        {.tid = 2U, .weight = 2048U, .vruntime_ns = 0ULL, .runnable = true} /* 2x weight -> vruntime grows half as fast */\n    };\n    uint32_t picked = 0U;\n    uint32_t count_t1 = 0U, count_t2 = 0U;\n    for (int step = 0; step < 30; ++step) {\n        assert(cfs_schedule_tick(runq, 2U, 1000ULL, &picked) == 0);\n        if (picked == 1U) count_t1++;\n        if (picked == 2U) count_t2++;\n    }\n    /* Task 2 (weight 2048) must receive exactly 2x CPU slices (20 vs 10) as Task 1 (weight 1024)! */\n    assert(count_t1 == 10U && count_t2 == 20U);\n    puts("OS CFS PROPORTIONAL-SHARE SCHEDULER VERIFIED (20:10 slice ratio)");\n    return 0;\n}\n'
with tempfile.TemporaryDirectory() as tmp:
    p = Path(tmp) / "sched.c"
    p.write_text(CODE)
    subprocess.run(["gcc", "-std=c11", "-O2", "-Wall", "-Wextra", "-Werror", "-Wconversion", "-fanalyzer", *SAN, str(p), "-o", str(p.with_suffix(""))], check=True)
    subprocess.run([str(p.with_suffix(""))], check=True)
if not SAN:
    print("PARTIALLY VERIFIED: ASan/UBSan runtime not installed; built and ran without sanitizers")
