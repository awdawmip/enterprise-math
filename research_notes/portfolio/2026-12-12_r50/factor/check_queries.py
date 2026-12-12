"""Finite regression for queries.md. Pure Python 3, no primality sampling."""
from fractions import Fraction
from itertools import combinations_with_replacement
from math import comb


def pair_cover(K):
    # v=1 at 5. Use actual square tables and every shift, without predicting
    # the incidence of any shift from its valuation.
    m = 5 ** (2*K+4)
    square = bytearray(m)
    for i in range(m):
        square[i*i % m] = 1
    classes = [[4]] + [[5**(2*j)*w for w in range(125) if w % 5 in (1,4)]
                       for j in range(1, K+1)]
    classes += [[5**(2*K+1)], [5**(2*K+2)]]
    assert all((1-x) % 5 != 0 and square[x] == (i != K+1)
               for i,c in enumerate(classes) for x in c)
    edges = [(j,j+1) for j in range(K)] + [(K+1,K+2)]
    def answers(c):
        return tuple(bytes(square[(x+c) % m] for x in row) for row in classes)
    def works(panel):
        enc = [set(zip(*(probe[i] for probe in panel))) if panel else {()}
               for i in range(len(classes))]
        return all(enc[i].isdisjoint(enc[j]) for i,j in edges)
    effects = {i*(2+i) % m for i in range(m)}
    sig = sorted({answers(c) for c in effects})
    assert not works(())
    tested = 0
    for panel in combinations_with_replacement(sig, K):
        assert not works(panel)
        tested += 1
    assert tested == comb(len(sig)+K-1, K)
    offsets = [0] + [5**(2*j+1) for j in range(K)]
    assert works([answers(t*(2+t)) for t in offsets])
    print(f"K={K} mod={m} offsets={m} effects={len(effects)} signatures={len(sig)} "
          f"short_panels={tested} feasible=0 upper={offsets}")


def ceiling_log2(n):
    return (n-1).bit_length()


def test_odds(ratio):
    C = ratio * Fraction(2, 15)
    K, A = 0, 0
    while 5**K < C:
        K += 1
    while 3**A < C:
        A += 1
    exponents = []
    for b in range(K):
        a = max(i for i in range(A) if 3**i * 5**b < C)
        assert 3**a * 5**b < C < 3**a * 5**(b+1)
        exponents.append(a)
    assert all(a > z for a, z in zip(exponents, exponents[1:]))
    cases = 0
    for a in range(A+3):
        for b in range(K+3):
            far = 3**a * 5**b < C
            assert far == any(a <= i and b <= j for j,i in enumerate(exponents))
            if K:
                lo, hi, depth = 0, K-1, 0
                while lo < hi:
                    mid = (lo+hi)//2
                    if a < A and b <= mid:
                        hi = mid
                    else:
                        lo = mid+1
                    depth += 1
                assert depth <= ceiling_log2(K)
                assert far == (a <= exponents[lo] and b <= lo)
            cases += 1
    return cases


if __name__ == "__main__":
    for level in range(3):
        pair_cover(level)
    odds = {Fraction(k, 7) for k in range(1, 7001)}
    for i in range(12):
        for j in range(12):
            t = Fraction(15, 2)*3**i*5**j
            odds.update([t, t-Fraction(1, 101), t+Fraction(1, 101)])
    n = sum(test_odds(r) for r in sorted(odds))
    print(f"exact odds including critical values={len(odds)} valuation pairs={n}")
