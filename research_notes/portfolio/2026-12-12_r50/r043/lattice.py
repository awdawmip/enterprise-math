"""The two frozen contact graphs, with exact integer normalizations."""
from functools import lru_cache
from itertools import permutations, product

O = (0, 0, 0)
TRIANGLE = ((0, 0), (1, 0), (0, 1))
PLANAR = ((0, 1), (0, -1), (1, 0), (-1, 0), (1, -1), (-1, 1))
STEPS = tuple((i, j, k) for i, j, k in product((-1, 0, 1), repeat=3)
              if abs(i) + abs(j) + abs(k) == 2)


@lru_cache(maxsize=50000)
def fcc(p):
    a, b, c = p
    return frozenset((a+i, b+j, c+k) for i, j, k in STEPS)


@lru_cache(maxsize=50000)
def hcp(p):
    a, b, c = p
    t = 1 if c % 2 else -1
    return (frozenset((a+i, b+j, c) for i, j in PLANAR)
            | frozenset((a+t*i, b+t*j, c+k)
                        for i, j in TRIANGLE for k in (-1, 1)))


def height(N, p):
    a, b, c = p
    return 20*a + 10*b + c + (10*(c % 2) if N is hcp else 0)


def extreme_step(N):
    return (1, 1, 0) if N is fcc else (1, 0, 0)


def shift(N, anchor, p):
    """Ambient automorphism taking anchor to O."""
    a, b, c = anchor
    x, y, z = p
    t = -1 if N is hcp and c % 2 else 1
    return t*(x-a), t*(y-b), z-c


def symmetries(N):
    """An explicit subgroup fixing O. We need no maximality theorem."""
    if N is fcc:
        for i, j, k in permutations(range(3)):
            for a, b, c in product((-1, 1), repeat=3):
                yield lambda p, i=i, j=j, k=k, a=a, b=b, c=c: (
                    a*p[i], b*p[j], c*p[k])
    else:
        for u, v, w in permutations(TRIANGLE):
            for t in (-1, 1):
                def transform(p, u=u, v=v, w=w, t=t):
                    a, b, c = p
                    d = -a-b-c % 2
                    return (a*v[0]+b*w[0]+d*u[0],
                            a*v[1]+b*w[1]+d*u[1], t*c)
                yield transform


def shell(N, P):
    return frozenset().union(*(N(y) for y in P)) - set(P)


def connected(N, P):
    P = set(P)
    if not P:
        return False
    seen = {next(iter(P))}
    while seen != P:
        extra = shell(N, seen) & P
        if not extra:
            return False
        seen.update(extra)
    return True


def check_coordinates(N):
    representatives = (O,) if N is fcc else (O, (0, 0, 1))
    for v in representatives:
        assert len(N(v)) == 12 and all(v in N(z) for z in N(v))
        for transform in symmetries(N):
            assert set(map(transform, N(v))) == N(transform(v))
        assert {shift(N, v, z) for z in N(v)} == N(O)
        up = {z for z in N(v) if height(N, z) > height(N, v)}
        assert len(up) == 6 and connected(N, up)
        assert all(height(N, z) != height(N, v) for z in N(v))
        e = extreme_step(N)
        top = tuple(x+y for x, y in zip(v, e))
        low = tuple(x-y for x, y in zip(v, e))
        assert top in up and low in N(v)
        assert all(height(N, z) < height(N, top) for z in N(v) - {top})
        assert all(N(z) & up for z in N(v) - {low} - up)
