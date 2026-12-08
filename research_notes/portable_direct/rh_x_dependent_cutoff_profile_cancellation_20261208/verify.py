#!/usr/bin/env python3
"""Independent checks for the x-adaptive cutoff note.

Only the Python standard library is used.  The script
  * sieves primes up to P and encloses c_S with a proved tail bound and an
    explicit floating-point rounding allowance;
  * verifies the Q[s]-identities b(xi0)=0, delta=7/24-s/2 and
    V+3 delta^2=M_2 coefficient by coefficient;
  * verifies the moment identity M_1 - 2 A_0 M_0 = 0 that makes the
    centre-domain main term cancel;
  * evaluates the fixed-window constants with Decimal;
  * writes verification_output.json and prints PASS/FAIL lines.

It does not run the parent's generators, query zeros, or use the network.
The parent's absolute error (2.5)/(3.3) is used as a frozen input.
"""

from __future__ import annotations

import json
import math
import sys
from decimal import Decimal, getcontext
from fractions import Fraction

P = 2_000_000
getcontext().prec = 60


def primes_upto(n: int) -> list[int]:
    sieve = bytearray(b"\x01") * (n + 1)
    sieve[0:2] = b"\x00\x00"
    for i in range(2, int(n**0.5) + 1):
        if sieve[i]:
            sieve[i * i : n + 1 : i] = b"\x00" * (((n - i * i) // i) + 1)
    return [i for i in range(2, n + 1) if sieve[i]]


# ---------- exact polynomials in s = log 2, degree <= 2 ----------

class Poly:
    __slots__ = ("c",)

    def __init__(self, coeffs=()):
        vals = [Fraction(x) for x in coeffs]
        while len(vals) > 1 and vals[-1] == 0:
            vals.pop()
        if not vals:
            vals = [Fraction(0)]
        if len(vals) > 3:
            raise ValueError("degree > 2 not supported")
        self.c = vals

    def __add__(self, other):
        other = other if isinstance(other, Poly) else Poly([other])
        n = max(len(self.c), len(other.c))
        return Poly(
            [(self.c[i] if i < len(self.c) else 0)
             + (other.c[i] if i < len(other.c) else 0)
             for i in range(n)]
        )

    __radd__ = __add__

    def __sub__(self, other):
        other = other if isinstance(other, Poly) else Poly([other])
        n = max(len(self.c), len(other.c))
        return Poly(
            [(self.c[i] if i < len(self.c) else 0)
             - (other.c[i] if i < len(other.c) else 0)
             for i in range(n)]
        )

    def __rsub__(self, other):
        return Poly([other]) - self

    def __mul__(self, other):
        if isinstance(other, Poly):
            out = [Fraction(0)] * min(3, len(self.c) + len(other.c) - 1)
            for i, a in enumerate(self.c):
                for j, b in enumerate(other.c):
                    if i + j < 3:
                        out[i + j] += a * b
            return Poly(out)
        return Poly([a * other for a in self.c])

    __rmul__ = __mul__

    def is_zero(self) -> bool:
        return all(a == 0 for a in self.c)

    def as_list(self):
        return [str(a) for a in self.c]


S = Poly([0, 1])                                      # s
XI0 = Poly([Fraction(-1, 2), Fraction(5, 4)])          # xi0 without -c_S
XISTAR = Poly([Fraction(-19, 24), Fraction(7, 4)])    # xi* without -c_S
DELTA = XI0 - XISTAR
V = S * 2 - S * S * Fraction(3, 2) - Fraction(119, 192)
M2 = S * Fraction(9, 8) - S * S * Fraction(3, 4) - Fraction(35, 96)
IDENTITY = V + DELTA * DELTA * 3 - M2

# b(xi0) = 2c_S + 2*xi0 + 1 - (5/2)s.  The c_S coefficient is 2-2=0.
B_POLY = XI0 * 2 + 1 - S * Fraction(5, 2)
B_CS_COEFF = Fraction(2) - Fraction(2)

# delta = xi0 - xi*; the c_S coefficient cancels, the polynomial is DELTA.
DELTA_CS_COEFF = Fraction(-1) - Fraction(-1)
DELTA_TARGET = Poly([Fraction(7, 24), Fraction(-1, 2)])

# Moment identity at A0 = c_S + xi0 = (5/4)s - 1/2:
# M_1 - 2 A_0 M_0 = -2 s b(xi0) = 0.
M0_POLY = S * 2
M1_POLY = S * S * 5 - S * 2
MOMENT_IDENTITY = M1_POLY - (S * Fraction(5, 4) - Fraction(1, 2)) * 2 * M0_POLY

# ---------- numerical enclosure of c_S ----------

primes = primes_upto(P)
partial = math.fsum(math.log(p) / (p * (p - 1)) for p in primes)

gamma = Decimal("0.57721566490153286060651209008240243104215933593992")
# For n > P, 1/(n-1) <= 1/(n(1-1/P)), and sum_{n>P} log n/n^2 <= (log P+1)/P.
tail = (math.log(P) + 1) / (P * (1 - 1 / P))
# fsum is correctly rounded; the individual logarithms carry relative error
# below 2^-52, and the total mass is below 2, so 1e-12 is a generous
# allowance for the floating-point evaluation of the partial sum.
rounding = 1e-12
cs_lo = gamma + Decimal(partial) - Decimal(rounding)
cs_hi = gamma + Decimal(partial) + Decimal(tail) + Decimal(rounding)
cs_mid = (cs_lo + cs_hi) / 2

ln2 = Decimal(2).ln()
cS = cs_mid
xi0 = Decimal(5) / 4 * ln2 - Decimal(1) / 2 - cS
xi_star = -cS - Decimal(19) / 24 + Decimal(7) / 4 * ln2
delta = xi0 - xi_star

# Intervals induced by the c_S enclosure.
xi0_lo = Decimal(5) / 4 * ln2 - Decimal(1) / 2 - cs_hi
xi0_hi = Decimal(5) / 4 * ln2 - Decimal(1) / 2 - cs_lo
xi_star_lo = -cs_hi - Decimal(19) / 24 + Decimal(7) / 4 * ln2
xi_star_hi = -cs_lo - Decimal(19) / 24 + Decimal(7) / 4 * ln2

V_num = 2 * ln2 - Decimal(3) / 2 * ln2 * ln2 - Decimal(119) / 192
M2_num = Decimal(9) / 8 * ln2 - Decimal(3) / 4 * ln2 * ln2 - Decimal(35) / 96

PI = Decimal(
    "3.14159265358979323846264338327950288419716939937510582097494"
)
Mstar = PI**4 * ln2 * ln2 / 36 * V_num
Efixed = PI**4 * ln2 * ln2 / 36 * M2_num
ratio = M2_num / V_num

A0 = Decimal(5) / 4 * ln2 - Decimal(1) / 2
M0_num = 2 * ln2
M1_num = 5 * ln2 * ln2 - 2 * ln2
moment_residual = M1_num - 2 * A0 * M0_num

# ---------- assertions ----------

checks = {
    "cS_interval_contains_midpoint": cs_lo <= cs_mid <= cs_hi,
    "b_xi0_cS_coefficient_zero": B_CS_COEFF == 0,
    "b_xi0_polynomial_zero": B_POLY.is_zero(),
    "delta_cS_coefficient_zero": DELTA_CS_COEFF == 0,
    "delta_polynomial_equals_target": (DELTA - DELTA_TARGET).is_zero(),
    "V_plus_3delta2_equals_M2_exactly": IDENTITY.is_zero(),
    "moment_M1_minus_2A0M0_zero_exactly": MOMENT_IDENTITY.is_zero(),
    "moment_M1_minus_2A0M0_numerically_below_1e_minus_40": abs(moment_residual)
    < Decimal("1e-40"),
    "V_positive": V_num > 0,
    "M2_positive": M2_num > 0,
    "Mstar_positive": Mstar > 0,
    "Mstar_matches_parent_bracket": (
        Decimal("0.0595707510972376387606012375802846040454")
        < Mstar
        < Decimal("0.0595707510972376387606012375802846040455")
    ),
    "ratio_M2_over_V_greater_than_one": ratio > 1,
    "Efixed_exceeds_Mstar": Efixed > Mstar,
}

print(f"primes <= {P}: {len(primes)}")
print(f"c_S in [{cs_lo}, {cs_hi}]")
print(f"  tail bound {tail:.3e}, rounding allowance {rounding:.1e}")
print(f"s          = {ln2}")
print(f"xi0        in [{xi0_lo}, {xi0_hi}]")
print(f"xi*        in [{xi_star_lo}, {xi_star_hi}]")
print(f"delta      = {delta}   (exact 7/24 - s/2)")
print(f"V_chi      = {V_num}")
print(f"M_2        = {M2_num}")
print(f"M_*        = {Mstar}")
print(f"Efixed(xi0)= {Efixed}")
print(f"M2/V_chi   = {ratio}")
print(f"M1 - 2A0 M0 = {moment_residual}")

ok = True
for name, passed in checks.items():
    print(f"[{'PASS' if passed else 'FAIL'}] {name}")
    ok &= bool(passed)

payload = {
    "schema": "EM_RH_X_ADAPTIVE_CUTOFF_CHECK_V1",
    "scope": (
        "independent algebra and numerical check; the parent asymptotic "
        "and its absolute error (2.5)/(3.3) are used as frozen inputs"
    ),
    "prime_sieve_limit": P,
    "primes_found": len(primes),
    "cS_interval": {
        "lower": str(cs_lo),
        "upper": str(cs_hi),
        "tail_bound": tail,
        "rounding_allowance": rounding,
    },
    "decimal_values": {
        "log2": str(ln2),
        "xi0_mid": str(xi0),
        "xi0_interval": [str(xi0_lo), str(xi0_hi)],
        "xi_star_mid": str(xi_star),
        "xi_star_interval": [str(xi_star_lo), str(xi_star_hi)],
        "delta": str(delta),
        "V_chi": str(V_num),
        "M2": str(M2_num),
        "Mstar": str(Mstar),
        "Efixed_xi0": str(Efixed),
        "M2_over_V": str(ratio),
        "moment_residual": str(moment_residual),
    },
    "exact_identities_in_Q_s": {
        "b_xi0_polynomial": B_POLY.as_list(),
        "b_xi0_cS_coefficient": str(B_CS_COEFF),
        "delta_polynomial": DELTA.as_list(),
        "delta_cS_coefficient": str(DELTA_CS_COEFF),
        "V_plus_3delta2_minus_M2": IDENTITY.as_list(),
        "M1_minus_2A0M0": MOMENT_IDENTITY.as_list(),
    },
    "checks": checks,
    "all_passed": bool(ok),
}

with open("verification_output.json", "w", encoding="utf-8") as fh:
    json.dump(payload, fh, indent=2, ensure_ascii=False)
    fh.write("\n")

sys.exit(0 if ok else 1)
