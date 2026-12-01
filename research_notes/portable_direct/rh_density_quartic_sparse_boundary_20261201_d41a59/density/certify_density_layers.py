#!/usr/bin/env python3
"""Exact rational payments for the reflection/density-layer sign theorem.

No prime sieve, zero evaluation, or prior certificate generator is run.
The input density bounds are published theorems, not proved by this script.
"""
from __future__ import annotations

import argparse
from functools import lru_cache
from fractions import Fraction as F
import hashlib
import json
from pathlib import Path


def digest(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def root_floor(value: int, degree: int) -> int:
    if degree == 1 or value < 2:
        return value
    root = 1 << ((value.bit_length() + degree - 1) // degree)
    while True:
        nxt = ((degree - 1) * root + value // root ** (degree - 1)) // degree
        if nxt >= root:
            break
        root = nxt
    assert root ** degree <= value < (root + 1) ** degree
    return root


@lru_cache(maxsize=None)
def power_interval(base: int, exponent: F, digits: int) -> tuple[F, F]:
    """Enclose base**(p/q) by integer qth-root comparisons only."""
    assert base >= 1 and exponent >= 0
    p, q = exponent.numerator, exponent.denominator
    if p == 0:
        return F(1), F(1)
    scale = 10 ** digits
    target = base ** p * scale ** q
    root = root_floor(target, q)
    exact = root ** q == target
    return F(root, scale), F(root if exact else root + 1, scale)


def exp_interval(value: F, degree: int = 160) -> tuple[F, F]:
    assert 0 <= value < degree + 2
    term = F(1)
    total = term
    for j in range(1, degree + 1):
        term *= value / j
        total += term
    remainder = term * value / (degree + 1) / (1 - value / (degree + 2))
    return total, total + remainder


def outward(value: F, digits: int = 35) -> dict[str, str]:
    scale = 10 ** digits
    lo = value.numerator * scale // value.denominator
    hi = -((-value.numerator * scale) // value.denominator)
    def fmt(number: int) -> str:
        sign = '-' if number < 0 else ''
        digits_text = str(abs(number)).rjust(digits + 1, '0')
        return sign + digits_text[:-digits] + '.' + digits_text[-digits:]
    return {'lower': fmt(lo), 'upper': fmt(hi), 'rational': str(value)}


@lru_cache(maxsize=None)
def q_interval(sigma: F, x: int, digits: int) -> tuple[F, F]:
    """q_sigma(x)=(f_sigma(x)+f_(1-sigma)(x))/(2 sqrt(x))."""
    assert F(1, 2) <= sigma <= 1
    lo = hi = F(0)
    for multiplier, coefficient in ((4, 1), (2, 3), (1, 2)):
        for exponent in (sigma, 1 - sigma):
            a, b = power_interval(multiplier * x, exponent, digits)
            lo += coefficient * a
            hi += coefficient * b
    root_lo, root_hi = power_interval(x, F(1, 2), digits)
    return lo / (2 * root_hi), hi / (2 * root_lo)


def density_upper(sigma: F, row: dict, version: str, h: int, digits: int) -> F:
    if version == 'CS2025Cor1':
        a = 3 * (1 - sigma) / (2 - sigma)
        b = (7 - 5 * sigma) / (2 - sigma)
    else:
        a = F(8, 3) * (1 - sigma)
        b = (5 - 2 * sigma) if version == 'KLN2018' else (6 - 4 * sigma)
    first_denominator = 2 - a - b / 28
    second_denominator = 2 - F(2, 28)
    assert first_denominator > 0
    hp = power_interval(h, a, digits)[1]
    lp = power_interval(29, b, digits)[1]
    return F(8, h ** 2) * (
        F(row['A']) * hp * lp / first_denominator
        + F(row['B']) * 29 ** 2 / second_denominator
        + F(row.get('C', '0')) * 29 / (2 - F(1, 28))
    )


def evaluate_case(case: dict, inp: dict, prior: dict) -> dict:
    version = case['density_source']
    h, digits, x = inp['verified_height'], inp['root_digits'], case['x_upper']
    r = F(inp['total_zero_tail_upper'])
    delta = F(prior['delta_lower']['lower'])
    source_versions = ['CS2025v2', 'CS2025Cor1'] if version == 'CS2025combined' else [version]
    assert all(h >= inp['density_sources'][source_version]['height_threshold']
               for source_version in source_versions)
    rows = [dict(row, source_formula=source_version)
            for source_version in source_versions
            for row in inp['density_sources'][source_version]['rows']]
    if version == 'KLN2018':
        grid = [F(row['sigma']) for row in rows] + [F(1)]
    else:
        denominator = case['sigma_grid_denominator']
        first = denominator // 2 if version == 'CS2025combined' else 5 * denominator // 8
        grid = sorted(set([F(1, 2)] + [F(i, denominator) for i in range(first, denominator + 1)]))
    assert grid == sorted(set(grid)) and grid[-1] == 1
    q0_upper = q_interval(grid[0], x, digits)[1]
    total = q0_upper * r
    ledger = []
    for left, right in zip(grid, grid[1:]):
        if version == 'KLN2018':
            applicable = [row for row in rows if F(row['sigma']) == left]
        else:
            applicable = [row for row in rows if F(row['sigma_lower']) <= left <= F(row['sigma_upper'])]
        choices = [(r, 'total_zero_tail')]
        for index, row in enumerate(applicable):
            choices.append((density_upper(left, row, row['source_formula'], h, digits), f'density_row_{index}'))
        mass_upper, selected = min(choices)
        increment_upper = q_interval(right, x, digits)[1] - q_interval(left, x, digits)[0]
        assert increment_upper > 0
        payment = increment_upper * mass_upper
        total += payment
        ledger.append({
            'sigma_left': str(left), 'sigma_right': str(right),
            'applicable_source_rows': applicable, 'selected_bound': selected,
            'mass_upper': outward(mass_upper),
            'q_increment_upper': outward(increment_upper),
            'payment_upper': outward(payment),
        })
    sqrt_two_upper = F(283, 200)
    assert sqrt_two_upper ** 2 > 2
    square_payment = 2 * sqrt_two_upper / 1280
    low_spectrum_payment = 4 * sqrt_two_upper * r
    background_payment = F(2, 10 ** 7)
    margin = delta - square_payment - low_spectrum_payment - background_payment - total
    target = F(inp['target_G_over_sqrt_x'])
    assert margin > target
    assert inp['analytic_x_lower'] <= prior['conclusion']['all_real_x_in'][1]
    return {
        'density_source': version,
        'analytic_real_interval': [inp['analytic_x_lower'], x],
        'combined_real_interval': [1, x],
        'sigma_nodes': [str(value) for value in grid],
        'number_of_density_thresholds': sum(bool(row['applicable_source_rows']) for row in ledger),
        'initial_mass_payment': outward(q0_upper * r),
        'layer_payments': ledger,
        'high_spectrum_payment_upper': outward(total),
        'square_payment_upper': outward(square_payment),
        'low_spectrum_adjustment_upper': outward(low_spectrum_payment),
        'integer_background_payment_upper': outward(background_payment),
        'normalized_G_lower': outward(margin),
        'surplus_over_target': outward(margin - target),
        'strict_G_over_sqrt_x': str(target),
    }


def main() -> None:
    parser = argparse.ArgumentParser()
    here = Path(__file__).resolve().parent
    parser.add_argument('--inputs', type=Path, default=here / 'density_inputs.json')
    parser.add_argument('--prior-height-certificate', type=Path, required=True)
    parser.add_argument('--output', type=Path, default=here / 'density_certificate.json')
    args = parser.parse_args()
    inp = json.loads(args.inputs.read_text())
    prior = json.loads(args.prior_height_certificate.read_text())
    assert digest(args.prior_height_certificate) == inp['prior_height_certificate_sha256']
    assert prior['status'] == 'PASS'
    assert F(prior['zero_tail_upper_used']) == F(inp['total_zero_tail_upper'])
    assert prior['conclusion']['kernel_ratio'] == '2'
    assert prior['conclusion']['all_real_x_in'][0] == 1
    assert F(prior['conclusion']['strict_G_over_sqrt_x_lower']) == F(inp['target_G_over_sqrt_x'])
    h = inp['verified_height']
    assert h == 3 * 10 ** 12
    assert exp_interval(F(28))[1] < h < exp_interval(F(29))[0]
    assert exp_interval(F(16))[1] < 10 ** 7
    assert inp['analytic_x_lower'] == 10 ** 14
    cases = [evaluate_case(case, inp, prior) for case in inp['cases']]
    certificate = {
        'schema': 'EM_REFLECTION_DENSITY_LAYER_SIGN_CERTIFICATE_V1',
        'status': 'PASS',
        'arithmetic': 'Exact Python integers and Fraction; algebraic powers enclosed by integer root inequalities.',
        'inputs_sha256': digest(args.inputs),
        'program_sha256': digest(Path(__file__)),
        'prior_height_certificate_sha256': digest(args.prior_height_certificate),
        'verified_height_used': h,
        'log_height_enclosure': ['28', '29'],
        'total_zero_tail_upper_used': inp['total_zero_tail_upper'],
        'delta_lower_read': prior['delta_lower'],
        'external_source_proof_status': 'The published density estimates and verified RH height are theorem inputs; not recomputed here.',
        'cases': cases,
        'costs': {'new_prime_sieves': 0, 'new_prime_logarithms': 0, 'zeta_zero_evaluations': 0,
                  'prior_certificate_generators_executed': 0,
                  'constant_exp_series': 3, 'constant_exp_degree': 160,
                  'algebraic_power_interval_calls': power_interval.cache_info().misses},
        'scope': 'Same original G; all real x in the stated intervals; finite-height unconditional sign theorem.',
        'research_status': 'Author proof and exact arithmetic verification; no independent Review or formal Result.',
    }
    args.output.write_text(json.dumps(certificate, indent=2, ensure_ascii=False) + '\n')
    print(json.dumps({'status': 'PASS', 'cases': [
        {'source': case['density_source'], 'real_interval': case['combined_real_interval'],
         'high_tail_upper': case['high_spectrum_payment_upper']['upper'],
         'G_over_sqrt_x_lower': case['normalized_G_lower']['lower']}
        for case in cases]}, indent=2))


if __name__ == '__main__':
    main()
