"""Exact arithmetic checks for the nine-coordinate octahedron construction."""
from fractions import Fraction as F
from itertools import combinations, product
import json

# A0, A4 | B1, B3 | C2, C'
EDGES = tuple((i, j) for i, j in combinations(range(6), 2) if i // 2 != j // 2)
RATIONALS = (F(0), F(1, 3))
OPT_MAX = F(16000, 729)
OPT_SUM = F(8200, 189)


def nearest(q):
    return (q + F(1, 2)) // 1


def single(x):
    return (x.denominator,), x.numerator


def instance(m, r):
    assert m >= 67 and m % 8 == 3 and r in RATIONALS
    k = (m - 3) // 8
    low = single(F(1, 8) - F(1, 4) / (m + (10 + r) / 2))
    high = single(F(1, 8) + F(1, 4) / (m + r / 2))
    b = []
    for j, u, w in ((1, 4 + r, 4 + 3*r), (3, 10 + 2*r, 14 + 3*r)):
        delta = nearest(8 * m * (j - 2) / w)
        t = nearest((m*delta / (j - 2 + u / m) + delta) / 8)
        n = 8*t - delta
        b.append(((m + j - 1, n), k + t))
    t = nearest(F(m*m, 6))
    groups = [low, high, *b, ((m + 1, 8*t), k + t), single(F(1, 8))]
    assert all(min(cap) > 0 and s >= 0 for cap, s in groups)
    return groups


def rows(m, group, extra):
    cap, s = group

    def y(n, w):
        return 2 + 8 * m * (F(n, w) - F(1, 8))
    if len(cap) == 1:
        return [(y(s, cap[0]),) * 2]
    k = (m - 3) // 8
    out = []
    for i in range(k - extra, k + 2 + extra):
        assert min(i, s - i) >= 0
        points = y(i, cap[0]), y(s-i, cap[1])
        out.append((min(points), max(points)))
    return out


def cost(u, v):
    return max(u[1] - v[0], v[1] - u[0])


def solve(options):
    local = max(min(cost(x, y) for x, y in product(options[i], options[j]))
                for i, j in EDGES)
    common = min(max(cost(row[i], row[j]) for i, j in EDGES)
                 for row in product(*options))
    return local, common


def check_instance(m, r, expanded):
    groups = instance(m, r)
    options = [rows(m, group, 0) for group in groups]
    local, common = solve(options)
    if expanded:
        wider = [rows(m, group, 2) for group in groups]
        assert solve(wider) == (local, common)
        for j in (2, 3, 4):
            for k in (0, 1, -1, -2):
                lo, hi = wider[j][k]
                a, b = options[j][0 if k >= 0 else 1]
                assert lo <= a <= b <= hi
    origin, top = options[0][0][0], options[1][0][0]
    ((a1, p1), (q1, b1)), ((a3, p3), (q3, b3)), ((a2, p2), (q2, b2)) = options[2:5]
    assert a1 == -1 and b1 == 7
    assert a2 == -2 + F(4, m+1) and b2 == 6 - F(4, m+1)
    assert a3 == -3 + F(10, m+2) and b3 == 5 - F(6, m+2)
    assert local == max(origin-a3, p3-origin, b1-top, top-q1, p2-a1, p1-a2, b3-q2, b2-q3)
    assert common == min(b1-origin, top-a3, b3-a2, b2-a1)
    gap = F(7, 3) - common / local
    assert gap > 0
    capacities = [sum(w) for w, _ in groups]
    scaled = [max(max(w) for w, _ in groups)*gap**2, max(capacities)*gap**2, sum(capacities)*gap**2]
    if m > 10**13:
        tol = F(1, 10**8)
        assert abs(m*(local-3) - r) < tol
        assert abs(m*(7-common) - (10+r)) < tol
        assert abs(m*gap - (30+10*r)/9) < tol
        if r == F(1, 3):
            assert all(abs(x - OPT_MAX) < tol for x in scaled[:2])
        else:
            assert abs(scaled[-1] - OPT_SUM) < tol
    return dict(m=m, r=str(r), m_gap=float(m*gap),
                scaled_costs=[float(t) for t in scaled])


def upper_forms(a, b, P, T):
    """All coefficient choices in (1), with min and max expanded."""
    top = ((a[1]+P, b[2]-T+P), (a[0]+P, b[1]-T+P), (a[2]+2*P, b[0]-T+P))
    low = ((b[0]-2*P, a[2]+T-P), (b[2]-P, a[1]+T-P), (b[1]-P, a[0]+T-P))
    return [[x-y for x in u for y in v] for u, v in zip(top, low)]


def basis(n):
    return [[F(i == j) for j in range(n)] for i in range(n)]


def certificate():
    # Verify affine identities on all basis vectors, including the constant term.
    for x, y, a, b, v, z, d in basis(7):
        l, m, n = upper_forms([x, a, v], [y, b, z], 0, -d)
        s1, s2, s3 = y-x, b-a, z-v
        assert l[2] + l[3] + m[0] + s1-s3 == 3*d
        assert l[2] + m[0] + m[3] + s1-s2 == 3*d
        assert l[3] + l[0] + n[2] + s2-s3 == 3*d
    A = F(41, 84)
    t = F(305, 441)
    for c, r, f, z in basis(4):
        S = 7*r + 3*f
        l, m, n = upper_forms([0, 4*c-z, 10*c-2*z], [0, -4*c-z, -6*c-2*z], r, -f)
        assert l == [3*r+4*c-z, 2*r+f-6*c+z, 3*r+f-6*c-2*z, 2*r+2*f-16*c]
        assert m[:2] == [2*r+6*c+2*z, 2*r+f-4*c+z]
        assert [n[0], n[2]] == [3*r+14*c-z, 2*r+f+4*c+z]
        d11, d12 = (l[0]+9*l[1])/10, (4*l[2]+l[3])/5
        d2, d3 = (m[0]+6*m[1])/7, (n[0]+9*n[2])/10
        assert d11 == 3*S/10 - 5*c + 4*z/5
        assert d12 == 2*S/5 - 8*c - 8*z/5
        assert d2 == (2*S - 18*c + 8*z)/7
        assert d3 == 3*S/10 + 5*c + 4*z/5
        B = d11/16 + d2/36 + d3/196
        assert B == 1991*S/70560 - 281*c/784 + 757*z/8820
        assert B + t*(d12-d11)/16 == A*(S/15-c) - 79*z/4410
    assert F(256*4, 27) > OPT_MAX
    assert F(256*4*5, 81) > OPT_SUM  # (1 + sqrt(2))**2 > 5
    assert F(32*5, 81) / F(3, 10)**2 == OPT_MAX
    assert F(32, 81)*F(48, 5) / F(2, 5)**2 == F(640, 27) > OPT_MAX
    assert F(8*900, 81)*A == OPT_SUM
    assert F(281, 784) + F(757, 8820) == F(2239, 5040)
    assert F(32, 81)*A*A*F(2239, 5040) / F(1991, 70560)**2 > 52 > OPT_SUM


def main():
    certificate()
    assert len(EDGES) == 12
    examples = []
    for r in RATIONALS:
        for i in range(6, 19):
            check_instance(2**i + 3, r, expanded=True)
        for m in (8*10**4 + 3, 8*10**8 + 3, 8*10**15 + 3):
            examples.append(check_instance(m, r, expanded=False))
    print(json.dumps(dict(affine_certificate=True, expanded_instance_checks=26, maximum=str(OPT_MAX), total=str(OPT_SUM),
                          columns=["coordinate", "vertex", "total"], examples=examples), indent=2))


if __name__ == "__main__":
    main()
