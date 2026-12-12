"""Generate a compressed sharp pair for A=2, B=1 at k=11."""
from fractions import Fraction
from functools import lru_cache
from math import comb, gcd, lcm, prod
from pathlib import Path
import json
import sys
sys.path.insert(0, str(Path(__file__).resolve().parent))
from basis import basis, vector

D = 24
identity = tuple(tuple(int(i == j) for j in range(i+1)) for i in range(D))


def letter(a):
    return tuple(tuple((-1)**(i-j-1)*a**(i-j)*prod(range(j+1, i)) if j != i else 1
                       for j in range(i+1)) for i in range(D))


def multiply(A, B):
    return tuple(tuple(sum(A[i][k]*B[k][j] for k in range(j, i+1))
                       for j in range(i+1)) for i in range(D))


def power(A, n):
    assert n >= 1
    if n == 1:
        return A
    if n < 256:
        result = identity
        while n:
            if n & 1:
                result = multiply(result, A)
            n //= 2
            if n:
                A = multiply(A, A)
        return result
    # A = I+N.  Use the degree-23 binomial polynomial, independent of n's size.
    x = [[int(i == j) for j in range(i+1)] for i in range(D)]
    value = [v[:] for v in x]
    coeff = 1
    for t in range(1, D):
        coeff = coeff*(n+1-t)//t
        y = [[0]*(i+1) for i in range(D)]
        for i in range(t, D):
            for j in range(i-t+1):
                u = sum(A[i][k]*x[k][j] for k in range(j+t-1, i))
                y[i][j] = u
                value[i][j] += coeff*u
        x = y
    return tuple(map(tuple, value))


def solve(cols, target):
    n = len(cols)
    a = [[Fraction(v) for v in row] for row in zip(*cols, target)]
    assert len(a) == n
    for i in range(n):
        k = next(j for j in range(i, n) if a[j][i])
        a[i], a[k] = a[k], a[i]
        t = a[i][i]
        a[i] = [v/t for v in a[i]]
        for j in range(n):
            if i != j and a[j][i]:
                t = a[j][i]
                a[j] = [u-t*v for u, v in zip(a[j], a[i])]
    return [row[-1] for row in a]


nodes = ['A', 'B']
matrices = [letter(2), letter(1)]
lengths = [1, 1]


def node(terms):
    if len(terms) == 1 and terms[0][1] == 1:
        return terms[0][0]
    n = len(nodes)
    nodes.append(terms)
    value, size = identity, 0
    for i, count in terms:
        size += count*lengths[i]
        value = multiply(value, power(matrices[i], count))
    lengths.append(size)
    matrices.append(value)
    return n


@lru_cache(None)
def leading(word):
    if not word:
        return node([(0, 1), (1, 1)]), node([(1, 1), (0, 1)])
    i, j = leading(word[:-1])
    z = int(word[-1] == 'B')
    return (node([(x, 1) for x in [i, z, j, j, i]]),
            node([(x, 1) for x in [j, z, i, i, j]]))


def mix(pairs, coeffs):
    den = lcm(*(v.denominator for v in coeffs))
    terms = [int(c*den) for c in coeffs]
    factor = gcd(*terms)
    assert factor
    terms = [x//factor for x in terms]
    return tuple(node([(pair[i ^ (t < 0)], abs(t)) for pair, t in zip(pairs, terms) if t])
                 for i in (0, 1))


def difference(pair, m, n):
    assert 0 <= n <= D-m
    P, Q = (matrices[i] for i in pair)
    return [P[m+i][i]-Q[m+i][i] for i in range(n)]


def cancel(pair, m, powers):
    n = len(powers)
    target = [-u for u in difference(pair, m, n)]
    if not any(target):
        return pair
    extra = [move(m-e, e) for e in powers]
    coeffs = solve([difference(x, m, n) for x in extra], target)
    return mix([pair]+extra, [Fraction(1)]+coeffs)


@lru_cache(None)
def move(k, j):
    assert 3 <= k and k % 2 and 0 <= j < len(basis(k)) and k+j < D
    target = [comb(j, i)*(-2)**(j-i) if i <= j else 0 for i in range(k-2)]
    words = basis(k)
    if k >= 11:
        coeffs = solve([vector(s) for s in words], target)
    else:
        h = len(words)
        def jets(s):
            p = vector(s)
            return [sum(comb(t, i)*2**(t-i)*p[t] for t in range(i, len(p))) for i in range(h)]
        coeffs = solve([jets(s) for s in words], [int(i == j) for i in range(h)])
    pair = mix([leading(s) for s in words], coeffs)
    for m in range(k+1, k+j):
        pair = cancel(pair, m, list(range((m-1) % 2, m-k-1, 2)))
        assert not any(difference(pair, m, D-m))
    print('move', k, j, 'length bits', lengths[pair[0]].bit_length(), file=sys.stderr, flush=True)
    return pair


def build(k=11):
    v = len(basis(k))-1
    pair = move(k, v)
    m, t = k+v, v//2
    dim = m+t+1
    pair = cancel(pair, m, list(range(v % 2, v, 2)))
    assert not any(difference(pair, m, t)) and difference(pair, m, t+1)[t]
    for l in range(m+1, dim-1):
        n = dim-1-l
        pair = cancel(pair, l, [(l-1) % 2+2*i for i in range(n)])
        assert not any(difference(pair, l, n))
    for l in range(1, dim-1):
        assert not any(difference(pair, l, dim-1-l))
    assert difference(pair, m, t+1)[t]
    assert lengths[pair[0]] == lengths[pair[1]]
    print('final length bits', lengths[pair[0]].bit_length(), 'nodes', len(nodes), file=sys.stderr)
    return dict(alphabet=['2', '1'], formal_layer=k, dimension=dim,
                nodes=[x if isinstance(x, str) else [[i, format(v, 'x')] for i, v in x]
                       for x in nodes], outputs=pair, length_hex=format(lengths[pair[0]], 'x'))


if __name__ == '__main__':
    if not __debug__:
        raise SystemExit('Assertions required')
    print(json.dumps(build(), separators=(',', ':')))
