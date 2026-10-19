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
CODE = '#include <assert.h>\n#include <stdbool.h>\n#include <stddef.h>\n#include <stdint.h>\n#include <stdio.h>\n#include <stdbool.h>\n\ntypedef struct {\n    uint16_t cid;\n    uint16_t status_and_phase; /* Bit 0 is Phase Tag (P) */\n} nvme_cqe_t;\n\n/* Polls NVMe Completion Queue (CQ) entry using the hardware Phase Tag (P) inversion protocol:\n * Phase bit flips (1 -> 0 -> 1) on every full wrap around the CQ ring!\n */\nstatic bool nvme_cq_poll(const nvme_cqe_t *cq, size_t cq_len, size_t *inout_head, uint8_t *inout_expected_phase, uint16_t *out_cid) {\n    size_t h = *inout_head;\n    uint8_t exp_p = *inout_expected_phase;\n    uint16_t cqe_p = (uint16_t)(cq[h].status_and_phase & 1U);\n    if (cqe_p != exp_p) {\n        return false; /* Entry not yet written by NVMe controller DMA */\n    }\n    *out_cid = cq[h].cid;\n    h += 1U;\n    if (h == cq_len) {\n        h = 0U;\n        *inout_expected_phase = (uint8_t)(exp_p ^ 1U); /* Invert expected phase on wrap-around! */\n    }\n    *inout_head = h;\n    return true;\n}\n\nint main(void) {\n    nvme_cqe_t cq[2] = {{0}, {0}};\n    size_t head = 0U;\n    uint8_t phase = 1U;\n    uint16_t cid = 0U;\n\n    assert(!nvme_cq_poll(cq, 2U, &head, &phase, &cid));\n    cq[0].cid = 10U; cq[0].status_and_phase = 1U;\n    cq[1].cid = 11U; cq[1].status_and_phase = 1U;\n    assert(nvme_cq_poll(cq, 2U, &head, &phase, &cid) && cid == 10U);\n    assert(nvme_cq_poll(cq, 2U, &head, &phase, &cid) && cid == 11U);\n    /* Head wrapped to 0, expected phase flipped to 0! Old phase=1 entry at cq[0] must NOT be re-consumed! */\n    assert(head == 0U && phase == 0U);\n    assert(!nvme_cq_poll(cq, 2U, &head, &phase, &cid));\n    /* Controller writes new completion at slot 0 with inverted phase=0 */\n    cq[0].cid = 12U; cq[0].status_and_phase = 0U;\n    assert(nvme_cq_poll(cq, 2U, &head, &phase, &cid) && cid == 12U);\n    puts("OS NVME COMPLETION QUEUE PHASE-BIT WRAP PROTOCOL VERIFIED");\n    return 0;\n}\n'
with tempfile.TemporaryDirectory() as tmp:
    p = Path(tmp) / "nvme.c"
    p.write_text(CODE)
    subprocess.run(["gcc", "-std=c11", "-O2", "-Wall", "-Wextra", "-Werror", "-Wconversion", "-fanalyzer", *SAN, str(p), "-o", str(p.with_suffix(""))], check=True)
    subprocess.run([str(p.with_suffix(""))], check=True)
if not SAN:
    print("PARTIALLY VERIFIED: ASan/UBSan runtime not installed; built and ran without sanitizers")
