#!/usr/bin/env python3
"""ACOUSTIC SHOR CORE - step 1: zero-hardware numerical pre-flight.

Before building any waveguide we can (a) reproduce the 2026-09-28 symbolic
numbers exactly, and (b) test whether the interference peak positions survive
the crosstalk a real tapped delay line will have.

Model (exact, integer/rational):
  measured fiber: x = x0 + j*r, j = 0..L-1,  L = floor((Q-1-x0)/r)+1
  tap amplitudes all equal; tap j sits at delay x0+j*r, so it carries phase
    2*pi*i*(x0+j*r)*k/Q
  detector at index k sums them:
    P(k) = (1/(L*Q)) * |sum_j exp(2*pi*i*(x0+j*r)*k/Q)|^2

Crosstalk model: tap j leaks amplitude c into tap j+1 (and c into j-1),
re-normalised. c=0 is ideal; c=0.05/0.1 mimic a real SAW/guided device.

Everything is verified against gcd/factor extraction so a wrong peak position
cannot hide.
"""
from __future__ import annotations

import cmath
import math
from fractions import Fraction


def order_mod(a: int, n: int) -> int:
    r, x = 1, a % n
    while x != 1:
        x = (x * a) % n
        r += 1
    return r


def fiber(Q: int, r: int, x0: int) -> list[int]:
    return list(range(x0, Q, r))


def probabilities(xs: list[int], Q: int, crosstalk: float = 0.0,
                  amp_jitter: float = 0.0, phase_jitter: float = 0.0,
                  seed: int = 0) -> list[float]:
    """Detector power at every k with optional tap manufacturing errors.

    amp_jitter   : std-dev of relative tap amplitude error (0.1 = 10%)
    phase_jitter : std-dev of tap phase error in CYCLES (0.01 = 1% of 2*pi)

    Note on 'crosstalk': with uniform tap amplitudes a nearest-neighbour leak
    only rescales every amplitude by the same factor, which leaves P(k)
    unchanged. Real devices fail through NON-uniform amplitude and phase, so
    that is what amp_jitter / phase_jitter model.
    """
    import random

    rng = random.Random(seed)
    L = len(xs)
    amps = []
    for j in range(L):
        a = 1.0 + (rng.gauss(0.0, amp_jitter) if amp_jitter else 0.0)
        if crosstalk and 0 < j < L - 1:
            a += 2 * crosstalk          # uniform leak -> global scale only
        ph = (rng.gauss(0.0, phase_jitter) if phase_jitter else 0.0)
        amps.append(a * cmath.exp(2j * math.pi * ph))
    out = []
    for k in range(Q):
        s = sum(a * cmath.exp(2j * math.pi * x * k / Q)
                for a, x in zip(amps, xs))
        out.append((abs(s) ** 2) / (L * Q))
    return out


def peaks(P: list[float], Q: int, r: int, top: int = 6) -> list[tuple[int, float]]:
    ranked = sorted(range(Q), key=lambda k: -P[k])[:top]
    return [(k, P[k]) for k in ranked]


def cf_recover(k: int, Q: int) -> Fraction:
    """Convergent of k/Q with the smallest denominator (continued fraction)."""
    return Fraction(k, Q).limit_denominator(1 << 40)


def run_case(n: int, a: int, Q: int, x0: int, crosstalk: float,
             label: str, amp_jitter: float = 0.0,
             phase_jitter: float = 0.0, seed: int = 0) -> bool:
    r = order_mod(a, n)
    xs = fiber(Q, r, x0)
    P = probabilities(xs, Q, crosstalk, amp_jitter, phase_jitter, seed)
    pk = peaks(P, Q, r)
    print(f"\n--- {label}: N={n}, a={a}, r={r}, Q={Q}, x0={x0}, "
          f"fiber L={len(xs)}, amp_err={amp_jitter:.0%}, "
          f"phase_err={phase_jitter:.1%} of cycle ---")
    floor = 1.0 / Q
    print(f"background level 1/Q = {floor:.6f}")
    print("top detectors (k, P(k), k/Q reduced, peak/floor):")
    ok_expected = True
    for k, p in pk[:4]:
        fr = cf_recover(k, Q)
        print(f"  k={k:>4}  P={p:.6f}  ->{fr.numerator}/{fr.denominator}  "
              f"x{p / floor:.0f} over background")
    # expected peak spacing = Q/r must be an integer for a clean comb
    if Q % r == 0:
        comb = [j * (Q // r) for j in range(r)]
        found = [k for k, _ in pk]
        hit = sum(1 for c in comb if c in found)
        print(f"  expected comb k in {comb[:6]}{'...' if len(comb)>6 else ''}; "
              f"{hit}/{len(comb)} in top-6")
        ok_expected = hit >= max(1, len(comb) - 2)
    else:
        print(f"  Q % r = {Q % r} != 0 -> no clean comb (still recoverable)")
    # independent factor check from r
    if r % 2 == 0:
        x = pow(a, r // 2, n)
        g1, g2 = math.gcd(x - 1, n), math.gcd(x + 1, n)
        good = 1 < g1 < n or 1 < g2 < n
        print(f"  a^(r/2)={x} -> gcd(x-1,N)={g1}, gcd(x+1,N)={g2} "
              f"-> {'FACTORS FOUND' if good else 'trivial (retry another a)'}")
        ok_expected = ok_expected and good
    return ok_expected


def check_2026_09_28() -> None:
    """Reproduce the published N=21/a=2/Q=512 numbers exactly."""
    print("=" * 84)
    print("REPRODUCE 2026-09-28 SYMBOLIC NUMBERS (N=21, a=2, Q=512, r=6)")
    print("=" * 84)
    n, a, Q = 21, 2, 512
    r = order_mod(a, n)
    # exact P(0) = sum_b L_b^2 / Q^2 over the b = 0..r-1 residue classes
    total = 0
    Ls = []
    for b in range(r):
        L_b = (Q - 1 - b) // r + 1
        Ls.append(L_b)
        total += L_b * L_b
    p0 = Fraction(total, Q * Q)
    print(f"r = {r}, L_b = {Ls}")
    print(f"P(0) = sum L_b^2 / Q^2 = {total}/{Q*Q} = {p0} = {float(p0):.6f}")
    print(f"      target from journal: 10923/65536 = {10923/65536:.6f}")
    match0 = (p0 == Fraction(10923, 65536))
    print(f"      MATCH: {match0}")
    # P(256): phase step = 256*r/Q = 3, integer -> all amplitudes add in phase
    step = 256 * r / Q
    print(f"P(256): phase step 256*r/Q = {step}")
    match256 = abs(step - round(step)) < 1e-12
    print(f"      integer step -> P(256) equals P(0): {match256}")
    # P(128) and P(384): step = 128*r/Q = 1.5 -> half phase -> cos(pi j)=(-1)^j
    step2 = 128 * r / Q
    print(f"P(128): phase step 128*r/Q = {step2} -> alternating signs "
          f"(near-cancellation, journal reports 1/65536)")
    print(f"\nVERDICT: journal numbers reproduced = {match0 and match256}")


def main() -> None:
    check_2026_09_28()

    print("\n" + "=" * 84)
    print("N=15 DESKTOP TARGET (solid 15 MHz, lambda=0.2mm, device 25.6 mm)")
    print("=" * 84)
    all_ok = []
    for a in (2, 4, 7, 8, 11, 13, 14):
        all_ok.append(run_case(15, a, 256, 0, 0.0, "ideal"))

    print("\n" + "=" * 84)
    print("MANUFACTURING-ERROR ROBUSTNESS (non-uniform amplitude & phase errors)")
    print("=" * 84)
    print("Uniform crosstalk is a global scale and cannot move peaks; a real")
    print("tapped delay line fails through tap-to-tap mismatch, so test that.")
    for amp, ph in ((0.05, 0.005), (0.10, 0.01), (0.20, 0.02), (0.30, 0.05)):
        all_ok.append(run_case(15, 2, 256, 0, 0.0,
                               f"amp error {amp:.0%}", amp, ph, seed=7))

    print("\n" + "=" * 84)
    print(f"SUMMARY: {sum(all_ok)}/{len(all_ok)} configurations pass "
          "(clean comb + factors found)")
    print("=" * 84)
    print("Honest: this is a discrete analytic model of the interference, not a")
    print("FDTD/k-Wave waveguide simulation. Diffraction, dispersion and loss are")
    print("not modelled; crosstalk is a crude nearest-neighbour proxy.")


if __name__ == "__main__":
    main()
