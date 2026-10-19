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
CODE = '#include <assert.h>\n#include <stdbool.h>\n#include <stddef.h>\n#include <stdint.h>\n#include <stdio.h>\n#include <stdbool.h>\n\n#define PTE_PRESENT (1U << 0U)\n#define PTE_WRITABLE (1U << 1U)\n#define PTE_COW     (1U << 9U)\n\ntypedef struct {\n    uint32_t refcount[16];\n    uint32_t pte_flags[4];\n    uint8_t  pTE_frame[4];\n} cow_vmm_t;\n\n/* Handles a Write Page Fault on a Copy-on-Write (CoW) page:\n * - If refcount > 1: allocate a fresh frame, decrement old frame refcount, map new frame RW.\n * - If refcount == 1: simply promote existing frame to PTE_WRITABLE and clear PTE_COW!\n */\nstatic int vmm_handle_cow_fault(cow_vmm_t *vmm, size_t vpn, uint8_t fresh_frame) {\n    if (!vmm || vpn >= 4U || fresh_frame >= 16U) return -1;\n    uint32_t flags = vmm->pte_flags[vpn];\n    if ((flags & PTE_PRESENT) == 0U || (flags & PTE_COW) == 0U) return -2;\n    uint8_t old_frame = vmm->pTE_frame[vpn];\n    assert(vmm->refcount[old_frame] >= 1U);\n    if (vmm->refcount[old_frame] > 1U) {\n        vmm->refcount[old_frame] -= 1U;\n        vmm->pTE_frame[vpn] = fresh_frame;\n        vmm->refcount[fresh_frame] = 1U;\n    }\n    vmm->pte_flags[vpn] = (flags & ~PTE_COW) | PTE_WRITABLE;\n    return 0;\n}\n\nint main(void) {\n    cow_vmm_t vmm = {0};\n    /* Parent (vpn 0) and Child (vpn 1) share physical frame 5 after fork() */\n    vmm.pTE_frame[0] = 5U; vmm.pte_flags[0] = PTE_PRESENT | PTE_COW;\n    vmm.pTE_frame[1] = 5U; vmm.pte_flags[1] = PTE_PRESENT | PTE_COW;\n    vmm.refcount[5] = 2U;\n\n    /* Child writes to vpn 1 -> copies to frame 6, frame 5 refcount drops to 1 */\n    assert(vmm_handle_cow_fault(&vmm, 1U, 6U) == 0);\n    assert(vmm.pTE_frame[1] == 6U && (vmm.pte_flags[1] & PTE_WRITABLE) != 0U && vmm.refcount[5] == 1U);\n\n    /* Parent writes to vpn 0 -> refcount[5] is now 1, so frame 5 is promoted in-place to RW! */\n    assert(vmm_handle_cow_fault(&vmm, 0U, 7U) == 0);\n    assert(vmm.pTE_frame[0] == 5U && (vmm.pte_flags[0] & PTE_WRITABLE) != 0U && vmm.refcount[5] == 1U);\n    puts("OS VMM COPY-ON-WRITE (CoW) PAGE FAULT HANDLER VERIFIED");\n    return 0;\n}\n'
with tempfile.TemporaryDirectory() as tmp:
    p = Path(tmp) / "cow.c"
    p.write_text(CODE)
    subprocess.run(["gcc", "-std=c11", "-O2", "-Wall", "-Wextra", "-Werror", "-Wconversion", "-fanalyzer", *SAN, str(p), "-o", str(p.with_suffix(""))], check=True)
    subprocess.run([str(p.with_suffix(""))], check=True)
if not SAN:
    print("PARTIALLY VERIFIED: ASan/UBSan runtime not installed; built and ran without sanitizers")
