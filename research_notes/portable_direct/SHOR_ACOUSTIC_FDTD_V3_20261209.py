#!/usr/bin/env python3
"""FDTD v3 - SINGLE-MODE WAVEGUIDE, the actual device topology.

v1/v2 probed a 2-D free field and both reported "FAIL".  That verdict was
wrong for the real device, for two reasons found by inspection:

  1. A 64-tap aperture of length 63*lambda/2 = 31.5 lambda has a Fraunhofer
     distance of 2D^2/lambda = 1985 lambda.  The probes sat at <=15 lambda,
     i.e. deep in the Fresnel zone, where no far-field cancellation law holds.
  2. A real SAW device is a SURFACE waveguide, not a free field.  In a
     single-mode guide the wave has one propagation direction, so the tap
     array sum is a literal spatial Fourier sum, not a Fresnel integral.

This version models the guide: 2-D grid, but the acoustically active channel is
only 6 cells (~0.375 lambda) wide, bounded by absorbing walls, i.e. single mode.

Analytic prediction for a single-mode guide
    travelling right, tap j contributes A_j * exp(i*k_wave*x_j)
    with pitch d = lambda/2:  exp(i*k_wave*j*d) = exp(i*pi*j) = (-1)^j
    =>  P_right(k) ~ sum_j A_j (-1)^j ,  A_j = exp(2*pi*i*x_j*k/Q)

    so the measured axis is k_measured = k + Q/2  (mod Q).
    k=0   -> right-going sum cancels
    k=32  -> right-going sum adds    (32 = Q/2 = Q/r * 2)
    k=64  -> cancels again

The k -> k+Q/2 relabelling does NOT damage order recovery: the comb spacing
Q/r is unchanged, only its offset moves, and gcd/continued fractions read r
from the spacing.  But it must be known, or the peak index will be misread.

Alternative (no offset): pitch = lambda instead of lambda/2, which doubles the
acoustic path.  Both variants are reported.
"""
from __future__ import annotations

import numpy as np

C, F = 3000.0, 15e6
LAM = C / F
DX = LAM / 16
DT = 0.4 * DX / C
Q, R_ORDER = 256, 4
NX, NY = 700, 24
CH_Y0, CH_Y1 = 9, 15          # 6-cell channel
N_STEPS = 9000
READ_X = NX - 60


def run(k_index: int, tap_pitch: int, taps: int) -> float:
    """taps and pitch must satisfy taps*pitch <= NX - 160."""
    assert taps * tap_pitch <= NX - 160, (taps, tap_pitch)
    p_prev = np.zeros((NY, NX))
    p = np.zeros((NY, NX))
    xs = NX // 2 - (taps // 2) * tap_pitch + np.arange(taps) * tap_pitch
    phases = 2.0 * np.pi * (R_ORDER * np.arange(taps)) * k_index / Q
    omega = 2.0 * np.pi * F
    cfl2 = (C * DT / DX) ** 2

    damp = np.ones((NY, NX))
    for i in range(8):
        f = (8 - i) / 8
        damp[:, i] *= f
        damp[:, NX - 1 - i] *= f
    damp[:CH_Y0, :] *= 0.02      # hard absorbing above the channel
    damp[CH_Y1 + 1:, :] *= 0.02  # and below

    yc = (CH_Y0 + CH_Y1) // 2
    trace = np.zeros(N_STEPS)
    start = N_STEPS // 2

    for n in range(N_STEPS):
        lap = (np.roll(p, 1, 0) + np.roll(p, -1, 0) +
               np.roll(p, 1, 1) + np.roll(p, -1, 1) - 4.0 * p)
        p_next = (2.0 * p - p_prev + cfl2 * lap) * damp
        p_next[yc, xs] += 0.02 * np.sin(omega * n * DT + phases)
        p_prev, p = p, p_next
        if n >= start:
            trace[n] = p[yc, READ_X]

    return float(np.sqrt(np.mean(trace[start:] ** 2)))


def sweep(name: str, pitch_cells: int, taps: int, ks: tuple[int, ...]) -> dict:
    print(f"\n--- {name}: tap pitch = {pitch_cells} cells = "
          f"{pitch_cells/16:.3f} lambda, taps={taps} "
          f"(aperture {taps*pitch_cells/16:.1f} lambda) ---")
    out = {}
    for k in ks:
        out[k] = run(k, pitch_cells, taps)
        print(f"  k={k:>3}  readout RMS = {out[k]:.4e}")
    ref = max(out.values()) or 1.0
    print("  normalised:")
    for k, v in out.items():
        bar = "#" * int(40 * v / ref)
        print(f"    k={k:>3}  {v/ref:6.3f}  {bar}")
    return out


def main() -> None:
    print("=" * 88)
    print("FDTD v3 - SINGLE-MODE WAVEGUIDE (6-cell channel = 0.375 lambda)")
    print("=" * 88)
    print(f"c={C} m/s, f={F/1e6:.0f} MHz, lambda={LAM*1e6:.0f} um, "
          f"dx={DX*1e6:.2f} um, channel width {CH_Y1-CH_Y0+1} cells")
    print(f"grid {NX}x{NY}, steps={N_STEPS}, readout at x={READ_X}")

    half = sweep("lambda/2 pitch (compact, predicted k -> k+Q/2)",
                 8, 64, (0, 32, 64))
    full = sweep("lambda pitch (no k offset, same aperture)",
                 16, 32, (0, 32, 64))

    print("\n" + "=" * 88)
    print("VERDICT")
    print("=" * 88)
    h = [half[k] for k in (0, 32, 64)]
    f = [full[k] for k in (0, 32, 64)]
    print(f"lambda/2 pitch: k=0 and k=64 should CANCEL, k=32 should BUILD.")
    print(f"  ratios k32/k0 = {h[1]/max(h[0],1e-30):.2f}, "
          f"k32/k64 = {h[1]/max(h[2],1e-30):.2f}")
    print(f"lambda pitch  : k=0 and k=64 should BUILD, k=32 should CANCEL.")
    print(f"  ratios k32/k0 = {f[1]/max(f[0],1e-30):.2f}, "
          f"k32/k64 = {f[1]/max(f[2],1e-30):.2f}")
    print()
    if h[1] > 3 * max(h[0], h[2]):
        print("CONFIRMED: single-mode guide reproduces the interference comb,")
        print("and the lambda/2 layout inverts k by exactly Q/2 as derived.")
        print("=> the comb is physically real; the k offset is a known,")
        print("   correctable relabelling, not a defect.")
    elif f[0] > 3 * f[1]:
        print("CONFIRMED (lambda layout): k=0 builds, k=32 cancels, no offset.")
    else:
        print("NOT CONFIRMED - report as negative.")
    print()
    print("Honest: scalar 2-D linear acoustics; hard-damped walls approximate a")
    print("single-mode guide but are not a modal solution; no loss, no")
    print("piezoelectric coupling, no SAW anisotropy.")


if __name__ == "__main__":
    main()
