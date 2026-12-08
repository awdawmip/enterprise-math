#!/usr/bin/env python3
"""New exact heterogeneous-factor slice; no predecessor computation is run."""
from fractions import Fraction as Q
from itertools import combinations
import json
from pathlib import Path


def subset_value(r, alpha):
    total = Q(0)
    for size in range(len(alpha) + 1):
        for part in combinations(alpha, size):
            total += (-1) ** size * max(Q(0), r - sum(part, Q(0)))
    return total


def difference_value(r, alpha):
    if not alpha:
        return max(Q(0), r)
    return difference_value(r, alpha[:-1]) - difference_value(r-alpha[-1], alpha[:-1])


def run():
    cases = [
        ((Q(1,5), Q(3,10), Q(1,2)), [(Q(2,3), Q(-1,6)), (Q(1,3), Q(1,6)), (Q(1,2), Q(0))]),
        ((Q(1,10), Q(1,5), Q(3,10), Q(2,5)), [(Q(2,3), Q(-1,30)), (Q(1,3), Q(-1,30)), (Q(1,2), Q(-1,5))]),
    ]
    rows = []
    for alpha, values in cases:
        assert sum(alpha, Q(0)) == 1
        for r, expected in values:
            a = subset_value(r, alpha)
            b = difference_value(r, alpha)
            reflected = (-1) ** len(alpha) * subset_value(1-r, alpha)
            assert a == b == reflected == expected
            rows.append({"alpha":list(map(str,alpha)), "r":str(r), "expected":str(expected),
                         "subset":str(a), "recursion":str(b), "reflected":str(reflected)})
    return {"status":"PASS", "scope":"six predetermined new rational slices; general proof separate", "rows":rows}


if __name__ == '__main__':
    import argparse
    parser = argparse.ArgumentParser()
    parser.add_argument('--output', type=Path,
                        default=Path(__file__).with_name('simplex_probe_certificate.json'))
    out = parser.parse_args().output
    out.write_text(json.dumps(run(), indent=2, sort_keys=True)+'\n', encoding='utf-8')
    print(out.name+': PASS (6 exact rational slices)')
