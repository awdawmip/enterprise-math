"""Free bracket ranks, Wronskians, and an explicit degree-seven kernel element."""
from collections import defaultdict
from fractions import Fraction
from itertools import combinations, product
from math import prod
from pathlib import Path
import json
import sys
sys.path.insert(0, str(Path(__file__).resolve().parent))
from basis import basis, determinant, select, vector

# A short integer relation found by lattice reduction. Only direct verification is used.
KERNEL = {'AAABA': -3, 'AAABB': 2, 'AABAA': -2, 'AABBA': 2, 'AABBB': 1, 'ABAAA': 2,
          'ABABA': 2, 'ABBAA': -1, 'ABBAB': -1, 'ABBBB': -1, 'BAAAA': 1, 'BAAAB': -1,
          'BAABA': 1, 'BAABB': 1, 'BABAB': -2, 'BABBA': 1, 'BABBB': -2, 'BBAAA': -1,
          'BBAAB': -2, 'BBABB': 2, 'BBBAA': -2, 'BBBAB': 3}


def free(pattern):
    terms = {"AB": 1, "BA": -1}
    for c in pattern:
        nxt = defaultdict(int)
        for w, v in terms.items():
            nxt[w+c] += v
            nxt[c+w] -= v
        terms = nxt
    return {w: v for w, v in terms.items() if v}


def rank(patterns):
    pivots = {}
    for pattern in patterns:
        row = free(pattern)
        while row:
            col = min(row)
            t = Fraction(row[col])
            if col not in pivots:
                pivots[col] = {k: v/t for k, v in row.items()}
                break
            for u, v in pivots[col].items():
                z = row.get(u, 0)-t*v
                if z:
                    row[u] = z
                else:
                    row.pop(u)
    return len(pivots)


def wronskian(rows):
    # Expand the determinant by Cauchy-Binet; monomial Wronskians are Vandermonde.
    m, n = len(rows), len(rows[0])
    p = [0]*(m*(n-m)+1)
    for indices in combinations(range(n), m):
        minor = [[row[j] for j in indices] for row in rows]
        try:
            det = determinant(minor)
        except StopIteration:
            det = 0
        degree = sum(indices)-m*(m-1)//2
        p[degree] += det*prod(b-a for a, b in combinations(indices, 2))
    return p


def verify():
    ranks = []
    for r in range(2, 8):
        words = [''.join(w) for w in product('AB', repeat=r-2)]
        symbols = select(words)
        fr = rank(words)
        h = len(symbols)
        assert h == [1, 2, 3, 6, 9, 11][r-2]
        assert fr == [1, 2, 3, 6, 9, 18][r-2]
        assert symbols == basis(2*r-1) or r == 7
        record = dict(r=r, free=fr, symbols=h, patterns=symbols)
        if r <= 6:
            record['wronskian'] = wronskian([vector(w) for w in symbols])
            v = h-1
            record['fixed_dimension'] = 2*r+v+v//2
        ranks.append(record)
    delta = defaultdict(int)
    poly = [0]*11
    for w, coeff in KERNEL.items():
        for t, x in free(w).items():
            delta[t] += x*coeff
        for i, x in enumerate(vector(w)):
            poly[i] += x*coeff
    assert not any(poly)
    t = min(w for w in delta if delta[w])
    return dict(ranks=ranks, relation=KERNEL, degree7_pattern=t, coefficient=delta[t],
                positive_word_length=sum(map(abs, KERNEL.values()))*(7*4**5-1)//3)


if __name__ == '__main__':
    if not __debug__:
        raise SystemExit('Assertions required')
    print(json.dumps(verify(), indent=2, sort_keys=True))
