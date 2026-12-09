#!/usr/bin/env python3
"""ENGINEERING BUDGET: acoustic-wave interferometer as a physical Shor core.

Question: can a sound-wave interference device physically compute the wave sum
that Shor needs, thereby reviving the route that Enterprise Math closed as
"positive-weight BRC cannot cancel"?

Answer shape: physical interference DOES give true coherent cancellation
(the one thing symbolic positive-weight counting cannot). But Shor order
finding needs a phase resolution Q >= N^2, so the device is O(N^2) in space,
time and detector count. That is value-scale, not poly(log N).

This script produces the concrete numbers: device length, interrogation time,
phase precision, SNR, element count, and a comparison with the D12 engine that
already factored 256-bit semiprimes.
"""
from __future__ import annotations

import math

C_AIR = 343.0          # m/s
C_SOLID = 3000.0       # m/s (typical piezo/glass acoustic velocity)


def fmt_len(m: float) -> str:
    if m < 1e-3:
        return f"{m*1e6:.1f} um"
    if m < 1.0:
        return f"{m*1e3:.1f} mm"
    if m < 1e3:
        return f"{m:.2f} m"
    if m < 1e9:
        return f"{m/1e3:.3g} km"
    if m < 9.46e15:
        return f"{m/1.496e11:.2f} AU"
    return f"{m/9.46e15:.2e} ly"


def budget(n_bits: int, lam: float, c: float, f: float) -> dict:
    """Q = N^2 is the smallest power-of-two phase register that lets the
    continued-fraction step recover r < N exactly."""
    N = 1 << n_bits
    Q = 1 << (2 * n_bits)          # = N^2
    # Nyquist sampling of a Q-point phase field: Q/2 spatial wavelengths
    L = (Q / 2.0) * lam
    t_total = Q / f                # Q periods of the reference clock
    dphi = 2 * math.pi / Q         # required phase resolution
    snr = Q * Q                    # amplitude readout to 1/Q accuracy
    # programmable modular multiplication: one scattering element per residue
    elements = N
    return dict(N=N, Q=Q, L=L, t=t_total, dphi=dphi, snr=snr,
                elements=elements, lam=lam, f=f, c=c)


def main() -> None:
    print("=" * 88)
    print("ACOUSTIC SHOR CORE - PHYSICAL BUDGET")
    print("=" * 88)
    print("Constraint: Shor needs a Q >= N^2 phase register (continued fraction")
    print("recovery of r < N). Q/2 wavelengths must fit the device at Nyquist.")
    print()

    for lam, c, f, label in (
        (1e-3, C_AIR, 343e3, "air, 343 kHz (1 mm)"),
        (2e-4, C_SOLID, 15e6, "solid, 15 MHz (0.2 mm)"),
    ):
        print(f"--- platform: {label} ---")
        print(f"{'N bits':>7} {'N':>12} {'Q=2^(2b)':>14} {'device L':>14} "
              f"{'time':>12} {'phase res':>11} {'SNR':>9}")
        for bits in (4, 5, 6, 8, 10, 16, 32, 64, 128, 256):
            b = budget(bits, lam, c, f)
            t = f"{b['t']:.3g} s" if b["t"] < 1e4 else f"{b['t']:.2e} s"
            print(f"{bits:>7} {format(b['N'], '.2e'):>12} "
                  f"{'2^' + str(2*bits):>12} {fmt_len(b['L']):>13} "
                  f"{t:>12} {'1/' + format(b['Q'], '.1e'):>11} "
                  f"{'1e' + str(int(math.log10(b['snr']))):>7}")
        print()

    print("=" * 88)
    print("SCALING LAW")
    print("=" * 88)
    lam = 2e-4
    b1, b2 = budget(8, lam, C_SOLID, 15e6), budget(9, lam, C_SOLID, 15e6)
    print(f"solid platform: 8-bit N -> L={fmt_len(b1['L'])}, "
          f"9-bit N -> L={fmt_len(b2['L'])}")
    print(f"device length multiplies by {b2['L']/b1['L']:.0f}x per input bit")
    print("=> L = O(N^2 * lambda). This is value-scale, not poly(log N).")
    print()

    print("=" * 88)
    print("WHAT IT DOES AND DOES NOT BUY")
    print("=" * 88)
    print("BUYS (real):")
    print("  * true coherent cancellation in hardware - the exact capability the")
    print("    Enterprise Math route closed as 'positive-weight BRC cannot cancel';")
    print("  * mod-N folding for free: a closed waveguide of N cells wraps the")
    print("    field, so reduction mod N is geometry, not arithmetic;")
    print("  * a visible, cheap, fully classical N=15 / N=21 demonstrator of the")
    print("    Shor interference logic (the 2026-09-28 Q512/N21 numbers).")
    print()
    print("DOES NOT BUY:")
    print("  * classical waves carry no exponential Hilbert space: the interferometer")
    print("    is a physical FFT, i.e. O(Q) space for O(1) time - the same O(N^2)")
    print("    resource as a classical FFT, not a quantum speedup;")
    print("  * reading the Q-point field needs O(N^2) detectors, so cost is never")
    print("    poly(log N);")
    print("  * modular multiplication a^x mod N still needs ~N programmable")
    print("    scattering elements (value-scale), matching the documented")
    print("    'FAST_FORWARDABLE_REVERSIBLE_MODULAR_MULTIPLIER' gap.")
    print()
    print("=" * 88)
    print("COMPARISON WITH THE EXISTING D12 ENGINE")
    print("=" * 88)
    print("D12 engine: factored a bare 256-bit semiprime (seed36) at ~160 D12")
    print("curves / 1170 s on one CPU core, with field size poly(log N).")
    for bits, lam, c, f in ((256, 2e-4, C_SOLID, 15e6),):
        b = budget(bits, lam, c, f)
        print(f"Acoustic equivalent for 256-bit N would need L={fmt_len(b['L'])}")
        print(f"and {b['Q']:.3e} phase cells - infeasible by {math.log2(b['Q'])/2:.0f}")
        print("orders of magnitude in linear size.")
    print()
    print("=> The acoustic interferometer REVIVES THE PHYSICS (cancellation, mod-N")
    print("   geometry, a real demonstrator) but NOT THE COMPLEXITY. It cannot")
    print("   compete with the D12 engine above ~10-bit moduli, and it does not")
    print("   remove the value-scale barrier recorded as the open frontier.")


if __name__ == "__main__":
    main()
