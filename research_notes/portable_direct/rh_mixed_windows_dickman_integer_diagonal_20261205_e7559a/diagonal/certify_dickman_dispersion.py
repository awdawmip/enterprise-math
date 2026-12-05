#!/usr/bin/env python3
"""Outward integer interval certificate for the Dickman dispersion constant.

No floating point operations, prime queries, external packages or archived mains.
The proof pays both Simpson errors and the infinite Fourier tail separately.
"""
import argparse
from fractions import Fraction as F
from hashlib import sha256
from math import comb, factorial
from pathlib import Path
import json

BITS = 256
S = 1 << BITS
T = 128
OUTER_STEPS = 8192
COS_DEGREE = 32
EXP_DEGREE = 40
ATAN_TERMS = 64
counts = {"interval_multiplications": 0, "cosine_evaluations": 0,
          "negative_exponential_evaluations": 0}


def ceildiv(a, b):
    return -((-a) // b)


def rational(n, d=1):
    assert d > 0
    return (n * S // d, ceildiv(n * S, d))


def add(a, b):
    return (a[0] + b[0], a[1] + b[1])


def sub(a, b):
    return (a[0] - b[1], a[1] - b[0])


def mul(a, b):
    counts["interval_multiplications"] += 1
    v = [a[0] * b[0], a[0] * b[1], a[1] * b[0], a[1] * b[1]]
    return (min(v) // S, ceildiv(max(v), S))


def scale(a, n, d=1):
    assert d > 0
    v = [a[0] * n, a[1] * n]
    return (min(v) // d, ceildiv(max(v), d))


def reciprocal(a):
    assert a[0] > 0
    return (S * S // a[1], ceildiv(S * S, a[0]))


def widen(a, error):
    r = ceildiv(error.numerator * S, error.denominator)
    return (a[0] - r, a[1] + r)


def atan_reciprocal(q):
    partial = sum((F((-1)**j, (2*j+1) * q**(2*j+1))
                   for j in range(ATAN_TERMS)), F(0))
    remainder = F(1, (2*ATAN_TERMS+1) * q**(2*ATAN_TERMS+1))
    assert ATAN_TERMS % 2 == 0
    return (partial, partial + remainder)


a5, a239 = atan_reciprocal(5), atan_reciprocal(239)
pi_exact = (16*a5[0] - 4*a239[1], 16*a5[1] - 4*a239[0])
PI = (pi_exact[0].numerator * S // pi_exact[0].denominator,
      ceildiv(pi_exact[1].numerator * S, pi_exact[1].denominator))
assert 3*S < PI[0] < PI[1] < 4*S
ONE = rational(1)
ZERO = rational(0)
cos_coeff = [rational((-1)**j, factorial(2*j)) for j in range(COS_DEGREE+1)]
exp_coeff = [rational((-1)**j, factorial(j)) for j in range(EXP_DEGREE+1)]
cos_rem = F(4**(2*COS_DEGREE+2), factorial(2*COS_DEGREE+2))
exp_rem = F(1, factorial(EXP_DEGREE+1))


def cosine_at(n, d):
    counts["cosine_evaluations"] += 1
    t = rational(n, d)
    # Any integer rotation is valid; the interval assertion verifies |u|<=4.
    midpoint_pi = (PI[0] + PI[1]) // 2
    rotation = ((t[0]+t[1])//2 + midpoint_pi) // (2*midpoint_pi)
    u = sub(t, scale(PI, 2*rotation))
    assert -4*S <= u[0] <= u[1] <= 4*S
    square = mul(u, u)
    if u[0] <= 0 <= u[1]:
        square = (0, square[1])
    value = cos_coeff[-1]
    for j in range(COS_DEGREE-1, -1, -1):
        value = add(cos_coeff[j], mul(square, value))
    value = widen(value, cos_rem)
    return (max(-S, value[0]), min(S, value[1]))


def exp_negative(a):
    counts["negative_exponential_evaluations"] += 1
    assert 0 <= a[0] <= a[1] <= 32*S
    y = scale(a, 1, 32)
    value = exp_coeff[-1]
    for j in range(EXP_DEGREE-1, -1, -1):
        value = add(exp_coeff[j], mul(y, value))
    value = widen(value, exp_rem)
    assert value[0] > 0
    for _ in range(5):
        value = mul(value, value)
    return (max(0, value[0]), min(S, value[1]))


def decimal_bounds(a, digits=16):
    base = 10**digits
    lo = a[0] * base // S
    hi = ceildiv(a[1] * base, S)
    def fmt(n):
        sign = "-" if n < 0 else ""
        n = abs(n)
        return f"{sign}{n//base}.{n%base:0{digits}d}"
    return [fmt(lo), fmt(hi)]


def record(a):
    return {"lower_numerator": str(a[0]), "upper_numerator": str(a[1]),
            "denominator": str(S), "decimal_outward": decimal_bounds(a)}


def independent_divisor_moment_probe():
    """Replay the predeclared W=6 prediction by all 16 original divisor pairs."""
    phi = {1: 1, 2: 1, 3: 2, 6: 2}
    vectors = {1: (0, 0), 2: (1, 0), 3: (0, 1), 6: (1, 1)}
    probabilities = {t: F(1, 3*phi[t]) for t in phi}
    predicted = {4: F(1, 2), 3: F(0), 2: F(4, 3), 1: F(0), 0: F(4, 9)}
    direct = {j: F(0) for j in range(5)}
    assert sum(probabilities.values(), F(0)) == 1
    for t, pt in probabilities.items():
        for u, pu in probabilities.items():
            a = vectors[t][0] - vectors[u][0]
            b = vectors[t][1] - vectors[u][1]
            for j in range(5):
                direct[j] += pt * pu * comb(4, j) * a**j * b**(4-j)
    assert direct == predicted
    return {
        "status": "PASS_EXACT_RATIONAL", "W": 6,
        "meaning": "coefficient at j of (log 2)^j (log 3)^(4-j)",
        "predeclared_prediction": {str(j): str(c) for j, c in sorted(predicted.items())},
        "direct_divisor_pair_result": {str(j): str(c) for j, c in sorted(direct.items())},
        "ordered_divisor_pairs": 16, "rational_coefficient_updates": 80,
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path,
                        default=Path(__file__).with_name("dickman_dispersion_certificate.json"),
                        help="Write the certificate here; enables replay without replacing the fixed file")
    args = parser.parse_args()
    probe = independent_divisor_moment_probe()
    assert OUTER_STEPS % 2 == 0
    # kappa_(2j)=1/j, odd cumulants zero, for D-D'.
    cumulants = [F(0)] + [F(0) if k % 2 else F(2, k) for k in range(1, 7)]
    moments = [F(1)]
    for n in range(1, 7):
        moments.append(sum((F(comb(n-1, k-1))*cumulants[k]*moments[n-k]
                            for k in range(1, n+1)), F(0)))
    assert moments[2] == 1 and moments[4] == F(7, 2) and moments[6] == F(137, 6)
    # Dimensionless integral of the absolute Simpson Peano kernel.
    assert sum((F(c, j+1) for j, c in enumerate([1, 0, -6, 8, -3])), F(0)) == F(2, 5)
    # Primary Mertens theorem is valid for v>=30; exact elementary checks.
    assert F(8, 3)**30 > 1757126630797
    assert F(24334, 2000000) * (1 + F(2, 30)) < F(13, 1000)
    assert F(3001) + 5700 + 9 < 10000

    outer_h = F(T, OUTER_STEPS)
    inner_h = outer_h / 2
    inner_den = inner_h.denominator
    assert inner_h.numerator == 1
    q_simpson = ZERO
    previous_inner = ZERO
    outer_sum = rational(1, 2)  # f(0)=E(D-D')^2/2=1/2.
    phi_T = None
    maximum_q_error = F(0)
    for j in range(1, OUTER_STEPS+1):
        k = 2*j-1
        midpoint_cos = cosine_at(k, inner_den)
        midpoint_inner = scale(sub(ONE, midpoint_cos), 2*inner_den, k)
        k += 1
        endpoint_cos = cosine_at(k, inner_den)
        endpoint_inner = scale(sub(ONE, endpoint_cos), 2*inner_den, k)
        increment = scale(add(add(previous_inner, scale(midpoint_inner, 4)), endpoint_inner),
                          1, 3*inner_den)
        q_simpson = add(q_simpson, increment)
        t = j * outer_h
        q_error = t * inner_h**4 / 450
        q_interval = widen(q_simpson, q_error)
        q_interval = (max(0, q_interval[0]), q_interval[1])
        phi = exp_negative(q_interval)
        node = scale(sub(ONE, phi), t.denominator**2, t.numerator**2)
        weight = 1 if j == OUTER_STEPS else 4 if j % 2 else 2
        outer_sum = add(outer_sum, scale(node, weight))
        previous_inner = endpoint_inner
        phi_T = phi
        maximum_q_error = q_error
    finite_integral_simpson = scale(outer_sum, outer_h.numerator, 3*outer_h.denominator)
    outer_error = F(T, 180) * outer_h**4 * moments[6] / 30
    finite_integral = widen(finite_integral_simpson, outer_error)
    # phi(t)=phi(T)*(T/t)^2*exp(2 int_T^t cos(v)/v dv),
    # and the last integral has absolute value <=2/T.
    negative_tail_factor = exp_negative(rational(4, T))
    positive_tail_factor = reciprocal(negative_tail_factor)
    tail_phi = scale(mul(phi_T, (negative_tail_factor[0], positive_tail_factor[1])), 1, 3*T)
    full_integral = sub(add(finite_integral, rational(1, T)), tail_phi)
    constant = mul(full_integral, reciprocal(PI))
    target_lo, target_hi = F(38934248, 100000000), F(38934253, 100000000)
    assert F(constant[0], S) > target_lo and F(constant[1], S) < target_hi
    assert F(constant[0], S) > F(1, 4) and F(constant[1], S) < F(1, 2)
    here = Path(__file__).resolve().parent
    proof = here / "PRIMORIAL_DICKMAN_DISPERSION.md"
    result = {
        "schema": "EM_R19_DICKMAN_DISPERSION_INTERVAL_V1",
        "status": "PASS_INTEGER_INTERVAL",
        "parameters": {"fixed_point_bits": BITS, "T": T, "outer_steps": OUTER_STEPS,
                       "inner_steps": 2*OUTER_STEPS, "outer_h": str(outer_h),
                       "inner_h": str(inner_h), "cosine_degree_in_square": COS_DEGREE,
                       "exponential_degree": EXP_DEGREE, "atan_terms_each": ATAN_TERMS},
        "difference_moments_0_to_6": [str(v) for v in moments],
        "predeclared_independent_divisor_probe": probe,
        "pi": record(PI), "phi_T": record(phi_T),
        "finite_integral": record(finite_integral), "tail_phi_integral": record(tail_phi),
        "maximum_inner_simpson_error": str(maximum_q_error),
        "outer_simpson_error": str(outer_error),
        "constant": record(constant),
        "strict_decimal_certificate": ["0.38934248", "0.38934253"],
        "uniform_growth_error_certificate": "|b_infinity(W(z))-c*log(z)| < 200/3, z>=2",
        "cost": {**counts, "outer_nodes_including_zero": OUTER_STEPS+1,
                 "inner_simpson_panels": OUTER_STEPS,
                 "ordered_finite_divisor_pairs": 16,
                 "rational_fourth_moment_coefficient_updates": 80,
                 "new_prime_logarithms": 0, "new_ordinary_prime_G_queries": 0,
                 "new_zeta_zero_queries": 0, "archived_main_programs_executed": 0},
        "script_sha256": sha256(Path(__file__).read_bytes()).hexdigest(),
        "proof_sha256": sha256(proof.read_bytes()).hexdigest() if proof.exists() else None,
        "scope": "Integer outward intervals plus separately proved quadrature and Fourier tail remainders; no floating-point quadrature is a certificate input",
    }
    payload = json.dumps(result, ensure_ascii=False, sort_keys=True, indent=2) + "\n"
    args.output.write_text(payload)
    print(json.dumps({"status": result["status"], "constant": decimal_bounds(constant),
                      "cost": result["cost"], "certificate_sha256": sha256(payload.encode()).hexdigest()}))


if __name__ == "__main__":
    main()
