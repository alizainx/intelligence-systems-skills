# Concept demo: every architecture must implement the full HAL contract; no arch-specific leakage upward.
REQUIRED = {"early_init", "irq_enable", "irq_disable", "tlb_flush", "context_switch"}
arch = {"x86_64": REQUIRED | {"cr3_write"}, "aarch64": REQUIRED | {"ttbr_write"}, "riscv64": REQUIRED | {"satp_write"}}
assert all(REQUIRED <= ops for ops in arch.values())
common = set.intersection(*arch.values())
assert common == REQUIRED                        # the portable surface is exactly the contract
print("OK")
