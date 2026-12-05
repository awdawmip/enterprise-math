"""Exact new window moments and scale-boundary identities for Round21."""
from __future__ import annotations

from fractions import Fraction as Q
import argparse
import json
from pathlib import Path

import sympy as sp


def _psi(t: Q) -> Q:
    if t <= 1:
        return Q(1)
    if t >= 2:
        return Q(0)
    return 1 - 3 * (t - 1) ** 2 + 2 * (t - 1) ** 3


def _chi(t: Q) -> Q:
    return _psi(t) - _psi(2 * t)


def _omega(x: Q, n: int) -> Q:
    if x < n <= 2 * x:
        return 2 - 2 * x / n
    if 2 * x < n < 4 * x:
        return 4 * x / n - 1
    return Q(0)


def generate() -> dict:
    t = sp.symbols("t", positive=True)
    s, z = sp.symbols("s z")
    p = 2 * t**3 - 9 * t**2 + 12 * t - 4
    chi_lo, chi_hi = sp.expand(1 - p.subs(t, 2 * t)), p
    log2 = sp.log(2)
    moments = []
    for j in (0, 1):
        value = (
            sp.integrate(chi_lo * sp.log(t)**j / t, (t, sp.Rational(1, 2), 1))
            + sp.integrate(chi_hi * sp.log(t)**j / t, (t, 1, 2))
        )
        moments.append(sp.expand_log(value, force=True))
    expected = [log2, sp.Rational(19, 6) * log2 - sp.Rational(9, 2) * log2**2]
    for got, want in zip(moments, expected):
        assert sp.simplify(got - want) == 0
    I = 12 - 16 * log2
    c_chi = I * (moments[1] + log2**2)
    assert sp.simplify(c_chi - I * log2 * (sp.Rational(19, 6) - sp.Rational(7, 2) * log2)) == 0

    # Here z stands for 2**s; compare the original polynomial integral with
    # its integration-by-parts form without imposing numerical frequencies.
    psi_mellin_direct = (
        1 / s
        + 2 * (8 * z - 1) / (s + 3)
        - 9 * (4 * z - 1) / (s + 2)
        + 12 * (2 * z - 1) / (s + 1)
        - 4 * (z - 1) / s
    )
    psi_mellin_parts = (
        -6 * (8 * z - 1) / (s + 3)
        + 18 * (4 * z - 1) / (s + 2)
        - 12 * (2 * z - 1) / (s + 1)
    ) / s
    assert sp.cancel(psi_mellin_direct - psi_mellin_parts) == 0
    chi_mellin = sp.factor((1 - 1 / z) * psi_mellin_parts)
    assert sp.cancel(chi_mellin.subs(z, 1)) == 0

    # A genuinely fractional-knot source with nonzero lower and upper edges.
    # This is an auxiliary exact kernel example, not a new original G query.
    q = {}
    for n in range(1, 17):
        x = Q(n)
        value = _omega(x, 3) - 2 * _omega(x, 15)
        q[n] = value**2 / x**2
    energies = {
        k: sum((_chi(Q(n, 2**k)) * q[n] for n in range(1, 17)), Q())
        for k in range(1, 4)
    }
    cumulative = sum((q[n] for n in range(1, 9)), Q())
    upper = sum((_psi(Q(n, 8)) * q[n] for n in range(9, 16)), Q())
    lower = sum((_psi(Q(n)) * q[n] for n in range(1, 17)), Q())
    assert lower == Q(1, 9)
    assert upper > 0
    assert sum(energies.values(), Q()) == cumulative + upper - lower
    for n in range(1, 17):
        assert sum((_chi(Q(n, 2**k)) for k in range(1, 4)), Q()) == _psi(Q(n, 8)) - _psi(Q(n))

    return {
        "schema": "EM_R21_DIAGONAL_WINDOW_IDENTITIES_V1",
        "status": "PASS",
        "chi_pieces": [str(chi_lo), str(chi_hi)],
        "mass": str(expected[0]),
        "log_moment": str(expected[1]),
        "c_chi": "d*(19/6-(7/2)*log(2)), d=(12-16*log(2))*log(2)",
        "psi_mellin": str(sp.factor(psi_mellin_parts)),
        "chi_mellin": str(chi_mellin),
        "nonzero_dyadic_alias_factor": "z-1, z=2**s; s=2*pi*i*m/log(2), m nonzero integer",
        "auxiliary_source": "Omega_x(3)-2*Omega_x(15)",
        "windows": {str(k): str(v) for k, v in energies.items()},
        "sum_windows": str(sum(energies.values(), Q())),
        "closed_cumulative_to_8": str(cumulative),
        "true_upper_edge": str(upper),
        "true_lower_edge": str(lower),
        "cost_per_generation": {
            "symbolic_definite_integrals": 4,
            "auxiliary_kernel_calls": 32,
            "auxiliary_q_values": 16,
            "dyadic_partition_checks": 16,
            "ordinary_G_queries": 0,
            "prime_sieves": 0,
            "certified_prime_log_series": 0,
            "zero_queries": 0,
            "old_Dickman_integral_recomputations": 0,
            "old_main_program_executions": 0,
        },
    }


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--output", type=Path, default=Path(__file__).with_name("diagonal_window_certificate.json"))
    args = parser.parse_args()
    content = json.dumps(generate(), ensure_ascii=False, indent=2, sort_keys=True) + "\n"
    args.output.write_text(content, encoding="utf-8")
    print(json.dumps({"status": "PASS", "output": str(args.output)}))


if __name__ == "__main__":
    main()
