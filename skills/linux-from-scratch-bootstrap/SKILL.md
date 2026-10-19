---
name: linux-from-scratch-bootstrap
id: ISS-061
token_budget: 700
chain_with: [musl-glibc-relibc-elf-abi, immutable-os-init-containers, hermetic-bazel-nix-ci-pipelines]
description: "Cross-toolchain bootstrapping (`binutils` -> Stage-1 `gcc` -> `linux-headers` -> `glibc`/`musl` -> Stage-2 `gcc`), sysroot isolation, and initramfs."
---
# `linux-from-scratch-bootstrap` (ISS-061)

## 1. First-Principles Invariant
- Sysroot Hermeticity Law: Every Stage-1/Stage-2 cross-compilation step must bind `--with-sysroot=$LFS` and `--with-build-sysroot=$LFS` while poisoning host `/usr/include` and `/usr/lib` paths so zero host-ABI contamination leaks into the target rootfs.

## 2. Fast-Pass Low-Token Protocol (Web & Coding Agents)
- Verify the bootstrap toolchain after libc installation by compiling a minimal C program and inspecting `readelf -l a.out | grep 'Requesting program interpreter'` and `ldd` dynamic library search paths.

## 3. Zero-Bug & Zero-Vulnerability Guards
1. Set `SOURCE_DATE_EPOCH`, `-ffile-prefix-map=$BUILD_DIR=.`, and deterministic archive timestamps (`ar D`) for bit-for-bit reproducible rootfs builds.
2. Mount virtual kernel filesystems (`/dev`, `/proc`, `/sys`, `/run`) cleanly and drop privileges or enter `unshare --user --mount --pid --uts` namespaces during rootfs assembly.
3. Configure minimal PID 1 `init` in `initramfs` (`cpio -H newc`) to mount `/proc`, `/sys`, `devtmpfs`, locate root UUID/verity hash, and `switch_root` cleanly.
4. Audit every ELF binary in the target rootfs via `readelf -d` to ensure zero `RPATH`/`RUNPATH` pointing to build directories.
5. Verify boot to userspace shell under QEMU (`-kernel bzImage -initrd initramfs.cpio.gz -append 'console=ttyS0'`).

## 4. Verification Gate
- `readelf -l -d binary && shellcheck bootstrap.sh`
