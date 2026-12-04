"""POWER labeled equalities, high erasure. Only the Python standard library."""

from collections import Counter, defaultdict
from itertools import combinations
from math import isqrt


def prime(n):
    return n >= 2 and all(n % i for i in range(2, isqrt(n)+1))


def cut(points, lag, p):
    fibers = defaultdict(Counter)
    for n in points:
        fibers[n % lag][n // lag % p] += 1
    return len(points) - sum(max(row.values()) for row in fibers.values())


def min_cut(points, H):
    span = max(points) - min(points)
    return min(cut(points, r, p) for r in range(1, H+1)
               for p in range(2, max(2, span//r)+1) if prime(p))


def match(points, r):
    pending = set(points)
    count = 0
    for x in sorted(points):
        if x in pending and x+r in pending:
            pending.remove(x)
            pending.remove(x+r)
            count += 1
    return count


def check_layout(e, s):
    H = 2*e-s
    left = set(range(e//2, e//2+s))
    holes = left | {x+H for x in left}
    S = set(range(3*e+1)) - holes
    assert len(holes) == 2*s
    assert min(match(S, r) for r in range(1, H+1)) == e+1
    assert min_cut(S, H) == e+1


def check_extremizers(e, s):
    H = 2*e-s
    assert 2*(H-1) > 3*e
    I = set(range(3*e+1))
    valid = []
    # At 2s holes, the proved r=e and r=H parity necessities force s pairs.
    # Test all such pairs, including broken masks, on the original prime cuts.
    for T in combinations(range(1, e), s):
        Z = set(T) | {x+H for x in T}
        if min_cut(I-Z, H) > e:
            assert T[-1]-T[0]+1 == s
            valid.append(T[0])
    return valid


def labels(points, r):
    return tuple((x-y) % r == 0 for x,y in combinations(sorted(points), 2))


def main():
    tests = [(10*s+q, s) for s in range(1, 9) for q in (3,4,11)]
    for e,s in tests:
        check_layout(e,s)
    expected = {(13,1): range(3,12), (23,2): range(5,20),
                (17,2): range(5,14), (16,3): ()}
    for (e,s), starts in expected.items():
        positions = check_extremizers(e,s)
        assert positions == list(starts)
        print(f"e={e} s={s} attaining starts = {positions}")
    assert min_cut(set(range(49))-{5,6,7,35,36}, 29) == 17
    assert labels(set(range(12))-{4,5,6,7},4) == labels(set(range(12))-{4,5,6,7},8)
    assert labels({0,3,6},1) == labels({0,3,6},3)
    print(f"{len(tests)} sharp constructions passed independent lag matchings and prime cuts; 2 source aliases passed")


if __name__ == '__main__':
    main()
