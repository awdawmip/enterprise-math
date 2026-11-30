#!/usr/bin/env python3
"""Verify the NEW closed-form hull and API against the saved R85 residue data."""
import argparse
import hashlib
import json
from collections import Counter
from pathlib import Path

from sympy import Matrix

from mod4_square_sum_filter import (
    _F_pi, _eps_mul, _to_pi, build_square_sum_filter,
)


def rank_f2(values):
    pivots = {}
    for value in values:
        while value:
            pivot = value.bit_length()-1
            if pivot in pivots:
                value ^= pivots[pivot]
            else:
                pivots[pivot] = value
                break
    return len(pivots)


def span_mod4(columns):
    result = {(0,) * 8}
    for column in columns:
        result = {tuple((a+k*b) % 4 for a, b in zip(v, column))
                  for v in result for k in range(4)}
    return result


def independent_even_differences(z_eps):
    z = sum(a << i for i, a in enumerate(z_eps))
    z1, z2, z3 = z_eps[1:4]
    pairs = []
    if z1 == 0:
        u_eta0 = 1 | (z2 << 1)
        u_eta1 = 1 | ((z2 ^ 1) << 1)
        pairs.extend((u_eta1, _eps_mul(u_eta1, 1 | (1 << k)))
                     for k in (4, 5))
        pairs += [(u_eta0, u_eta0 ^ (1 << 2)),
                  (u_eta1, u_eta1 ^ (1 << 3))]
    else:
        u_eta0 = 1 | (z3 << 2)
        u_eta1 = 1 | ((z3 ^ 1) << 2)
        pairs.extend((u_eta0, _eps_mul(u_eta0, 1 | (1 << k)))
                     for k in (4, 5, 6))
        pairs += [(u_eta0, u_eta0 ^ (1 << 3)),
                  (u_eta1, u_eta1 ^ (1 << 3))]
    differences = []
    for u, v in pairs:
        d = tuple((b-a) % 4 for a, b in zip(_F_pi(z, u), _F_pi(z, v)))
        assert all(c % 2 == 0 for c in d)
        differences.append(d)
    rank = rank_f2(sum((c//2) << i for i, c in enumerate(d))
                   for d in differences)
    odd = tuple((b-a) % 4 for a, b in zip(_F_pi(z, u_eta0), _F_pi(z, u_eta1)))
    assert any(c % 2 for c in odd)
    return rank, differences, odd


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--prior-data', type=Path,
                        help='path to the unchanged published mod4_frobenius_result.json')
    args = parser.parse_args()
    local_prior = Path(__file__).with_name('mod4_frobenius_result.json')
    prior = (args.prior_data or (local_prior if local_prior.exists() else
             Path(__file__).parent.parent / 'power85_intake_20261130' / 'mod4_frobenius_result.json'))
    prior_bytes = prior.read_bytes()
    prior_data = json.loads(prior_bytes)
    histogram = Counter()
    examples = {}
    exact_total = 0
    hull_total = 0
    for row in prior_data['all_residue_sets']:
        filt = build_square_sum_filter(row['z_mod2'])
        expected = frozenset(tuple(v) for v in row['C4'])
        assert filt.exact_residues == expected
        assert len(expected) == (12 if filt.z_eps[1] == 0 else 32)
        assert all(filt.exact_contains(v) and filt.affine_contains(v) for v in expected)

        matrix = Matrix.hstack(*(Matrix(c) for c in filt.basis_columns))
        assert abs(int(matrix.det())) == filt.lattice_index
        hnf_columns = filt.hnf_columns()
        hnf = Matrix.hstack(*(Matrix(c) for c in hnf_columns))
        assert abs(int(hnf.det())) == filt.lattice_index
        assert all(c.q == 1 for c in matrix.inv() * hnf)
        assert all(c.q == 1 for c in hnf.inv() * matrix)

        homogeneous = span_mod4(filt.basis_columns)
        hull = {tuple((a+b) % 4 for a, b in zip(filt.offset, v)) for v in homogeneous}
        assert len(hull) == filt.affine_cardinality
        assert len(hull) == row['affine_hull_cardinality']
        assert expected < hull
        assert all(filt.affine_contains(v) for v in hull)
        assert {v for v in hull if filt.exact_contains(v)} == expected
        assert {tuple(-x % 4 for x in v) for v in expected} == expected

        rank, even_differences, odd_difference = independent_even_differences(filt.z_eps)
        assert rank == (4 if filt.z_eps[1] == 0 else 5)
        histogram[(filt.z_eps[1], len(expected), len(hull), filt.lattice_index, rank)] += 1
        exact_total += len(expected)
        hull_total += len(hull)

        # A selected outside residue detects a predicate returning always true.
        rejected = list(filt.offset)
        rejected[0] += 1
        assert not filt.affine_contains(rejected)
        assert not filt.exact_contains(rejected)

        # Integral lifting and sign do not change necessary membership.
        shifted = [v+4*(i-3) for i, v in enumerate(filt.offset)]
        assert filt.exact_contains(shifted)

        if filt.z_eps[1] not in examples:
            examples[filt.z_eps[1]] = {
                'z_x_mod2': filt.z_mod2, 'z_epsilon': filt.z_eps,
                'offset_x': filt.offset,
                'basis_x_columns': filt.basis_columns,
                'hnf_x_columns': hnf_columns,
                'even_spanning_differences_pi': even_differences,
                'odd_spanning_difference_pi': odd_difference,
                'affine_not_exact_witness': min(hull-expected),
            }

    try:
        build_square_sum_filter((0,) * 8)
    except ValueError:
        pass
    else:
        raise AssertionError('nonunit product was accepted')

    result = {
        'scope': 'all 128 unit products modulo 2; new explicit hull and reference API',
        'source_kind': 'existing exact R85 residue dataset, reused as independent finite oracle',
        'prior_data_sha256': hashlib.sha256(prior_bytes).hexdigest(),
        'proof_kind': 'closed algebraic hull classification and constructive spanning proof; see mod4_affine_hull_proof.md',
        'implementation_checks': {
            'unit_products': len(prior_data['all_residue_sets']),
            'exact_residues_compared': exact_total,
            'affine_residues_checked': hull_total,
            'hnf_lattices_equivalent': 128,
            'constructive_spanning_witnesses_checked': 128,
            'input_rejection_and_integral_lifting': 'PASS',
        },
        'classification': [dict(zip(
            ('z1', 'exact_size', 'affine_size', 'lattice_index', 'even_rank'), key),
            count=count) for key, count in sorted(histogram.items())],
        'examples': examples,
        'all_checks_passed': True,
    }
    out = Path(__file__).with_name('mod4_hull_verification.json')
    out.write_text(json.dumps(result, indent=2) + '\n')
    print(json.dumps({k: v for k, v in result.items() if k != 'examples'}, indent=2))


if __name__ == '__main__':
    main()
