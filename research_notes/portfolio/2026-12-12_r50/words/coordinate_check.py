"""Direct multiplication checks of the two-pole recurrence and retained coordinates."""
import json
from collections import defaultdict
from itertools import product
from math import comb
from pathlib import Path
import sys

sys.dont_write_bytecode = True
sys.path.insert(0, str(Path(__file__).resolve().parent))
from count import retained, width
from replay import matrix


def signature(word, d):
    x = matrix(word, d)
    # All falling coefficients visible in dimension d, independently recovered
    # from the columns with 0 <= q < d-m.
    values = {}
    for m in range(1, d):
        for a in range(m+1):
            row = [x[q+m][q][a] for q in range(d-m)]
            for j in range(d-m):
                values[m, j, a] = row[0]
                row = [(v-u)//(j+1) for u, v in zip(row, row[1:])
                       if not (v-u) % (j+1)]
                assert len(row) == d-m-j-1
            for j in range(m, d-m):
                assert values[m, j, a] == 0
        for j in range(d-m):
            values[m, j, -1] = sum((2**a)*values[m, j, a] for a in range(m+1))
    return values


def streams(sig, max_m):
    # r[m,k,a] is the coefficient of z^(k-1) A^a B^(m-a)
    # in the row polynomial divided by its rising factorial at q=1/z.
    out = {}
    for m in range(1, max_m+1):
        inv = [1] + [0]*(max_m-1)
        for u in range(1, m):
            for k in range(1, max_m):
                inv[k] -= u*inv[k-1]
        for a in range(m+1):
            coeff = [0]*m
            fall = [1]
            for j in range(m):
                for t, v in enumerate(fall):
                    coeff[t] += sig[m, j, a]*v
                fall = [u-j*v for u, v in zip([0]+fall, fall+[0])]
            for k in range(1, max_m+1):
                out[m, k, a] = sum(coeff[m-j]*inv[k-j] for j in range(1, min(k, m)+1))
    return out


def test_poles(anchor, s):
    delta = {key: v-anchor[key] for key, v in s.items() if v != anchor[key]}
    tested = 0
    for (m, k, a) in anchor:
        b = m-a
        if k > max(a, b):
            continue
        c = sum(comb(k-1, u)*comb(k-1, v)*delta.get((m-u-v, k, a-u), 0)
                for u in range(min(a, k-1)+1) for v in range(min(b, k-1)+1))
        assert c == 0
        tested += 1
    return tested


def run(n=7, max_m=10):
    classes = defaultdict(list)
    anchors = {}
    poles = caps = equality = 0
    d = 2*max_m+1
    for w in product("01", repeat=n):
        k = w.count("0")
        data = signature(''.join(w), d)
        classes[k].append(data)
        s = streams(data, max_m)
        if k not in anchors:
            anchors[k] = s
        else:
            poles += test_poles(anchors[k], s)
    for k, group in classes.items():
        rows = [[comb(t, u) for u in range(d)] for t in [k, n-k]]
        for m, j, a in retained(d, True):
            v = [sig[m, j, a] for sig in group]
            assert max(v)-min(v) <= width(m, j, a, rows)
            caps += 1
        for cut in range(2, d+1):
            for formal in (True, False):
                indices = list(retained(cut, formal))
                all_indices = [(m, j, a) for m in range(1, cut) for j in range(cut-m)
                               for a in (range(m+1) if formal else [-1])]
                lookup = {}
                for sig in group:
                    key = tuple(sig[i] for i in indices)
                    full = tuple(sig[i] for i in all_indices)
                    assert lookup.setdefault(key, full) == full
                    equality += 1
    return dict(n=n, max_diagonal_for_poles=max_m, columns_dimension=d, words=2**n,
                pole_vanishings=poles, range_checks=caps, signature_injections=equality)


if __name__ == '__main__':
    if not __debug__:
        raise SystemExit('Assertions must be enabled')
    print(json.dumps(run(), sort_keys=True, indent=2))
