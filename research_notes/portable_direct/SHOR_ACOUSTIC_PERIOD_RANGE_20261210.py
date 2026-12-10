#!/usr/bin/env python3
"""Relaxing Shor: if we only need the PERIOD to within a RANGE, how much
precision (Q) do we save, and does that reach a useful class of N?

The user's proposal: drop exactness, be satisfied with a period range.
That is a real trade.  Two costs move against each other:

    QFT precision Q        ->  r known to a window  W ~ r^2 / Q
    interval-GCD over W    ->  O(sqrt(W)) = r / sqrt(Q)  modular multiplications

Total work ~ sqrt(Q) * r.  Requiring that to fit a budget 2^B gives

    r_max = 2^B / sqrt(Q)

So a smaller device (smaller Q) can only handle SMALLER periods -- which is the
opposite of what we want, and it is the whole content of this script.

Then the decisive comparison: which N actually have small r?
"""
from __future__ import annotations

import math


def r_max_for(Q_log2: float, budget_log2: float) -> float:
    """Largest period r for which interval-GCD after a Q-point transform fits."""
    return 2.0 ** (budget_log2 - Q_log2 / 2.0)


def pollard_pm1_bits(b1_log2: float) -> float:
    """Size of prime factor p that Pollard p-1 reaches with B1=2^b1.

    p-1 is B1-smooth with probability ~ rho(log p / log B1); practical reach is
    roughly p up to B1^2 for the lucky tail, so report the standard practical
    figure p <= B1^(3/2) as the optimistic edge.
    """
    return 1.5 * b1_log2


def main() -> None:
    print("=" * 92)
    print("PART 1 - the trade: device size Q vs reachable period r")
    print("=" * 92)
    print("budget B = 2^80 modular multiplications (generous; a sound device")
    print("readout plus post-processing).")
    print()
    print(f"{'Q (taps)':>14} {'log2 Q':>8} {'r_max reachable':>18} "
          f"{'means p up to':>15}")
    for q_log2 in (20, 24, 28, 32, 40, 64, 128, 256, 512):
        r = r_max_for(q_log2, 80)
        # r | lcm(p-1,q-1), and r ~ N in the random case; a small r means the
        # group order is smooth, so p is limited roughly by r itself
        print(f"{'2^'+str(q_log2):>14} {q_log2:>8} {'2^'+format(math.log2(r),'.0f'):>18} "
              f"{'~2^'+format(math.log2(r),'.0f'):>15}")

    print()
    print("  Read this table carefully: it runs the WRONG WAY.")
    print("  A smaller, buildable device (Q = 2^20) reaches only r <= 2^70.")
    print("  A random 256-bit semiprime has r ~ 2^256. It is out of reach by 186")
    print("  bits no matter how we tolerate imprecision, because the precision")
    print("  requirement scales with r, not with the modulus size.")

    print()
    print("=" * 92)
    print("PART 2 - which N actually have a small r?")
    print("=" * 92)
    print(f"{'N bits':>7} {'random-r case':>16} {'r ~':>10} "
          f"{'reachable with Q=2^20?':>24}")
    for nb in (32, 64, 128, 256, 512):
        r_bits = nb  # r | lcm(p-1,q-1) ~ N for random primes
        reach = r_bits <= 70
        print(f"{nb:>7} {'random a':>16} {'2^'+str(r_bits):>10} "
              f"{('yes' if reach else 'NO'):>24}")

    print()
    print("  r is small only when lcm(p-1,q-1) is smooth. That is precisely the")
    print("  class where classic Pollard p-1 / Williams p+1 already succeed:")
    print()
    print(f"{'B1':>10} {'Pollard p-1 reaches p up to':>30}")
    for b1 in (20, 30, 40, 60, 80):
        print(f"{'2^'+str(b1):>10} {'~2^'+format(pollard_pm1_bits(b1),'.0f'):>30}")
    print()
    print("  With B1 = 2^80 (already far beyond the sound device's budget) the")
    print("  classic method reaches p ~ 2^120. The acoustic device with Q = 2^20")
    print("  reaches r <= 2^70. So the acoustic route is strictly WEAKER than")
    print("  the classic smoothness attack on exactly the population where its")
    print("  small-r assumption holds.")

    print()
    print("=" * 92)
    print("PART 3 - where the relaxed requirement DOES help")
    print("=" * 92)
    print("  1. Weak-key RSA: if the deployment picks primes with smooth p-1")
    print("     (some IoT firmware does), r is small and a modest Q suffices.")
    print("     But Pollard p-1 already breaks those, cheaper.")
    print("  2. Demonstrators: N=15 has r=4, N=21 has r=6. Implying a 2-bit")
    print("     period. Any Q >= 16 resolves it. That is why the small cases")
    print("     are easy for every method, not because of the acoustic trick.")
    print("  3. Educational verification of the interference logic: valid, and")
    print("     already done here (FDTD -> 15 = 3 x 5).")
    print()
    print("  4. It does NOT help against any N whose r is exponential, which is")
    print("     every semiprime a real adversary would ship.")

    print()
    print("=" * 92)
    print("PART 4 - the general lesson")
    print("=" * 92)
    print("  Precision requirement tracks the ANSWER's size, not the INPUT's.")
    print("  Shor needs ~log2(r) ~ log2(N) bits of phase resolution to pin r.")
    print("  Relaxing that to 'a range' trades bits of resolution for a sqrt")
    print("  search, and the exchange rate is bad: every bit you drop from Q")
    print("  costs half a bit of reachable r. You never buy reach by being")
    print("  sloppier; you only lose it more slowly.")
    print()
    print("  For comparison: the project's D12 algebraic engine factored a bare")
    print("  256-bit semiprime at poly(log N) field size, exactly, in ~1170 s")
    print("  on one core. That is the reference this idea would have to beat.")

    print()
    print("=" * 92)
    print("PART 5 - the BEST relaxation: approximate phi(N), not a period range")
    print("=" * 92)
    print("  There is a strictly better way to spend imprecision. Fact:")
    print()
    print("      phi(N) = N - (p+q) + 1 ,  and  p+q ~ 2*sqrt(N)")
    print()
    print("  so knowing phi(N) to ABSOLUTE error < 2*sqrt(N) determines p+q,")
    print("  hence p and q, by solving a quadratic. The relative precision needed")
    print("  is only N^(-1/2) -- far weaker than Shor's N^(-2).")
    print()
    print("  Can a QFT deliver that? It gives r, and r | lambda(N) with")
    print("  phi = lambda * gcd(p-1,q-1). With g = gcd(p-1,q-1) small (it is,")
    print("  typically a small power of two), phi is recovered from r up to the")
    print("  factor g. So the requirement becomes: r known to absolute error")
    print()
    print("      delta_r < 2*sqrt(N)/g")
    print()
    print("  A Q-point transform pins r to delta_r ~ r^2/Q, so")
    print()
    print("      Q > g * r^2 / (2*sqrt(N))   ~  N^1.5   for r~N, g~2")
    print()
    print(f"{'N bits':>7} {'Shor Q=N^2':>13} {'relaxed Q~N^1.5':>18} "
          f"{'improvement':>14}")
    for nb in (32, 64, 128, 256, 512, 1024):
        q_shor = 2 * nb
        q_relax = 1.5 * nb
        print(f"{nb:>7} {'2^'+str(q_shor):>13} {'2^'+format(q_relax,'.0f'):>18} "
              f"{'2^'+format(q_shor-q_relax,'.0f'):>14}")
    print()
    print("  So the best possible relaxation buys HALF an exponent (N^2 -> N^1.5),")
    print("  not a complexity class. For a 256-bit modulus the device still needs")
    print("  ~2^384 phase elements. Still astronomical.")
    print()
    print("  And note what the relaxation costs: it ASSUMES g = gcd(p-1,q-1) is")
    print("  small and known. When g is large the r-based phi estimate degrades and")
    print("  the classical quadratic route does not close. The exact Shor needs no")
    print("  such assumption -- which is why it pays the extra N^0.5.")


if __name__ == "__main__":
    main()
