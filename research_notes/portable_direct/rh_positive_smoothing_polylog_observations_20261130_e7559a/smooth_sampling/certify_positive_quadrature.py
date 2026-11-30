#!/usr/bin/env python3
"""Exact rational author checks for round 13 positive log quadrature.

No prime/zero data or old certificates are loaded.  Polynomial root enclosures,
Lagrange-integral weight enclosures and moment enclosures use Fraction only.
The analytic infinite-dimensional assertions are proved in the accompanying md.
"""
from __future__ import annotations

import argparse
import hashlib
import json
from dataclasses import dataclass
from fractions import Fraction as F
from math import factorial, gcd, lcm
from pathlib import Path


def trim(p):
    p = list(p)
    while len(p) > 1 and p[-1] == 0:
        p.pop()
    return p


def padd(p, q):
    out = [F(0)] * max(len(p), len(q))
    for j, v in enumerate(p):
        out[j] += v
    for j, v in enumerate(q):
        out[j] += v
    return trim(out)


def pscale(p, a):
    return trim([v * a for v in p])


def pmul(p, q):
    out = [F(0)] * (len(p) + len(q) - 1)
    for i, a in enumerate(p):
        for j, b in enumerate(q):
            out[i + j] += a * b
    return trim(out)


def pderiv(p):
    return trim([F(j) * p[j] for j in range(1, len(p))] or [F(0)])


def peval(p, x):
    out = F(0)
    for a in reversed(p):
        out = out * x + a
    return out


def pdiv(p, q):
    p, q = trim(p), trim(q)
    assert q != [F(0)]
    out = [F(0)] * max(1, len(p) - len(q) + 1)
    while p != [F(0)] and len(p) >= len(q):
        shift, a = len(p) - len(q), p[-1] / q[-1]
        out[shift] = a
        for j, b in enumerate(q):
            p[j + shift] -= a * b
        p = trim(p)
    return trim(out), p


def primitive_positive_scale(p):
    """Scale by a positive rational, preserving every Sturm sign."""
    p = trim(p)
    if p == [F(0)]:
        return p
    denominator = lcm(*(v.denominator for v in p))
    ints = [v.numerator * (denominator // v.denominator) for v in p]
    divisor = gcd(*(abs(v) for v in ints))
    return [F(v // divisor) for v in ints]


def sturm_sequence(p):
    seq = [primitive_positive_scale(p), primitive_positive_scale(pderiv(p))]
    while seq[-1] != [F(0)]:
        _, r = pdiv(seq[-2], seq[-1])
        if r == [F(0)]:
            break
        seq.append(primitive_positive_scale(pscale(r, F(-1))))
    return seq


def variations(seq, x):
    vals = [peval(p, x) for p in seq]
    signs = [1 if v > 0 else -1 for v in vals if v]
    return sum(a != b for a, b in zip(signs, signs[1:]))


class ExactInteriorRoot(Exception):
    def __init__(self, root):
        self.root = root


def positive_root_intervals(p, bits):
    """Certified positive roots in (0,1), with exact rational roots handled."""
    work, exact = list(p), []
    target = F(1, 2**bits)
    while True:
        seq = sturm_sequence(work)
        assert peval(work, F(0)) and peval(work, F(1))
        count = variations(seq, F(0)) - variations(seq, F(1))
        out = []

        def recurse(a, b, count_here):
            if count_here == 0:
                return
            if count_here == 1 and b - a <= target:
                out.append((a, b))
                return
            mid = (a + b) / 2
            if peval(work, mid) == 0:
                raise ExactInteriorRoot(mid)
            left = variations(seq, a) - variations(seq, mid)
            recurse(a, mid, left)
            recurse(mid, b, count_here - left)

        try:
            recurse(F(0), F(1), count)
            return sorted(exact + out)
        except ExactInteriorRoot as found:
            exact.append((found.root, found.root))
            work, remainder = pdiv(work, [-found.root, F(1)])
            assert remainder == [F(0)]


@dataclass(frozen=True)
class I:
    lo: F
    hi: F

    def __post_init__(self):
        assert self.lo <= self.hi

    @staticmethod
    def exact(x):
        return I(F(x), F(x))

    def __add__(self, other):
        if not isinstance(other, I):
            other = I.exact(other)
        return I(self.lo + other.lo, self.hi + other.hi)

    __radd__ = __add__

    def __neg__(self):
        return I(-self.hi, -self.lo)

    def __sub__(self, other):
        if not isinstance(other, I):
            other = I.exact(other)
        return self + (-other)

    def __mul__(self, other):
        if not isinstance(other, I):
            other = I.exact(other)
        values = [self.lo * other.lo, self.lo * other.hi,
                  self.hi * other.lo, self.hi * other.hi]
        return I(min(values), max(values))

    __rmul__ = __mul__

    def __truediv__(self, other):
        if not isinstance(other, I):
            other = I.exact(other)
        assert not other.lo <= 0 <= other.hi
        inv = I(F(1) / other.hi, F(1) / other.lo)
        return self * inv

    def power(self, k):
        assert k >= 0
        out = I.exact(1)
        for _ in range(k):
            out = out * self
        return out

    def contains(self, x):
        return self.lo <= x <= self.hi

    def data(self):
        return {"lo": str(self.lo), "hi": str(self.hi)}


def ipmul(p, q):
    out = [I.exact(0) for _ in range(len(p) + len(q) - 1)]
    for i, a in enumerate(p):
        for j, b in enumerate(q):
            out[i + j] = out[i + j] + a * b
    return out


def integrate_exact(p):
    return sum((F(2, j + 1) * a for j, a in enumerate(p) if j % 2 == 0), F(0))


def lagrange_weight_intervals(roots):
    weights = []
    for i, ri in enumerate(roots):
        poly, denominator = [I.exact(1)], I.exact(1)
        for j, rj in enumerate(roots):
            if i == j:
                continue
            poly = ipmul(poly, [-rj, I.exact(1)])
            denominator = denominator * (ri - rj)
        integral = I.exact(0)
        for j, a in enumerate(poly):
            if j % 2 == 0:
                integral = integral + (a / denominator) * F(2, j + 1)
        weights.append(integral)
    return weights


def ceil_fraction(x):
    return -((-x.numerator) // x.denominator)


def legendre_polynomials(max_m):
    ps = [[F(1)], [F(0), F(1)]]
    for m in range(1, max_m):
        term1 = pscale([F(0)] + ps[m], F(2 * m + 1, m + 1))
        term2 = pscale(ps[m - 1], F(-m, m + 1))
        ps.append(padd(term1, term2))
    return ps


def check_gauss(m, p, margin):
    assert len(p) == m + 1
    assert peval(p, F(1)) == 1 and peval(p, F(-1)) == (-1)**m
    for j in range(m):
        assert integrate_exact([F(0)] * j + p) == 0
    odd = m % 2 == 1
    reduced = p[1:] if odd else p
    bits = 6 * m + margin
    positives = positive_root_intervals(reduced, bits) if len(reduced) > 1 else []
    roots = [I(-b, -a) for a, b in reversed(positives)]
    if odd:
        roots.append(I.exact(0))
    roots += [I(a, b) for a, b in positives]
    assert len(roots) == m
    assert all(-1 < ri.lo <= ri.hi < 1 for ri in roots)
    assert all(a.hi < b.lo for a, b in zip(roots, roots[1:]))
    weights = lagrange_weight_intervals(roots)
    assert all(w.lo > 0 for w in weights)
    moment_records = []
    for degree in range(2 * m):
        enclosure = sum((w * r.power(degree) for r, w in zip(roots, weights)), I.exact(0))
        target = F(2, degree + 1) if degree % 2 == 0 else F(0)
        assert enclosure.contains(target)
        moment_records.append({"degree": degree, "target": str(target), "enclosure": enclosure.data()})

    k, q, count, M = m, 4 * (m + 1), 4 * m * (m + 1), 2**(6 * m + 7)
    probabilities = [w / (2 * q) for w in weights]
    assert all(p.hi - p.lo <= F(1, M) for p in probabilities)
    numerators = [ceil_fraction(M * p.hi) for p in probabilities]
    assert all(a >= 1 for a in numerators)
    denominator = q * sum(numerators)
    assert denominator <= M + 2 * count
    rational_weights = [F(a, denominator) for a in numerators]
    assert q * sum(rational_weights) == 1
    exact_l1_upper = q * sum(max(abs(w - p.lo), abs(w - p.hi))
                              for w, p in zip(rational_weights, probabilities))
    assert exact_l1_upper <= F(1, 2**(4 * k))
    assert F(4 * count, M) <= F(1, 2**(4 * k))
    return {
        "gauss_degree": m,
        "root_isolation_bits": bits,
        "sturm_isolated_roots": [r.data() for r in roots],
        "positive_lagrange_integral_weight_intervals": [w.data() for w in weights],
        "orthogonal_moments_exact": m,
        "gauss_moment_enclosures": moment_records,
        "q": q,
        "composite_node_count_before_any_integer_merging": count,
        "dyadic_M": M,
        "per_cell_integer_numerators": numerators,
        "common_denominator_all_cells": denominator,
        "positive_rational_weights_sum_exact": "1",
        "certified_total_l1_error_upper": str(exact_l1_upper),
        "required_total_l1_error_upper": str(F(1, 2**(4 * k))),
        "common_denominator_bit_length": denominator.bit_length(),
    }


def main():
    parser = argparse.ArgumentParser()
    base = Path(__file__).resolve().parent
    parser.add_argument("--input", type=Path, default=base / "positive_quadrature_inputs.json")
    parser.add_argument("--output", type=Path, default=base / "positive_quadrature_certificate.json")
    args = parser.parse_args()
    input_bytes = args.input.read_bytes()
    config = json.loads(input_bytes)
    degrees = config["gauss_degrees"]
    assert degrees == sorted(set(degrees)) and min(degrees) >= 1
    ps = legendre_polynomials(max(degrees))
    checks = [check_gauss(m, ps[m], config["root_bits_margin"]) for m in degrees]

    widths, R = [], F(1)
    for j in range(1, config["width_checks"] + 1):
        u = F(1, 4 * j * (j + 1))
        r = 1 + u
        assert r == F((2 * j + 1)**2, 4 * j * (j + 1))
        reciprocal_bound = (1 + u) / u
        assert reciprocal_bound <= F(9, 2) * j * (j + 1)
        R *= r
        assert R < F(4, 3)
        widths.append({"j": j, "r_j": str(r), "inverse_h_upper_from_log_inequality": str(reciprocal_bound)})

    parameter_checks = []
    for k in range(1, config["parameter_windows"] + 1):
        N, M = 4 * k * (k + 1), 2**(6 * k + 7)
        assert factorial(2 * k + 1) <= (k + 1)**(2 * k + 1)
        assert N <= 32 * k * k
        assert k * k <= 4**k
        assert F(4 * N, M) <= F(1, 2**(4 * k))
        assert M + 2 * N < 2 * M
        parameter_checks.append({"k": k, "m": k, "q": 4 * (k + 1), "N": N,
                                 "M": M, "weight_l1_upper": str(F(4 * N, M)),
                                 "denominator_bit_bound": 6 * k + 8})

    exp_lower = sum((F(7, 10)**j / factorial(j) for j in range(5)), F(0))
    assert exp_lower > 2
    assert F(63, 80) < F(4, 5)
    assert 32 * 16**8 < 25**8
    assert 81 * 8 < 1024
    certificate = {
        "schema": "EM-R13-POSITIVE-QUADRATURE-CERTIFICATE-1",
        "status": "PASS_AUTHOR_EXACT_RATIONAL_CHECKS_NOT_INDEPENDENT_REVIEW",
        "input_sha256": hashlib.sha256(input_bytes).hexdigest(),
        "script_sha256": hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
        "scope": {"prime_queries": 0, "zero_queries": 0, "old_certificate_reads": 0,
                  "actual_G_or_F_values": 0, "Mellin_or_RH_infinite_assertions_numerically_certified": False},
        "counts": {"gauss_degrees": len(degrees), "isolated_gauss_roots": sum(degrees),
                   "strictly_positive_base_weight_intervals": sum(degrees),
                   "exact_orthogonal_moments": sum(degrees),
                   "gauss_moment_enclosures": sum(2 * m for m in degrees),
                   "positive_rational_composite_weights_counting_cell_copies": sum(4 * m * (m + 1) for m in degrees),
                   "width_inequalities": len(widths), "parameter_windows": len(parameter_checks)},
        "rational_constants": {"exp_0p7_fourth_taylor_lower": str(exp_lower),
                               "log2_upper": "7/10", "nine_log2_over_eight_upper": "63/80",
                               "comparison_upper": "4/5", "left_integer": 32 * 16**8,
                               "right_integer": 25**8,
                               "optional_stronger_grid_left_integer": 81 * 8,
                               "optional_stronger_grid_right_integer": 1024},
        "gauss_checks": checks,
        "width_checks": widths,
        "parameter_checks": parameter_checks,
    }
    args.output.write_text(json.dumps(certificate, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(json.dumps({"status": certificate["status"], "counts": certificate["counts"],
                      "output_sha256": hashlib.sha256(args.output.read_bytes()).hexdigest()},
                     ensure_ascii=False, sort_keys=True))


if __name__ == "__main__":
    main()
