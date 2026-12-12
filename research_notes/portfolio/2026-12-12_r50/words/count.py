"""Integer-only coordinate widths, including symbolic A,B monomial multiplicities."""
import json
from fractions import Fraction
from functools import lru_cache
from math import comb, factorial, prod


def retained(d, formal):
    for m in range(1, d):
        for j in range(min(m//2, d-m)):
            if formal:
                for a in range(j+1, m-j):
                    yield m, j, a
            else:
                yield m, j, -1


def total(d, p):
    out = 0
    for m in range(1, d):
        z = min(m//2, d-m)
        t1, t2 = z*(z-1)//2, z*(z-1)*(2*z-1)//6
        out += m*z-t1 if p == 3 else m*(m-1)*z-(3*m-1)*t1+2*t2
    return out


def differences(p):
    rows = []
    for r in range(3):
        col = [total(3*t+r, p) for t in range(p+1)]
        lead = []
        while col:
            lead.append(col[0])
            col = [v-u for u, v in zip(col, col[1:])]
        for t in range(40):
            assert total(3*t+r, p) == sum(c*comb(t, i) for i, c in enumerate(lead))
        expected = Fraction(2, 27) if p == 3 else Fraction(7, 216)
        assert Fraction(lead[-1], factorial(p)*3**p) == expected
        rows.append(lead)
    for d in range(1, 41):
        assert total(d, p) == sum(m-j for m, j, _ in retained(d, p == 4))
    return rows


def falling(offsets):
    v = [1]
    for u in offsets:
        v = [(j+u)*x+(v[j-1] if j else 0) for j, x in enumerate(v)]+[v[-1]]
    return v


@lru_cache(None)
def spread(m, h, j):
    if j >= m-h:
        return 0
    lower = falling(range(1, m-h+1))
    upper = falling(range(h, m))
    return upper[j]-lower[j]


def width(m, j, a, rows):
    b = m-a
    delta = 0
    for h in range(2, m-j):
        count = sum(rows[0][u] * rows[1][h-u] * comb(a-1, u-1) * comb(b-1, h-u-1)
                    for u in range(1, h))
        delta += count*spread(m, h, j)
    return delta


def certificate(d, n, formal):
    x, y = n//2, n-n//2
    rows = [[comb(t, u) for u in range(d)] for t in (x, y)]
    sizes = []
    for m, j, a in retained(d, formal):
        bnd = (width(m, j, a, rows) if formal else
               sum((2**u)*width(m, j, u, rows) for u in range(1, m)))
        sizes.append(1+bnd)
    cap = prod(sizes)
    middle = comb(n, x)
    return dict(d=d, n=n, coordinates=len(sizes), capacity_bits=cap.bit_length(),
                words_bits=middle.bit_length(), strict=(middle > cap))


def find_bound(d, formal):
    # Locate a pair of consecutive tests. No monotonicity is used in the proof.
    lo, hi = 1, 2
    while not certificate(d, hi, formal)['strict']:
        lo, hi = hi, hi*2
    while hi-lo > 1:
        mid = (lo+hi)//2
        if certificate(d, mid, formal)['strict']:
            hi = mid
        else:
            lo = mid
    result = certificate(d, hi, formal)
    assert result['strict'] and not certificate(d, lo, formal)['strict']
    return result


def run():
    return dict(newton_by_d_mod_3={p: differences(p) for p in (3, 4)},
                fixed_2_1=[find_bound(d, False) for d in (6, 8, 10, 12, 14)],
                symbolic=[find_bound(d, True) for d in (6, 8, 10, 12, 14)])


if __name__ == '__main__':
    if not __debug__:
        raise SystemExit("Assertions must be enabled")
    print(json.dumps(run(), sort_keys=True, indent=2))
