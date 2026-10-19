---
name: fir-iir-fft-kalman-dsp-pipelines
id: ISS-177
token_budget: 800
chain_with: [matlab-octave-matrix-dsp, modified-nodal-analysis-spice-circuits, ekf-ukf-esekf-imu-preintegration]
description: "Digital Signal Processing (DSP): Nyquist anti-aliasing, linear-phase FIR & cascaded Biquad (SOS) IIR filters, windowed Welch PSD/FFT, and polyphase multirate decimation."
---
# `fir-iir-fft-kalman-dsp-pipelines` (ISS-177)

## 1. Skill-Chain Routing (`O(1)` Hop)
- **Trigger**: Digital Signal Processing (DSP): Nyquist anti-aliasing, linear-phase FIR & cascaded Biquad (SOS) IIR filters, windowed Welch PSD/FFT, and polyphase multirate decimation.
- **Chain (`chain_with`)**: `matlab-octave-matrix-dsp` (ISS-043) -> `modified-nodal-analysis-spice-circuits` (ISS-175) -> `ekf-ukf-esekf-imu-preintegration` (ISS-142) (load via `agents/skill-graph.json`; max 3 skills/turn).

## 2. First-Principles Invariant
- Nyquist-Shannon & Second-Order-Sections (SOS) Stability Law: Sample strictly at $f_s > 2 B_{\text{stop}}$ preceded by an analog anti-aliasing filter (or digital low-pass filter at $f_c = f_s / (2 M)$ BEFORE decimating by factor $M$), and implement every IIR filter of order $N > 2$ as a cascade of Direct-Form-II Transposed Second-Order Sections (`biquads`, `scipy.signal.sosfilt`) where every pole satisfies $|p_k| \le 1 - \epsilon_{\text{margin}} < 1.0$.

## 3. Fast-Pass Low-Token Protocol (Web & Coding Agents)
- Never expand a high-order IIR filter into single-polynomial transfer function coefficients $(b, a)$ (`ba` form): root sensitivity to floating-point/fixed-point quantization scales as $\mathcal{O}(\epsilon^{1/N})$, causing $N \ge 8$ filters to go unstable immediately.

## 4. Zero-Bug & Zero-Vulnerability Guards
1. Use zero-phase forward-backward filtering (`sosfiltfilt`) exclusively for offline batch analysis; for real-time causal control loops, account explicitly for filter group delay $\tau_g(\omega) = -\frac{d\phi(\omega)}{d\omega}$ ($\frac{N-1}{2 f_s}$ for symmetric Type-I FIR).
2. Apply Hann, Blackman-Harris, or Kaiser windows with $50\%$ overlap (`Welch's method`) and coherent-gain amplitude scaling before computing FFT power spectra to suppress spectral leakage.
3. When computing linear convolution via FFT (`overlap-add` / `overlap-save`), zero-pad both signals to $N_{\text{fft}} \ge 2^{\lceil \log_2(L_x + L_h - 1) \rceil}$ to prevent circular-convolution time aliasing.
4. In fixed-point (`Q15`/`Q31`) DSP, apply L2/L-infinity section input scaling and 64-bit accumulator guard bits with saturation arithmetic.
5. Verify passband ripple, stopband attenuation (dB), and impulse-response stability (`sum(|h[n]|) < inf`) numerically.

## 5. Verification Gate
- `python3 -c 'import numpy as np; ...'`
