#!/usr/bin/env python3
"""Verify Q9 production rank coverage from independent exact-mass suffix DP.

No join or production search is executed.  Incomplete stdout stays PENDING.
"""
from pathlib import Path
import argparse
import hashlib
import json
import numpy as np

C, Q, R, N = 2331, 9, 810, 701567521
ATOMS = [(b, b//13, 13*(b % 13)-1) for b in range(4, 180) if b % 13]
BASE = Path(__file__).resolve().parent.parent
DEFAULT_INPUTS = [BASE/'t6_compute/tail_465M_470M.stdout',
                  BASE/'t6_compute/tail_470M_end.stdout']
EXPECTED_INTERVALS = {'tail_465M_470M.stdout': (465000000, 470000000),
                      'tail_470M_end.stdout': (470000000, N)}

def digest_bytes(data):
    return hashlib.sha256(data).hexdigest()

def exact_mass_suffix():
    # D[i,q,r] counts exact added reduced mass r, not mass <= r.
    d = np.zeros((len(ATOMS)+1, Q+1, R+1), dtype=np.int64)
    d[-1, 0, 0] = 1
    for i in range(len(ATOMS)-1, -1, -1):
        _, aq, w = ATOMS[i]
        d[i] = d[i+1]
        if aq:
            for q in range(aq, Q+1):
                d[i, q, w:] += d[i, q-aq, :-w]
        else:
            for residue in range(w):
                d[i, :, residue::w] = np.cumsum(d[i, :, residue::w], axis=1)
    assert np.all(d >= 0)
    assert int(d[0, Q].sum()) == N
    return d

def interval_histogram(d, lo, hi):
    assert 0 <= lo <= hi <= N
    hist = np.zeros(C+1, dtype=np.int64)
    stats = {'visited_boundary_nodes': 0, 'whole_suffix_subtrees': 0}
    def rec(i, q, rem, rank):
        stats['visited_boundary_nodes'] += 1
        exact = d[i, q, :rem+1]
        n = int(exact.sum())
        if n == 0 or rank >= hi or rank+n <= lo:
            return
        if lo <= rank and rank+n <= hi:
            hist[C-rem:C+1] += exact
            stats['whole_suffix_subtrees'] += 1
            return
        if q == 0:
            if lo <= rank < hi:
                hist[C-rem] += 1
            rank += 1
        for j in range(i, len(ATOMS)):
            _, aq, w = ATOMS[j]
            if aq > q:
                break
            if w > rem:
                continue
            child_count = int(d[j, q-aq, :rem-w+1].sum())
            if child_count and rank+child_count > lo and rank < hi:
                rec(j, q-aq, rem-w, rank)
            rank += child_count
            if rank >= hi:
                break
    rec(0, Q, R, 0)
    assert int(hist.sum()) == hi-lo
    return hist, stats

def unique_line(lines, prefix):
    found = [line for line in lines if line.startswith(prefix)]
    assert len(found) == 1, (prefix, len(found))
    return found[0]

def parse_hist(lines, prefix):
    result = np.zeros(C+1, dtype=np.int64)
    seen = set()
    for token in unique_line(lines, prefix+' ').split()[1:]:
        mass, count = map(int, token.split(':'))
        assert 0 <= mass <= C and count > 0 and mass not in seen
        seen.add(mass)
        result[mass] = count
    return result

def sparse(hist):
    return {str(i): int(hist[i]) for i in range(C+1) if hist[i]}

def histogram_check(d, lines, prefix, interval):
    expected, stats = interval_histogram(d, *interval)
    observed = parse_hist(lines, prefix)
    mismatches = np.flatnonzero(expected != observed)
    assert len(mismatches) == 0, (prefix, interval, mismatches.tolist())
    coeffs = sparse(expected)
    return {'rank_interval': list(interval), 'all_2332_coefficients_equal': True,
            'total': int(expected.sum()), 'nonzero_mass_coefficients': len(coeffs),
            'verified_coefficients': coeffs, 'dp_traversal': stats}

def verify_file(d, path):
    data = path.read_bytes()
    lines = data.decode().splitlines()
    if not lines or lines[-1] != 'COMPLETE':
        return {'path': str(path), 'status': 'PENDING', 'reason': 'stdout lacks final COMPLETE',
                'snapshot_bytes': len(data), 'snapshot_sha256': digest_bytes(data)}
    assert lines.count('COMPLETE') == 1
    assert lines[0] == f'PARAM P 13 C {C} Q {Q} R {R} TOTAL {N}'
    rank_line = unique_line(lines, 'RANK ').split()
    lo, hi, total = int(rank_line[1]), int(rank_line[2]), int(rank_line[4])
    assert total == N and (lo, hi) == EXPECTED_INTERVALS[path.name]
    right_line = unique_line(lines, 'RIGHT ').split()
    left_line = unique_line(lines, 'LEFT ').split()
    assert int(right_line[1]) == hi-lo
    assert int(left_line[1]) == hi-1
    valid = int(left_line[left_line.index('VALID')+1])
    matches = [line for line in lines if line.startswith('MATCH ')]
    assert valid == len(matches)
    expected_pairs = (hi-lo)*(lo+hi-1)//2
    assert int(unique_line(lines, 'COVERED_UNORDERED_PAIRS ').split()[1]) == expected_pairs
    result = {'path': str(path), 'status': 'PASS', 'stdout_bytes': len(data),
              'stdout_sha256': digest_bytes(data), 'right_rank_interval': [lo, hi],
              'right': histogram_check(d, lines, 'RIGHT_HIST', (lo, hi)),
              'left': histogram_check(d, lines, 'LEFT_HIST', (0, hi-1)),
              'rank_order': 'rank_L < rank_R', 'covered_unordered_pairs': expected_pairs,
              'budget_feasible_modular_candidates': valid, 'matches': matches,
              'observed_counts': {'RIGHT': ' '.join(right_line), 'LEFT': ' '.join(left_line)}}
    # Consume a stable completed output, not a concurrently extending snapshot.
    assert path.read_bytes() == data
    return result

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--input', action='append', type=Path)
    parser.add_argument('--output', type=Path, default=Path(__file__).with_name('production_histograms_verification.json'))
    args = parser.parse_args()
    d = exact_mass_suffix()
    inputs = args.input or DEFAULT_INPUTS
    records = [verify_file(d, path) for path in inputs]
    all_complete = all(x['status'] == 'PASS' for x in records)
    result = {'status': 'PASS' if all_complete else 'PENDING',
              'science_pin': 'd84bd940cfb093cdc60e569f15cad58772a51dca',
              'model': 'exact integer auxiliary side-signature join; not native',
              'parameters': {'P': 13, 'C': C, 'Q': Q, 'R': R, 'base_count': N},
              'method': 'independent exact-mass generating-function suffix DP; whole-subtree interval histograms',
              'exact_mass_dp_total': int(d[0,Q].sum()),
              'maximum_exact_coefficient': int(d.max()),
              'maximum_suffix_count': int(d.sum(axis=2).max()),
              'production_join_reexecuted': False,
              'historical_prefix_0_to_465M_independently_certified': False,
              'files': records,
              'verifier_sha256': digest_bytes(Path(__file__).read_bytes()),
              'inherited_method_sha256': digest_bytes((BASE/'t6_source/verify_q18_10_8_packed_1810.py').read_bytes()),
              'reconstructed_kernel_sha256': digest_bytes((BASE/'t6_compute/q18_9_9_tail.cpp').read_bytes())}
    if all_complete and len(records) == 2:
        intervals = sorted(tuple(x['right_rank_interval']) for x in records)
        assert intervals == [(465000000,470000000),(470000000,N)]
        result['union'] = {'right_rank_interval': [465000000,N],
                           'nonoverlapping_contiguous_partition': True,
                           'new_base_rows': N-465000000,
                           'covered_unordered_pairs': sum(x['covered_unordered_pairs'] for x in records),
                           'budget_feasible_modular_candidates': sum(x['budget_feasible_modular_candidates'] for x in records)}
    args.output.write_text(json.dumps(result, ensure_ascii=False, indent=2)+'\n')
    print(json.dumps({'status': result['status'], 'output': str(args.output),
                      'files': [{'name': Path(x['path']).name, 'status': x['status'],
                                 'right_rank_interval': x.get('right_rank_interval'),
                                 'right_total': x.get('right',{}).get('total'),
                                 'left_total': x.get('left',{}).get('total')}
                                for x in records], 'union': result.get('union')}, ensure_ascii=False))

if __name__ == '__main__':
    main()
