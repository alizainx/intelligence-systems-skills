---
name: 3d-lidar-radar-camera-bev-fusion
id: ISS-137
token_budget: 800
chain_with: [pointcloud-voxel-icp-ndt-registration, imm-jpda-multi-object-tracking, adas-sotif-odd-monitoring]
description: "Multi-modal 3D perception (LiDAR + Camera + 4D Imaging Radar), Bird's-Eye-View (BEV) feature fusion, Doppler velocity compensation, and 3D IoU NMS."
---
# `3d-lidar-radar-camera-bev-fusion` (ISS-137)

## 1. Skill-Chain Routing (`O(1)` Hop)
- **Trigger**: Multi-modal 3D perception (LiDAR + Camera + 4D Imaging Radar), Bird's-Eye-View (BEV) feature fusion, Doppler velocity compensation, and 3D IoU NMS.
- **Chain (`chain_with`)**: `pointcloud-voxel-icp-ndt-registration` (ISS-136) -> `imm-jpda-multi-object-tracking` (ISS-138) -> `adas-sotif-odd-monitoring` (ISS-140) (load via `agents/skill-graph.json`; max 3 skills/turn).

## 2. First-Principles Invariant
- Spatiotemporal-Synchronization & Complementary-Modality Law: Transform all asynchronous sensor detections (LiDAR 3D geometry, Camera semantic classes, Radar radial Doppler velocity $v_r$) into a common ego `base_link` frame at unified timestamp $t_{\text{sync}}$ by motion-compensating both the ego vehicle AND dynamic objects ($\hat{p}(t_{\text{sync}}) = p(t_s) + v(t_{\text{sync}} - t_s)$) BEFORE spatial association.

## 3. Fast-Pass Low-Token Protocol (Web & Coding Agents)
- Design graceful modality degradation: if Camera is blinded by glare/fog or LiDAR is degraded by heavy rain/snow, Radar + surviving modalities continue outputting bounded-uncertainty 3D tracks.

## 4. Zero-Bug & Zero-Vulnerability Guards
1. Verify extrinsic calibration alignment continuously at runtime by projecting LiDAR depth edges onto Camera Canny edges and checking mutual information / alignment residuals.
2. Compensate Radar raw radial Doppler measurements for ego-vehicle linear and angular velocity ($v_r^{\text{obj}} = v_r^{\text{meas}} + \vec{u}_{\text{los}} \cdot (\vec{v}_{\text{ego}} + \vec{\omega}_{\text{ego}} \times \vec{r}_{	ext{sensor}})$) to isolate moving targets instantly.
3. Execute Oriented 3D Bird's-Eye-View Non-Maximum Suppression (`Rotated BEV IoU NMS`) with heading angle wrapping ($\Delta \psi \in [-\pi, \pi)$).
4. Calibrate class confidence scores and output full $7\text{-DOF}$ box state $[x, y, z, l, w, h, \psi, v_x, v_y]$ plus covariance $\Sigma$.
5. Benchmark 3D detection mAP and NDS stratified by range (`0-30m`, `30-50m`, `50m+`) and weather occlusion.

## 5. Verification Gate
- `python3 -c 'import numpy as np; ...'`
