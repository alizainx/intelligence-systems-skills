---
name: visual-grounding-som-bounding-boxes
id: ISS-128
token_budget: 700
chain_with: [accessibility-tree-dom-distillation, vision-language-multimodal-fusion, web-agent-token-budget-compression]
description: "Set-of-Mark (SoM) visual grounding, Canvas/WebGL/PDF viewport coordinate mapping, devicePixelRatio scaling, and hybrid DOM+Vision actuation."
---
# `visual-grounding-som-bounding-boxes` (ISS-128)

## 1. First-Principles Invariant
- DOM-First, SoM-Fallback Law: Use pure text AXTree/DOM `[ref_id]` actuation by default (`0` image tokens); invoke visual Set-of-Mark (`SoM`) screenshot grounding ONLY when interacting with `<canvas>`, WebGL, cross-origin iframes, image maps, or unlabelled visual layouts where DOM semantics are absent.

## 2. Fast-Pass Low-Token Protocol (Web & Coding Agents)
- When rendering Set-of-Mark overlays, draw high-contrast numeric tags `[1]..[N]` anchored at non-overlapping bounding-box corners and map model predictions back to CSS viewport pixels (`css_x = img_x / devicePixelRatio`).

## 3. Zero-Bug & Zero-Vulnerability Guards
1. Always normalize or scale coordinates explicitly between screenshot image dimensions (`naturalWidth x naturalHeight`) and CSS layout viewport (`window.innerWidth x window.innerHeight`) accounting for `window.devicePixelRatio` and scroll offsets (`window.scrollX, window.scrollY`).
2. Scroll the target element into the central `20%-80%` viewport band (`scrollIntoView({ block: 'center', inline: 'center' })`) BEFORE capturing a visual grounding screenshot or issuing `mouse.click(x, y)`.
3. Verify hit-testing before coordinate clicks via `document.elementFromPoint(x, y)` to confirm the target is not covered by a sticky navbar or floating widget.
4. Compress visual grounding screenshots to WebP/JPEG (`quality=75`, max dimension `1280px`) to cut vision token consumption by `60%+` without losing label legibility.
5. Remove injected Set-of-Mark overlay `<div id='__som_overlay__'>` nodes immediately after taking the screenshot so page events are never intercepted.

## 4. Verification Gate
- `python3 -c 'import math; ...'`
