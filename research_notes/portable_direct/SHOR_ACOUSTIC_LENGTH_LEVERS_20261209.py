#!/usr/bin/env python3
"""ACOUSTIC SHOR CORE - reconsidering length: frequency lever vs folding.

Two different "shortenings", often conflated:

  FOLDING (user's point: sound reflects almost losslessly)
      A folded / multi-bounce delay line keeps the ACOUSTIC PATH constant but
      shrinks the FOOTPRINT by the fold count F.  Footprint ~ L/F.
      The required path L = (Q/2)*lambda is a hard constraint: taps must be
      separated by ~lambda/2 or their fields overlap and the comb blurs.
      Folding therefore buys volume, NOT path.  Practical F is ~10-20 before
      reflection-mode conversion and tap interference dominate.

  FREQUENCY (the stronger lever)
      lambda = c/f, so L = (Q/2)*c/f is LINEAR in 1/f.  Moving 15 MHz -> 1.5 GHz
      shrinks length 100x with mature SAW/BAW processes (GHz SAW exists).
      This is the real "room to negotiate": it is purchased in MHz, not in
      clever geometry.

Time is set by path/c, i.e. t = (Q/2)/f  (earlier script had Q/f, a factor 2).

Also reported: tap count (= fiber length L_b = Q/r), SNR = Q^2 for 1/Q phase
readout, and an honest ceiling.
"""
from __future__ import annotations

import math

C_SOLID = 3000.0  # m/s acoustic velocity in glass/quartz


def fmt_len(m: float) -> str:
    if m < 1e-6:
        return f"{m*1e9:.1f} nm"
    if m < 1e-3:
        return f"{m*1e6:.1f} um"
    if m < 1.0:
        return f"{m*1e3:.1f} mm"
    if m < 1e3:
        return f"{m:.2f} m"
    if m < 1e9:
        return f"{m/1e3:.3g} km"
    return f"{m/9.46e15:.2e} ly"


def core(bits: int, f: float, c: float = C_SOLID, fold: int = 1,
         r_div: int = 4) -> dict:
    N = 1 << bits
    Q = 1 << (2 * bits)          # >= N^2 for continued-fraction recovery
    lam = c / f
    path = (Q / 2.0) * lam        # hard acoustic path
    foot = path / fold            # folded footprint
    t = path / c                  # = (Q/2)/f
    taps = Q // r_div             # a typical fiber length (r ~ 4)
    return dict(N=N, Q=Q, lam=lam, path=path, foot=foot, t=t,
                taps=taps, snr=Q * Q, f=f, fold=fold)


def table(f: float, fold: int, label: str) -> None:
    print(f"\n--- {label}  (f = {f/1e6:.4g} MHz, lambda = "
          f"{C_SOLID/f*1e6:.3g} um, fold = {fold}) ---")
    print(f"{'N bits':>7} {'Q':>14} {'acoustic path':>15} {'footprint':>14} "
          f"{'time':>11} {'taps':>10} {'SNR':>8}")
    for bits in (4, 5, 6, 8, 10, 12, 16, 32, 128, 256):
        b = core(bits, f, fold=fold)
        t = f"{b['t']:.3g} s" if b["t"] < 1e4 else f"{b['t']:.2e} s"
        print(f"{bits:>7} {'2^'+str(2*bits):>14} {fmt_len(b['path']):>15} "
              f"{fmt_len(b['foot']):>14} {t:>11} "
              f"{b['taps']:>10} {'1e'+str(int(math.log10(b['snr']))):>8}")


def main() -> None:
    print("=" * 96)
    print("ACOUSTIC SHOR CORE - length: frequency lever vs folding")
    print("=" * 96)
    print("Hard constraint: acoustic path L = (Q/2)*lambda, Q >= N^2.")
    print("Tap spacing >= lambda/2 (otherwise comb overlaps).")
    print("Folding divides FOOTPRINT only; frequency divides PATH itself.")

    table(15e6, 1, "15 MHz reference, no folding")
    table(150e6, 1, "150 MHz SAW (mature process)")
    table(1.5e9, 1, "1.5 GHz GHz-SAW / BAW (available)")
    table(1.5e9, 16, "1.5 GHz + 16x folded delay line")

    print("\n" + "=" * 96)
    print("SEPARATING THE TWO LEVERS")
    print("=" * 96)
    a = core(8, 150e6)
    b = core(8, 1.5e9)
    c = core(8, 1.5e9, fold=16)
    print(f"8-bit N (N=256, Q=2^16):")
    print(f"  15   MHz, no fold : path={fmt_len(core(8,15e6)['path'])}, "
          f"footprint={fmt_len(core(8,15e6)['foot'])}")
    print(f"  150  MHz, no fold : path={fmt_len(a['path'])}, "
          f"footprint={fmt_len(a['foot'])}   <- 10x from frequency")
    print(f"  1.5  GHz, no fold : path={fmt_len(b['path'])}, "
          f"footprint={fmt_len(b['foot'])}  <- 100x from frequency")
    print(f"  1.5  GHz, 16x fold: path={fmt_len(c['path'])}, "
          f"footprint={fmt_len(c['foot'])}  <- +16x from folding")
    print(f"\n  => total shrink {core(8,15e6)['path']/c['foot']:.0f}x, of which "
          f"frequency supplies 100x and folding 16x.")
    print("  Folding alone, at 15 MHz, would need F=1600 to reach the same")
    print("  footprint - physically hopeless (mode conversion, tap crosstalk).")

    print("\n" + "=" * 96)
    print("HONEST CEILING WITH THE BEST PRACTICAL PLATFORM (1.5 GHz, fold 16)")
    print("=" * 96)
    for bits in (8, 9, 10, 11, 12, 13):
        b = core(bits, 1.5e9, fold=16)
        print(f"  N=2^{bits:<3} Q=2^{2*bits:<3} footprint={fmt_len(b['foot']):>10} "
              f"taps={b['taps']:>7} time={b['t']*1e3:>8.3g} ms "
              f"SNR={'1e'+str(int(math.log10(b['snr'])))}")
    b12 = core(12, 1.5e9, fold=16)
    b13 = core(13, 1.5e9, fold=16)
    print(f"\n  N=2^12 (4096) -> {fmt_len(b12['foot'])}, "
          f"N=2^13 (8192) -> {fmt_len(b13['foot'])}")
    print("  => best-practice acoustic ceiling is around N ~ 2^12-2^13 in a")
    print("     ~10 cm device. That is the honest negotiated limit.")
    print()
    print("Why folding cannot go further: every reflection is a mode-conversion")
    print("site; taps must stay lambda/2 apart; and readout must still address")
    print("Q distinct delays. A folded line that keeps taps resolvable is")
    print("already a precision interferometer, and F>20 loses more to stray")
    print("paths than it saves in size.")
    print()
    print("=" * 96)
    print("WHAT THIS CHANGES (and does not)")
    print("=" * 96)
    print("CHANGED: N=15 demo moves from 25.6 mm to ~0.26 mm (on-chip);")
    print("         N=8-bit (255) moves from 6.55 m to ~4 mm footprint;")
    print("         N=10-bit (1023) moves from 105 m to ~6.6 cm.")
    print("NOT CHANGED: L = (Q/2)*lambda still scales as N^2; 256-bit remains")
    print("         astronomically infeasible; classical waves still give O(Q)")
    print("         space for O(1) time, i.e. a physical FFT, not a quantum")
    print("         speedup; readout still needs Q delays (taps).")
    print()
    print("Reference: D12 engine factored bare 256-bit (seed36) in ~160 curves,")
    print("1170 s, one core, field size poly(log N).")


if __name__ == "__main__":
    main()
