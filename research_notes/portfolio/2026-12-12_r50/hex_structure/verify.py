"""Exhaustive lattice checks and local shell certificates, Python 3.10+."""
from itertools import product
from math import gcd, isqrt
import json


def rot(z, k=1):
    q, r = z
    for _ in range(k % 6):
        q, r = -r, q+r
    return q, r


def mirror(z, k=0):
    q, r = z
    return rot((q+r, -r), k)


def sub(x, y):
    return x[0]-y[0], x[1]-y[1]


def height(z):
    q, r = z
    return max(abs(2*q+r), abs(q+2*r), abs(q-r))


def norm(z):
    q, r = z
    return q*q+q*r+r*r


def hexagon(s):
    return {(q, r) for q in range(-s, s+1) for r in range(-s, s+1)
            if height((q, r)) <= s}


def hnf(x, y):
    """Hermite form with columns (a,0), (b,d), 0<=b<a."""
    a1, u = x
    a2, v = y
    det = abs(a1*v-a2*u)
    assert det
    while v:
        q = u // v
        u, v = v, u-q*v
        a1, a2 = a2, a1-q*a2
    d = abs(u)
    a = det // d
    b = (a1 if u > 0 else -a1) % a
    form = (a, b, d)
    assert inside(form, x) and inside(form, y)
    return form


def basis(form):
    a, b, d = form
    return (a, 0), (b, d)


def encode(form, z):
    a, b, d = form
    q, r = z
    t, r0 = divmod(r, d)
    return (q-t*b) % a, r0


def inside(form, z):
    return encode(form, z) == (0, 0)


def symmetry(form):
    w = all(inside(form, rot(z)) for z in basis(form))
    refs = [k for k in range(6) if all(inside(form, mirror(z, k)) for z in basis(form))]
    return w, refs


def index(form):
    a, _, d = form
    return a*d


def is_cyclic(form):
    return gcd(*form) == 1


def valid(form, s):
    """Direct intersection test with H_{2s}, one horizontal row per vertical multiple."""
    a, b, d = form
    if a <= s:
        return False
    u = 2*s
    for t in range(1, (2*u)//(3*d)+1):
        r = t*d
        lo = max(-((u+r)//2), -u-2*r, r-u)
        hi = min((u-r)//2, u-2*r, r+u)
        if lo + ((b*t - lo) % a) <= hi:
            return False
    return True


def enumerate_hnf(low, high):
    for d in range(1, high+1):
        for a in range((low+d-1)//d, high//d+1):
            for b in range(a):
                yield a, b, d


def add_orbit(out, x, y):
    for k in range(3):
        out.add(hnf(rot(x, k), rot(y, k)))


def classified(s, cap):
    """All packing lattices from the shortest-vector parametrization."""
    ans = set()
    for R in range(2*s+1, isqrt(4*cap)+1):
        for p in range(-(R//3), R//3+1):
            if (R-p) % 2:
                continue
            x = ((R-p)//2, p)
            V = (R+3*p)//2
            for alpha in range(R):
                for beta in range(max(R, alpha+V), (3*cap+V*alpha)//R + 1):
                    i, j = beta-R, beta-V-alpha
                    if (alpha+beta) % 3:
                        continue
                    assert (i+j) % 3 == 0
                    y = ((2*alpha-beta)//3, (2*beta-alpha)//3)
                    f = hnf(x, y)
                    assert 3*index(f) == 3*norm(x) + (R-V)*i + V*j
                    assert index(f) <= cap and height(x) == R
                    add_orbit(ans, x, y)
    return ans


def near(s):
    """Closed forms in [K,m^2] for s=3a."""
    m, a = s+1, s//3
    ideals = set()
    k = 0
    while k*(k+1) <= a:
        x = m+k, -2*k-1
        for z in (x, mirror(x)):
            ideals.add(hnf(z, rot(z)))
        k += 1
    rhombi = set()
    add_orbit(rhombi, (m, -1), (-1, m))
    shears = set()
    x, y = (m, -1), (0, m)
    add_orbit(shears, x, y)
    add_orbit(shears, mirror(x), mirror(y))
    square = (m, 0, m)
    assert len(ideals) == 2*k and len(rhombi) == 3 and len(shears) == 6
    union = ideals | rhombi | shears | {square}
    assert len(union) == len(ideals)+10
    for f in union:
        D = index(f)
        W, S = symmetry(f)
        matched = sum(inside(f, rot((m, 0), i)) for i in range(3))
        if f in ideals:
            assert W and not S and matched == 0
            assert (D-(s*s+s+1)) % 6 == 0
        elif f in rhombi:
            assert D == m*m-1 and not W and len(S) == 2 and matched == 0 and is_cyclic(f)
        elif f in shears:
            assert D == m*m and not W and not S and matched == 1 and is_cyclic(f)
        else:
            assert f == square and W and S == list(range(6)) and matched == 3
            assert not is_cyclic(f)
    assert sorted(k for f in rhombi for k in symmetry(f)[1]) == list(range(6))
    return union


def check_hnf(m, cap):
    s = m-1
    K = s*s+s+1
    seen, found = 0, set()
    points = hexagon(s)
    assert len(points) == K
    for f in enumerate_hnf(K, cap):
        seen += 1
        ok = valid(f, s)
        if ok or m <= 7:
            assert ok == (len({encode(f, z) for z in points}) == K)
        if ok:
            found.add(f)
    assert found == classified(s, cap)
    assert {f for f in found if index(f) <= m*m} == near(s)
    dist = {}
    for f in sorted(found, key=index):
        D = index(f)
        dist[D] = dist.get(D, 0) + 1
    return dict(m=m, cap=cap, forms=seen, accepted=len(found), by_index=dist)


def local(m):
    s = m-1
    a, R = s//3, 2*s+1
    # A=2q+r=m and A=R give one outer face and all candidate centres above it.
    F = [(q, m-2*q) for q in range(a+1, 2*a+1)]
    C = [(q, R-2*q) for q in range(2*a+1, 4*a+1)]
    assert all(height(z) == m for z in F) and all(height(z) == R for z in C)
    assert height(sub(C[-1], C[0])) < R
    ok = [z for z in C if all(height(sub(z, t)) <= s for t in F)]
    assert ok == [(s, 1), (m, -1)]
    patterns = []
    for signs in product(range(2), repeat=6):
        centres = [rot(ok[b], i) for i, b in enumerate(signs)]
        if all(height(sub(x, y)) >= R for i, x in enumerate(centres) for y in centres[i+1:]):
            patterns.append(signs)
    assert patterns == [(0,)*6, (1,)*6]
    if m <= 64:
        shell = [rot(z, i) for z in F for i in range(6)]
        assert set(shell) == {z for z in hexagon(m) if height(z) == m}
        for z in F:
            for j in range(6):
                for y in F:
                    assert (height(sub(z, rot(y, j))) >= R) == (j == 3)
        if m <= 16:
            H = hexagon(s)
            assert {sub(z, y) for z in H for y in H} == hexagon(2*s)
    return dict(m=m, shell_size=6*a, neighbours=ok, cyclic_patterns=len(patterns))


def main():
    small = [check_hnf(m, 2*m*m if m <= 10 else m*m) for m in range(4, 29, 3)]
    scales = []
    for t in range(1, 10):
        m = 4**t
        s = m-1
        all_forms = near(s)
        K = s*s+s+1
        first = sorted(f for f in all_forms if index(f) == K)
        assert first == [(K, s, 1), (K, K-m, 1)]
        assert sum(index(f) == m*m for f in all_forms) == 7
        scales.append(dict(t=t, m=m, K=K, extremal=first, number_to_m2=len(all_forms),
                           noncyclic_below_m2=sum(not is_cyclic(f) and index(f) < m*m for f in all_forms)))
    print(json.dumps(dict(exhaustive=small,
                          local=[local(m) for m in (4, 7, 10, 16, 64, 256, 1024, 4096)],
                          frozen_scales=scales), indent=2))


if __name__ == "__main__":
    main()
