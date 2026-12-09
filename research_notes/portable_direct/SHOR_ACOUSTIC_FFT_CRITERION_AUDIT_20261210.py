#!/usr/bin/env python3
"""Does a physical machine ever beat an FFT?  A resource audit.

The user's criterion, stated plainly: a physical computer is pointless if a
classical FFT can do the same job; it only earns its existence when the
classical requirement is EXPONENTIAL and the physical process returns the
answer "immediately".

This script applies that criterion to the acoustic Shor core and to a few
neighbouring ideas, and states the structural reason in terms of degrees of
freedom.

Central fact
------------
    A classical wave carries ONE complex amplitude per degree of freedom.
    Q taps  ->  Q free real numbers  (linear in hardware).
    An n-qubit register carries 2^n complex amplitudes
            ->  2^n free real numbers  (exponential in hardware).

So a classical device can never hold exponentially more state than its own
size.  Any "instant" classical result is instant only after the exponential
state has been materialised as hardware.

That is the whole argument.  Everything below is bookkeeping.
"""
from __future__ import annotations

import math


def dof_classical_wave(taps: int) -> int:
    """One complex amplitude per tap -> 2 real numbers per tap."""
    return 2 * taps


def dof_quantum(n_qubits: int) -> int:
    """2^n complex amplitudes -> 2 * 2^n real numbers, on n physical units."""
    return 2 * (1 << n_qubits)


def shor_resources(n_bits: int) -> dict:
    """Shor order finding for an n_bits modulus."""
    N = 1 << n_bits
    Q = 1 << (2 * n_bits)          # phase register, Q >= N^2
    # classical: an FFT of size Q costs O(Q log Q) complex ops
    classical_ops = Q * (2 * n_bits)
    # classical wave: Q taps must exist, read one output in O(1) time
    wave_hw = Q
    # quantum: O(n_bits) logical qubits, circuit depth poly(n_bits)
    quantum_hw = n_bits
    return dict(N=N, Q=Q, classical_ops=classical_ops,
                wave_hw=wave_hw, quantum_hw=quantum_hw,
                wave_advantage=math.log2(Q),          # only a log factor
                quantum_advantage_bits=2 * n_bits - math.log2(n_bits))


def verdict(name: str, classical_exp_bits: float, physical_units_bits: float,
            note: str = "") -> None:
    """physical_units_bits = log2 of the hardware you must build.

    Worth it only if hardware grows SLOWER than the classical cost.
    """
    gain = classical_exp_bits - physical_units_bits
    tag = "WORTH IT" if gain > 10 else ("marginal" if gain > 2 else "NOT WORTH IT")
    print(f"  {name:<34} classical=2^{classical_exp_bits:<7.1f} "
          f"hardware=2^{physical_units_bits:<6.1f} "
          f"gain={gain:>7.1f} bits  {tag}  {note}")


def main() -> None:
    print("=" * 96)
    print("PART 1 - degrees of freedom: the structural reason")
    print("=" * 96)
    for taps in (256, 65536, 1 << 20):
        print(f"  classical wave, {taps:>9} taps -> "
              f"{dof_classical_wave(taps):>12} real DOF")
    for n in (10, 20, 40):
        print(f"  quantum, {n:>2} qubits         -> "
              f"{dof_quantum(n):>12} real DOF  (on {n} physical units)")
    print("\n  A classical device's state space is LINEAR in its size.")
    print("  A quantum device's state space is EXPONENTIAL in its size.")
    print("  Therefore no classical device can 'instantly' hold an exponential")
    print("  state; it must first be built, which is the exponential cost.")

    print()
    print("=" * 96)
    print("PART 2 - the acoustic Shor core, audited")
    print("=" * 96)
    print(f"{'N bits':>7} {'Q=N^2':>12} {'classical FFT ops':>22} "
          f"{'taps needed':>14} {'wave gain':>10} {'quantum hw':>11}")
    for b in (4, 8, 12, 16, 32, 128, 256):
        r = shor_resources(b)
        print(f"{b:>7} {'2^'+str(2*b):>12} "
              f"{'2^'+format(math.log2(r['classical_ops']),'.1f'):>22} "
              f"{'2^'+str(2*b):>14} "
              f"{r['wave_advantage']:>9.0f}x "
              f"{r['quantum_hw']:>10} qubits")
    print("\n  The wave machine needs 2^(2b) taps for a 2^(2b)-sized transform.")
    print("  Hardware grows at the SAME exponential rate as the classical cost.")
    print("  The only gain is the log factor: it is a better constant, not a")
    print("  different complexity class. By the user's criterion: pointless.")

    print()
    print("=" * 96)
    print("PART 3 - what WOULD satisfy the criterion")
    print("=" * 96)
    print("  (gain = log2(classical cost) - log2(hardware units))")
    print()
    verdict("discrete FFT of size Q (Shor QFT)",
            classical_exp_bits=40, physical_units_bits=40,
            note="same exponent -> just a constant")
    verdict("Ising ground state, n spins (classical exact)",
            classical_exp_bits=40, physical_units_bits=math.log2(40),
            note="real exponential win, but ONLY approximate")
    verdict("boson sampling, n photons",
            classical_exp_bits=40, physical_units_bits=math.log2(40),
            note="exponential win - but requires QUANTUM")
    verdict("Shor order finding, 256-bit",
            classical_exp_bits=512, physical_units_bits=512,
            note="classical wave: no win")
    verdict("Shor order finding, 256-bit (quantum)",
            classical_exp_bits=512, physical_units_bits=8,
            note="8 qubit-log units -> the real exponential win")

    print()
    print("=" * 96)
    print("PART 4 - the three conditions a physical machine must meet")
    print("=" * 96)
    print("  1. the classical cost must be EXPONENTIAL in the problem size,")
    print("  2. the physical hardware must grow POLYNOMIALLY,")
    print("  3. the answer must be a LOW-DIMENSIONAL readout that tolerates")
    print("     the device's own noise and imperfection.")
    print()
    print("  Acoustic Shor satisfies 3 only at tiny N and fails 1+2.")
    print("  Ising machines satisfy 1+2 but not 3 (approximate answers).")
    print("  Quantum Shor satisfies all three - which is exactly why it is")
    print("  the one that works, and why quantumness (not waves) is the load-")
    print("  bearing ingredient.")
    print()
    print("=" * 96)
    print("PART 5 - why factoring is especially hostile to analog machines")
    print("=" * 96)
    print("  A factorisation answer is a pair of exact integers: one wrong bit")
    print("  and the answer is simply wrong, with no partial credit. An analog")
    print("  device integrates noise, dispersion and loss continuously. The")
    print("  tolerance measured earlier for N=15 (30% tap amplitude error still")
    print("  resolved) shrinks with N because the required phase precision is")
    print("  1/Q = 1/N^2, i.e. it tightens quadratically while the device grows.")
    print("  Quantum evolution is UNITARY: exact, noise-free in principle. That")
    print("  is the property being borrowed, and a sound wave does not have it.")


if __name__ == "__main__":
    main()
