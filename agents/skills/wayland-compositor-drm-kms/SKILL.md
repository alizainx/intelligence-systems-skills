---
name: wayland-compositor-drm-kms
id: ISS-064
token_budget: 800
chain_with: [ipc-zero-copy-ringbuffers, glsl-hlsl-gpu-shaders, c-systems-kernel]
description: "Wayland protocol (`wl_Surface`, `xdg_shell`, `linux-dmabuf`), DRM/KMS atomic modesetting, GBM/EGL zero-copy scanout, and libinput event loops."
---
# `wayland-compositor-drm-kms` (ISS-064)

## 1. Skill-Chain Routing (`O(1)` Hop)
- **Trigger**: Wayland protocol (`wl_Surface`, `xdg_shell`, `linux-dmabuf`), DRM/KMS atomic modesetting, GBM/EGL zero-copy scanout, and libinput event loops.
- **Chain (`chain_with`)**: `ipc-zero-copy-ringbuffers` (ISS-059) -> `glsl-hlsl-gpu-shaders` (ISS-046) -> `c-systems-kernel` (ISS-001) (load via `agents/skill-graph.json`; max 3 skills/turn).

## 2. First-Principles Invariant
- Wayland Atomic-Frame Law: Every state update on a `wl_surface` (buffer attachment, damage region, opaque region, scale, xdg configure ack) is double-buffered and applied atomically ONLY upon `wl_surface.commit`.

## 3. Fast-Pass Low-Token Protocol (Web & Coding Agents)
- Scan out client `DMA-BUF` file descriptors directly to DRM/KMS hardware planes (`drmModeAtomicCommit` with `DRM_MODE_ATOMIC_TEST_ONLY` fallback to EGL composition) for zero-copy display pipelines.

## 4. Zero-Bug & Zero-Vulnerability Guards
1. Synchronize GPU rendering and KMS scanout using explicit `DMA-BUF` implicit/explicit sync files (`linux-drm-syncobj-v1`) so tearing and premature buffer reuse never occur.
2. Validate all Wayland wire-protocol object IDs and array lengths against client map bounds before dispatching compositor requests.
3. Throttle client rendering via `wl_surface.frame` callbacks tied to hardware VBlank (`DRM_EVENT_FLIP_COMPLETE`).
4. Isolate seat/input device privileges through `libseat`/`seatd` rather than running the compositor as root (`UID 0`).
5. Audit Wayland protocol message flows with `WAYLAND_DEBUG=1` and `valgrind --track-fds=yes`.

## 5. Verification Gate
- `wayland-scanner strict client-header protocol.xml protocol.h`
