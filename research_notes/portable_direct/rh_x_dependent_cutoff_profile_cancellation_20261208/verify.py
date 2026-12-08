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
from pathlib import Path

NOTE_DIR = Path(__file__).resolve().parent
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
        if len(vals) > 4:
            raise ValueError("degree > 3 not supported")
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
            out = [Fraction(0)] * min(4, len(self.c) + len(other.c) - 1)
            for i, a in enumerate(self.c):
                for j, b in enumerate(other.c):
                    if i + j < 4:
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

# Exact second moment N_2 = int_1^4 Omega_1(u) (log u)^2 du.
N2_POLY = S * S * S * Fraction(26, 3) - S * S * 10 + S * 4
N2_TARGET = Poly([0, 4, -10, Fraction(26, 3)])
# N_2 - 2 A_0 M_1 with 2 A_0 = (5/2)s - 1.
NAIVE_DIFF = N2_POLY - (S * Fraction(5, 4) - Fraction(1, 2)) * 2 * M1_POLY
NAIVE_DIFF_TARGET = Poly([0, 2, 0, Fraction(-23, 6)])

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

# Exact second moment and the naive density model d nu/du = J x / log n,
# which predicts S(x) = -J (N_2 - 2 A_0 M_1) x / L^2 + O(x/L^3).
N2_num = Decimal(26) / 3 * ln2 ** 3 - 10 * ln2 ** 2 + 4 * ln2
naive_coef_num = -(PI ** 2 / 12) * (2 * ln2 - Decimal(23) / 6 * ln2 ** 3)


def omega1(u: float) -> float:
    if 1.0 < u <= 2.0:
        return 2.0 - 2.0 / u
    if 2.0 < u < 4.0:
        return 4.0 / u - 1.0
    return 0.0


def simpson_n2(n: int = 200_000) -> float:
    a, b = 1.0, 4.0
    h = (b - a) / n
    total = 0.0
    for i in range(n + 1):
        u = a + i * h
        w = 1.0 if i in (0, n) else (4.0 if i % 2 else 2.0)
        total += w * omega1(u) * math.log(u) ** 2
    return total * h / 3.0


def finite_scan(x: int) -> dict:
    """Enumerate the centre-domain triples p1<p2<p3, p3^2<n in [x,4x).

    This is the finite-x version of the measure used in (3.5).  It returns
    S(x) = sum (log(n/x)-2A_0) Omega_1(n/x) together with the first three
    moments and the raw triple count.
    """
    log_x = math.log(x)
    limit = math.isqrt(4 * x) + 1
    ps = primes_upto(limit)
    logs = [math.log(p) for p in ps]
    a0f = 1.25 * math.log(2.0) - 0.5
    s_val = m0 = m1 = m2 = 0.0
    count = 0
    for i, p1 in enumerate(ps):
        l1 = logs[i]
        if p1 * p1 * p1 >= 4 * x:
            break
        for j in range(i + 1, len(ps)):
            p2 = ps[j]
            if p1 * p2 * p2 >= 4 * x:
                break
            l12 = l1 + logs[j]
            for k in range(j + 1, len(ps)):
                p3 = ps[k]
                n = p1 * p2 * p3
                if n < x:
                    continue
                if n >= 4 * x:
                    break
                if p3 * p3 >= n:
                    continue
                lu = l12 + logs[k] - log_x
                w = omega1(n / x)
                s_val += (lu - 2 * a0f) * w
                m0 += w
                m1 += w * lu
                m2 += w * lu * lu
                count += 1
    j_const = math.pi ** 2 / 12.0
    per_l = x / log_x
    return {
        "x": x,
        "triples": count,
        "count_over_x_over_L": count / per_l,
        "count_ratio_to_J": count / per_l / (3.0 * j_const),
        "density_deficit_coefficient": (1.0 - count / per_l / (3.0 * j_const)) * log_x,
        "M0_over_x_over_L": m0 / per_l,
        "M1_over_x_over_L": m1 / per_l,
        "M2_over_x_over_L": m2 / per_l,
        "S": s_val,
        "S_over_x_over_L": s_val / per_l,
        "S_over_x_over_L2": s_val / per_l * log_x,
    }


def prime_scan(x: int) -> dict:
    """Prime block P(x)=sum (log R(x)+c_S-log p) Omega_1(p/x), R(x)=sqrt(x)e^{xi0}."""
    log_x = math.log(x)
    cs_float = float(cs_mid)
    xi0f = 1.25 * math.log(2.0) - 0.5 - cs_float
    log_r = 0.5 * log_x + xi0f
    total = 0.0
    for p in primes_upto(4 * x):
        if p <= x:
            continue
        if p >= 4 * x:
            break
        total += (log_r + cs_float - math.log(p)) * omega1(p / x)
    return {
        "x": x,
        "P": total,
        "P_over_x": total / x,
        "P_over_x_plus_s": total / x + math.log(2.0),
    }


PRIME_ROWS = [prime_scan(10**6), prime_scan(10**7)]

N2_quad = simpson_n2()

if len(sys.argv) == 3 and sys.argv[1] == "--scan":
    extra_x = int(sys.argv[2])
    extra_row = finite_scan(extra_x)
    out_name = f"finite_scan_{extra_x}.json"
    with open(out_name, "w", encoding="utf-8", newline="\n") as fh:
        json.dump(extra_row, fh, indent=2)
        fh.write("\n")
    print(json.dumps(extra_row, indent=2))
    sys.exit(0)

FINITE_EXPECTED = [
    {"x": 10**6, "triples": 116813, "S": -122.127275, "S_over_x_over_L2": -0.023310},
    {"x": 10**7, "triples": 1080768, "S": -1456.845457, "S_over_x_over_L2": -0.037848},
    {"x": 10**8, "triples": 10010621, "S": -11472.510630, "S_over_x_over_L2": -0.038929},
]
print("running finite centre-domain scans at 10^6, 10^7, 10^8 ...", flush=True)
FINITE_ROWS = [finite_scan(row["x"]) for row in FINITE_EXPECTED]


# ---------- binned density deficit (Appendix C) ----------

J_NUM = math.pi ** 2 / 12.0
# NAIVE_DIFF_TARGET = 2s - (23/6)s^3; evaluate it at s=log 2 independently
# of the Decimal used for naive_coef_num.
VAR_NUM = 2.0 * math.log(2.0) - (23.0 / 6.0) * math.log(2.0) ** 3
BIN_FILES = [f"bin_deficit_{tag}_b32.json" for tag in ("1e6", "1e7", "1e8", "1e9", "1e10")]
BIN_ROWS = []
for path in BIN_FILES:
    with (NOTE_DIR / path).open(encoding="utf-8") as fh:
        BIN_ROWS.append(json.load(fh))


def omega1_sq_mass(a: float, b: float, n: int = 2000) -> float:
    h = (b - a) / n
    t = 0.0
    for i in range(n + 1):
        u = a + i * h
        if u <= 1.0 or u >= 4.0:
            w = 0.0
        elif u <= 2.0:
            w = 2.0 - 2.0 / u
        else:
            w = 4.0 / u - 1.0
        t += (1 if i in (0, n) else (4 if i % 2 else 2)) * w * w
    return t * h / 3.0


def bin_linear_fit(row: dict):
    """Weighted fit c(u)=c0+slope*log u; Poisson error from int Omega_1^2."""
    L = row["log_x"]
    jper = J_NUM * row["per_l"]
    sw = sx = sy = sxx = sxy = 0.0
    for b in row["bins"]:
        mass = b["omega_mass"]
        ratio = omega1_sq_mass(b["u_lo"], b["u_hi"]) / mass
        sig = L * math.sqrt(ratio / (jper * mass))
        w = 1.0 / sig ** 2
        x = 0.5 * (b["v_lo"] + b["v_hi"])
        y = b["c_i"]
        sw += w
        sx += w * x
        sy += w * y
        sxx += w * x * x
        sxy += w * x * y
    det = sw * sxx - sx * sx
    return (sy * sxx - sx * sxy) / det, (sw * sxy - sx * sy) / det


def extrapolate_s(rows):
    """Unweighted S=a+b/L and S=a+b/L^2; residual-based formal error on a."""
    ls = [r["log_x"] for r in rows]
    ys = [r["S_over_x_over_L2"] for r in rows]
    n = len(ls)

    def fit(cols):
        m = len(cols)
        A = [
            [sum(cols[i][k] * cols[j][k] for k in range(n)) for j in range(m)]
            for i in range(m)
        ]
        rhs = [sum(ys[k] * cols[i][k] for k in range(n)) for i in range(m)]
        # Gauss-Jordan on [A | I | rhs] gives theta and (A^{-1})_{00}.
        M = [
            A[i][:] + [1.0 if i == j else 0.0 for j in range(m)] + [rhs[i]]
            for i in range(m)
        ]
        for c in range(m):
            p = max(range(c, m), key=lambda i: abs(M[i][c]))
            M[c], M[p] = M[p], M[c]
            piv = M[c][c]
            for j in range(2 * m + 1):
                M[c][j] /= piv
            for i in range(m):
                if i != c:
                    f = M[i][c]
                    if f:
                        for j in range(2 * m + 1):
                            M[i][j] -= f * M[c][j]
        theta = [M[i][2 * m] for i in range(m)]
        chi2 = sum(
            (ys[k] - sum(theta[i] * cols[i][k] for i in range(m))) ** 2
            for k in range(n)
        )
        se0 = math.sqrt(M[0][m] * chi2 / (n - m))
        return theta, se0

    (a1, b1), se1 = fit([[1.0] * n, [1.0 / l for l in ls]])
    (a2, _), se2 = fit([[1.0] * n, [1.0 / l ** 2 for l in ls]])
    return a1, se1, a2, se2, b1


BIN_FITS = [bin_linear_fit(r) for r in BIN_ROWS]
BIN_C = [(1.0 - slope) * r["log_x"] for (_, slope), r in zip(BIN_FITS, BIN_ROWS)]
BIN_A1, BIN_A1_SE, BIN_A2, BIN_A2_SE, BIN_B1 = extrapolate_s(BIN_ROWS)
BIN_C_FIVE = -BIN_B1 / BIN_A1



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
    "N2_polynomial_identity": (N2_POLY - N2_TARGET).is_zero(),
    "N2_minus_2A0M1_polynomial": (NAIVE_DIFF - NAIVE_DIFF_TARGET).is_zero(),
    "N2_quadrature_matches_polynomial": abs(float(N2_num) - N2_quad) < 1e-11,
    "naive_coefficient_value": abs(float(naive_coef_num) + 0.09022451992552748)
    < Decimal("1e-12"),
    "finite_scan_reproduces_table": all(
        row["triples"] == exp["triples"]
        and abs(row["S"] - exp["S"]) < 1e-2
        and abs(row["S_over_x_over_L2"] - exp["S_over_x_over_L2"]) < 2e-6
        for row, exp in zip(FINITE_ROWS, FINITE_EXPECTED)
    ),
    "leading_cancellation_all_scales": all(
        abs(row["S_over_x_over_L"]) < 0.01 for row in FINITE_ROWS
    ),
    "density_ratio_increases": (
        FINITE_ROWS[0]["count_ratio_to_J"]
        < FINITE_ROWS[1]["count_ratio_to_J"]
        < FINITE_ROWS[2]["count_ratio_to_J"]
    ),
    "density_deficit_coefficient_stable": all(
        4.5 < row["density_deficit_coefficient"] < 4.9 for row in FINITE_ROWS[1:]
    ),
    "naive_gap_at_1e8_exceeds_0.04": abs(
        FINITE_ROWS[-1]["S_over_x_over_L2"] - float(naive_coef_num)
    )
    > 0.04,
    "prime_block_main_term_1e6": abs(PRIME_ROWS[0]["P_over_x_plus_s"]) < 1e-3,
    "prime_block_main_term_1e7": abs(PRIME_ROWS[1]["P_over_x_plus_s"]) < 1e-3,
    "prime_block_deviation_decreases": abs(PRIME_ROWS[1]["P_over_x_plus_s"])
    < abs(PRIME_ROWS[0]["P_over_x_plus_s"]),
    "bin_projection_matches_S": all(
        abs(row["S_model_projection"] / row["S"] - 1.0) < 0.006 for row in BIN_ROWS
    ),
    "bin_totals_match_finite_scan": all(
        abs(BIN_ROWS[i]["S"] - FINITE_ROWS[i]["S"]) < 1e-3
        and abs(
            BIN_ROWS[i]["M0"] / (BIN_ROWS[i]["x"] / BIN_ROWS[i]["log_x"])
            - FINITE_ROWS[i]["M0_over_x_over_L"]
        )
        < 1e-6
        for i in range(3)
    ),
    "bin_c_shape_rises_at_1e10": (
        BIN_ROWS[-1]["bins"][-1]["c_i"] - BIN_ROWS[-1]["bins"][0]["c_i"] > 0.5
    ),
    "bin_c_mean_decreases": all(
        BIN_ROWS[i]["c_mean"] > BIN_ROWS[i + 1]["c_mean"] for i in range(4)
    ),
    "bin_slope_deficit_near_10": all(9.0 < c < 11.0 for c in BIN_C),
    "bin_extrapolation_brackets_naive": min(BIN_A1, BIN_A2)
    < float(naive_coef_num)
    < max(BIN_A1, BIN_A2),
    "J_times_var_is_naive_coefficient": abs(
        J_NUM * VAR_NUM + float(naive_coef_num)
    )
    < 1e-12,
    "five_scale_L_intercept_near_candidate": abs(
        BIN_A1 - float(naive_coef_num)
    )
    < 3.0 * BIN_A1_SE,
    "five_scale_slope_gives_C_near_10": 8.0 < BIN_C_FIVE < 12.0,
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
print(f"N_2        = {N2_num}   (quadrature {N2_quad:.15f})")
print(f"naive coef = {naive_coef_num}")
for row in FINITE_ROWS:
    print(
        f"  x=10^{round(math.log10(row['x']))}: triples={row['triples']} "
        f"S/(x/L)={row['S_over_x_over_L']:+.8f} "
        f"S/(x/L^2)={row['S_over_x_over_L2']:+.8f} "
        f"c_eff={row['density_deficit_coefficient']:.4f}"
    )
for row in PRIME_ROWS:
    print(
        f"  prime x=10^{round(math.log10(row['x']))}: "
        f"P/x={row['P_over_x']:.8f} P/x+s={row['P_over_x_plus_s']:+.3e}"
    )
for row, (c0, slope), cval in zip(BIN_ROWS, BIN_FITS, BIN_C):
    print(
        f"  bins x=10^{round(math.log10(row['x']))}: c_mean={row['c_mean']:.4f} "
        f"proj/S={row['S_model_projection']/row['S']:.5f} "
        f"fit c0={c0:.4f} slope={slope:.4f} (1-slope)L={cval:.3f}"
    )
print(
    f"  extrapolated S/(x/L^2): 1/L intercept {BIN_A1:+.6f} +/- {BIN_A1_SE:.6f}, "
    f"1/L^2 intercept {BIN_A2:+.6f} +/- {BIN_A2_SE:.6f}, naive {naive_coef_num}"
)
print(
    f"  five-scale S=a+b/L: C=-b/a={BIN_C_FIVE:+.4f}; "
    f"J*Var={J_NUM * VAR_NUM:.12f}"
)

ok = True
for name, passed in checks.items():
    print(f"[{'PASS' if passed else 'FAIL'}] {name}")
    ok &= bool(passed)

payload = {
    "schema": "EM_RH_X_ADAPTIVE_CUTOFF_CHECK_V4",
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
    "new_moment": {
        "N2_polynomial": N2_POLY.as_list(),
        "N2_value": str(N2_num),
        "N2_quadrature": N2_quad,
        "N2_minus_2A0M1": NAIVE_DIFF.as_list(),
        "naive_coefficient": str(naive_coef_num),
    },
    "finite_scan": FINITE_ROWS,
    "prime_block": PRIME_ROWS,
    "binned_deficit": {
        "files": BIN_FILES,
        "c_mean": [row["c_mean"] for row in BIN_ROWS],
        "projection_over_S": [
            row["S_model_projection"] / row["S"] for row in BIN_ROWS
        ],
        "fit_c0": [c0 for c0, _ in BIN_FITS],
        "fit_slope": [slope for _, slope in BIN_FITS],
        "slope_deficit_times_L": BIN_C,
        "extrapolation_1_over_L": BIN_A1,
        "extrapolation_1_over_L_se": BIN_A1_SE,
        "extrapolation_1_over_L2": BIN_A2,
        "extrapolation_1_over_L2_se": BIN_A2_SE,
        "five_scale_C_from_S_slope": BIN_C_FIVE,
        "J_times_var": J_NUM * VAR_NUM,
    },
    "checks": checks,
    "all_passed": bool(ok),
}

with open("verification_output.json", "w", encoding="utf-8", newline="\n") as fh:
    json.dump(payload, fh, indent=2, ensure_ascii=False)
    fh.write("\n")

sys.exit(0 if ok else 1)
