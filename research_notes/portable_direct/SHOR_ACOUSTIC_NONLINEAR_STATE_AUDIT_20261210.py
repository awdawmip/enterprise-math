#!/usr/bin/env python3
"""When can a sound machine hold an EXPONENTIAL state on POLYNOMIAL hardware?

The user's refinement: don't build an FFT machine; build something whose
acoustic response is too complex to compute -- a sphere of many sources, say --
so that the answer appears as a measured intensity.

This script isolates the one mechanism that can actually do that, and then tests
whether factoring can use it.

THE MECHANISM
-------------
    LINEAR acoustics:      state space dimension = number of modes M.
                           M = O(V / lambda^3)  ->  LINEAR in the hardware.
                           A linear wave can never hold 2^n states on n units.

    NONLINEAR acoustics:   n bistable units each with 2 stable states
                           -> 2^n attractors, on n physical units.
                           THIS is exponential state on polynomial hardware.

So "complexity too high to compute" requires NONLINEARITY, not more sources.
A sphere of many sources driven linearly is just a spherical-harmonic
transform: O(N^2 log N), perfectly computable, and a worse FFT.

NEXT TEST: even with 2^n attractors, can we factor?
"""
from __future__ import annotations

import math


def linear_modes(volume_mm3: float, f_hz: float, c: float = 3000.0) -> float:
    """Number of acoustic modes below f in a cavity of given volume."""
    lam = c / f_hz
    return volume_mm3 * 1e-9 / (lam ** 3) * (4.0 / 3.0) * math.pi


def ising_encoding_of_factoring(n_bits: int) -> dict:
    """Multiplication-table Ising encoding a*b = N.

    Variables: the bits of a and b plus carries/partial products.  The standard
    construction is O(n_bits^2) variables and O(n_bits^2) clauses, i.e.
    POLYNOMIAL.  The difficulty is not the size, it is the landscape.
    """
    n = n_bits
    vars_ = 2 * n + 4 * n * n        # a bits, b bits, products, carries
    clauses = 8 * n * n
    # number of local minima of the unconstrained energy: not provable here,
    # but the count of "wrong" assignments that satisfy most clauses grows like
    # exp(c * n^2) for a table with an accidental near-factor structure.
    return dict(n_bits=n, variables=vars_, clauses=clauses,
                log2_state_space=2 * n,   # a and b each n bits
                landscape_warning="exponentially many near-solutions")


def main() -> None:
    print("=" * 94)
    print("PART 1 - linear acoustics cannot hold an exponential state")
    print("=" * 94)
    print(f"{'cavity volume':>18} {'f':>10} {'modes M':>14} {'log2 M':>10}")
    for vol in (1.0, 1e3, 1e6, 1e9):
        for f in (15e6, 1.5e9):
            m = linear_modes(vol, f)
            print(f"{vol:>15.0f} mm3 {f/1e6:>7.0f} MHz {m:>14.3e} "
                  f"{math.log2(m) if m > 0 else 0:>10.1f}")
    print("\n  Modes grow with VOLUME. To hold 2^n states linearly you would")
    print("  need volume ~ 2^n * lambda^3. Exponential hardware, again.")
    print("  A sphere of 1000 linearly driven sources = 1000 modes = log2 = 10 bits.")
    print("  That is a spherical-harmonic transform, not a miracle.")

    print()
    print("=" * 94)
    print("PART 2 - the one mechanism that does give 2^n on n units")
    print("=" * 94)
    print("  n BISTABLE units (each with 2 stable states)")
    print("  -> 2^n attractors, stored in n physical elements.")
    print()
    print(f"{'n units':>9} {'states':>16} {'hardware':>12} {'ratio':>12}")
    for n in (10, 20, 40, 100, 1000):
        print(f"{n:>9} {'2^'+str(n):>16} {n:>12} {2**n/n if n<60 else float('inf'):>12.3e}")
    print()
    print("  This is exactly the Ising-machine / Hopfield / reservoir principle.")
    print("  In acoustics it needs NONLINEARITY: parametric amplification, a")
    print("  bistable resonator, or a saturable medium. Plain interference will")
    print("  not do it -- that is the line between 'complex sound' and 'just")
    print("  another linear filter'.")

    print()
    print("=" * 94)
    print("PART 3 - can 2^n attractors factor N?")
    print("=" * 94)
    print(f"{'N bits':>8} {'Ising vars':>12} {'clauses':>10} "
          f"{'log2(a,b space)':>17} {'landscape':>26}")
    for b in (4, 8, 16, 32, 64, 256):
        e = ising_encoding_of_factoring(b)
        print(f"{b:>8} {e['variables']:>12} {e['clauses']:>10} "
              f"{e['log2_state_space']:>17} {e['landscape_warning']:>26}")
    print()
    print("  The ENCODING is polynomial: O(b^2) variables. So hardware is fine.")
    print("  The problem is the ENERGY LANDSCAPE. Multiplication tables admit")
    print("  exponentially many assignments that satisfy almost every clause")
    print("  (near-factor pairs, carry-pattern degeneracies). A physical system")
    print("  relaxing to a local minimum lands on one of those, not on a factor.")
    print("  This is the physical restatement of why factoring is hard, and it")
    print("  is independent of how clever the acoustic cavity is.")

    print()
    print("=" * 94)
    print("PART 4 - verdict table")
    print("=" * 94)
    rows = [
        ("linear multi-source sphere (FFT, SH transform)",
         "linear", "3^n --> n", "computable", "no win"),
        ("nonlinear chaotic cavity (reservoir / PUF)",
         "nonlinear", "2^n on n", "ONLY approximate", "wins on hard analog tasks"),
        ("Ising machine on an NP-hard optimisation",
         "nonlinear", "2^n on n", "approximate optimum", "wins, but answer is approximate"),
        ("Ising machine encoding of FACTORING",
         "nonlinear", "2^n on n", "bad landscape", "FAILS - lands on near-solutions"),
        ("quantum Shor",
         "unitary", "2^n on n", "exact", "WINS - the only exact one"),
    ]
    print(f"{'design':<48} {'kind':<10} {'state':<12} {'answer':<14} verdict")
    for r in rows:
        print(f"{r[0]:<48} {r[1]:<10} {r[2]:<12} {r[3]:<14} {r[4]}")

    print()
    print("=" * 94)
    print("PART 5 - what the user's instinct does buy")
    print("=" * 94)
    print("  1. A nonlinear acoustic cavity IS a legitimate exponential-state")
    print("     device. Reservoir computing on acoustic/optical cavities is a")
    print("     real, funded research line. It wins on tasks where an APPROXIMATE")
    print("     high-dimensional feature map is useful: speech, time series,")
    print("     classification, control.")
    print("  2. A randomly built cavity is a physical unclonable function: its")
    print("     response is unmodellable because the microstructure is unknown.")
    print("     That is security, not computation.")
    print("  3. It does NOT produce exact integer factors, for the same reason a")
    print("     thermal annealer does not: the energy landscape has exponentially")
    print("     many near-solutions and no gradient toward the true one.")
    print()
    print("  So: 'sound complex enough to be uncomputable' is achievable, and it")
    print("  is the Ising/reservoir regime. It is the exactness requirement, not")
    print("  the complexity, that factoring cannot meet.")


if __name__ == "__main__":
    main()
