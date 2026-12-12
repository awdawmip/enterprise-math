"""Formal coefficients, direct truncated products, and integer bounds."""
from collections import Counter
from fractions import Fraction
from functools import lru_cache
from math import comb, factorial
from itertools import product
import json

D = 16


def append(formal, bit):
    out = []
    for k, row in enumerate(formal):
        next_row = list(row)
        for i in range(k):
            c = factorial(k-1)//factorial(i)
            for j, x in enumerate(formal[i]):
                next_row[j+(1-bit)*(k-i)] += c*x
        out.append(tuple(next_row))
    return tuple(out)


def direct(H, bit):
    # Right multiply by the actual factorial-conjugated matrix at A=2,B=1.
    z = 2-bit
    out = [list(row) for row in H]
    for u in range(D):
        c = z
        for i in range(u+1, D):
            for l in range(i, D):
                out[l][u] += c*H[l][i]
            c *= -z*i
    return tuple(map(tuple, out))


@lru_cache(None)
def jet_row(m, k, a):
    # [z^(m-k)] (2/(1+2z))^a (1/(1+z))^(k-a).
    def c(t, j):
        return int(not j) if not t else comb(t+j-1, j)
    return (-1)**(m-k)*sum(c(a, i)*c(k-a, m-k-i)*2**(a+i)
                            for i in range(m-k+1))


def compare(P, H):
    checks = 0
    for m in range(1, D):
        coeff = [sum(c*jet_row(m, k, a) for a, c in enumerate(P[k])) for k in range(1, m+1)]
        for u in range(D-m):
            val = 0
            for k, x in enumerate(coeff, 1):
                val = val*(u+k)+x
            assert val == H[u+m][u]
            checks += 1
    return checks


def threshold(N):
    n = N-1
    top = bottom = 1
    for m in range(N):
        top *= n-m
        bottom *= n+m+1
        if 2*top < bottom:
            return m
    raise ArithmeticError()


def gram(n):
    # Verify the normalized degree-m endpoint kernel by direct rational evaluation.
    m = threshold(n+1)
    K = [Fraction(0)]*(n+1)
    for i in range(m+1):
        def F(j):
            return (-1)**i*comb(j, i)*comb(n+i-j, i)
        row = [sum((-1)**(i-j)*comb(i, j)*F(x+j) for j in range(i+1)) for x in range(n+1)]
        assert row[0] == (-1)**i*comb(n, i)
        norm = sum(t*t for t in row)
        assert norm == comb(2*i, i)*comb(n+i+1, 2*i+1)
        assert all(sum(y*comb(j, l) for j, y in enumerate(row)) == 0 for l in range(i))
        for j, x in enumerate(row):
            K[j] += Fraction(x*row[0], norm)
    assert K[0] == sum(x*x for x in K)
    assert sum(x*x for x in K[1:]) < K[0]**2


def positions(bits):
    return tuple(sum(comb(i, r)*x for i, x in enumerate(bits)) for r in range(len(bits)))


def exact_stats():
    P0 = tuple(tuple(int(k == 0) for _ in range(k+1)) for k in range(D))
    H0 = tuple(tuple(int(i == j) for j in range(i+1)) for i in range(D))
    prev = {(): (P0, H0)}
    jet_checks, total, extra, first = 0, 0, 0, None
    rows = []
    for n in range(1, 11):
        now, summaries, layer_maps, matrix_maps = {}, [], {}, {}
        for prefix, (P, H) in prev.items():
            for bit in range(2):
                w = prefix+(bit,)
                p, h = append(P, bit), direct(H, bit)
                now[w] = p, h
                jet_checks += compare(p, h)
                # Derivative with A=1, then B=1.
                diff = tuple(sum((k-a)*v for a, v in enumerate(row)) for k, row in enumerate(p))
                signature = tuple(layer_maps.setdefault(row, len(layer_maps)) for row in p)
                concrete = tuple(matrix_maps.setdefault(row, len(matrix_maps)) for row in h)
                summaries.append((w, positions(w), diff, signature, concrete))
        before = extra
        max_r, max_k, max_d = 0, 0, 0
        for j, (w, mom, der, sym, mat) in enumerate(summaries):
            for v, mom2, der2, sym2, mat2 in summaries[:j]:
                r = next(i for i, (x, y) in enumerate(zip(mom, mom2)) if x != y)
                k = next(i for i, (x, y) in enumerate(zip(sym, sym2)) if x != y)
                d = 1+next(i for i, (x, y) in enumerate(zip(mat, mat2)) if x != y)
                assert 2*r+1 < D
                assert der[:2*r+1] == der2[:2*r+1]
                assert der[2*r+1]-der2[2*r+1] == mom[r]-mom2[r]
                assert k % 2 and k <= 2*r+1 and r <= 2*threshold(n)
                assert k+1 <= d <= (2 if k == 1 else (5*k-7)//2)
                if d > k+1:
                    extra += 1
                    if first is None:
                        first = dict(left=''.join('AB'[x] for x in v),
                                     right=''.join('AB'[x] for x in w),
                                     formal=k+1, fixed=d)
                max_r, max_k, max_d = max(max_r, r), max(max_k, k), max(max_d, d)
                total += 1
        rows.append(dict(N=n, max_root=max_r, formal=max_k+1, fixed=max_d, extra_pairs=extra-before))
        prev = now
    return dict(jet_comparisons=jet_checks, pairs=total, extra_pairs=extra, first_extra=first,
                records=rows)


if __name__ == '__main__':
    if not __debug__:
        raise SystemExit('Assertions required')
    for n in range(101):
        gram(n)
    result = exact_stats()
    result['gram_checks'] = 101
    result['bound'] = []
    for n in [1, 2, 10, 30, 32, 100, 1000, 10000, 10**6]:
        m = threshold(n)
        result['bound'].append(dict(N=n, m=m, formal=4*m+2, fixed=max(2, 10*m-1)))
    print(json.dumps(result, indent=2, sort_keys=True))
