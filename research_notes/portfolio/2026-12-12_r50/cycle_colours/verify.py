"""Exact verification for the inherited two-colour cycle. Python >=3.10, no IO."""
import json
from fractions import Fraction as Q
from math import comb, gcd, isqrt, lcm

P = 1000003
SHAPES = [(7, 4, 2), (6, 4, 2, 1), (5, 4, 3, 1), (4, 4, 4, 1)]
ALT_OK = (4, 4, 2)
ALT_BAD = (4, 3, 2, 1)
BASE = [4, 5, 3, 27, 19, 8, 23, 6, 15, 21, 24, 24, 21, 15, 6, 23, 8, 19, 27, 3]
ALT6 = [22, 21, 20, 20, 25, 25, 14, 21, 21, 14, 21, 22]
ALT10 = [15, 14, 25, 25, 9, 30, 27, 27, 24, 29, 30, 9, 14, 15, 6, 16, 16, 6, 29, 24]


def sites(shape):
    return [(u, v) for u, w in enumerate(shape, 1) for v in range(1, w + 1)]


def row(u, v):
    return [u ** (i + j) * v ** (4 - i + j) for j in range(3) for i in range(5)]


def jet(j, h=0, s=Q(1)):
    """Functional [z^h] P_j(-s+z), j=0,1,2 for A,B,D."""
    r = [Q(0)] * 15
    for i in range(h, 5):
        r[5 * j + i] = comb(i, h) * (-s) ** (i - h)
    return r


def dot(x, y):
    return sum(a * b for a, b in zip(x, y, strict=True))


def translate(x, y, t):
    return [a + b * t for a, b in zip(x, y, strict=True)]


def rref(rows, values):
    a = [list(map(Q, r)) + [Q(t)] for r, t in zip(rows, values, strict=True)]
    m = len(a)
    pivots, free = [], []
    for i in range(15):
        k = len(pivots)
        p = next((h for h in range(k, m) if a[h][i]), None)
        if p is None:
            free.append(i)
            continue
        a[p], a[k] = a[k], a[p]
        c = a[k][i]
        a[k] = [v / c for v in a[k]]
        for h in range(m):
            if h != k and a[h][i]:
                a[h] = translate(a[h], a[k], -a[h][i])
        pivots.append(i)
    assert len(pivots) == m
    x = [Q(0)] * 15
    for h, i in enumerate(pivots):
        x[i] = a[h][-1]
    kernel = []
    for col in free:
        v = [Q(int(i == col)) for i in range(15)]
        for h, i in enumerate(pivots):
            v[i] = -a[h][col]
        kernel.append(v)
    for r, t in zip(rows, values, strict=True):
        assert dot(r, x) == t and all(dot(r, k) == 0 for k in kernel)
    return x, kernel


def minor_poly(x, y, shift):
    a = [Q(0)] * 9
    for i in range(5):
        for j in range(5):
            a[i + j] += (-1) ** (i + j) * (x[i] * y[j + shift] - y[i] * x[j + shift])
    return a


def sign_certificate(shape):
    r = [row(*p) for p in sites(shape)]
    _, (x, y) = rref(r, [0] * 13)
    b = minor_poly(x, y, 5)
    d = minor_poly(x, y, 10)
    mult = lcm(*(z.denominator for z in b + d))
    mult = Q(mult, gcd(*(int(z * mult) for z in b + d)))
    b, d = [[int(mult * z) for z in a] for a in (b, d)]
    e = translate(d + [0], [0] + b, -1)
    assert b[0] < 0 and max(b) <= 0 and min(e) >= 0
    assert (max(e) == 0) == (shape == SHAPES[0])
    return dict(shape=shape, db=b, dd_minus_s_db=e)


def n_factors(colours, u, v):
    return sum((u, v)[k] for k in colours)


def direct_f(r, colours, u, v):
    """Integer position numerators, then exact sums. Inputs r_i positive integers."""
    assert min(r) > 0
    den = sum(r) * u * v
    x, start = [], 0
    for a, k in zip(r, colours, strict=True):
        q = (u, v)[k]
        step = u * v // q * a
        x.extend(start + j * step for j in range(q))
        start += u * v * a
    n = len(x)
    assert start == den and n == n_factors(colours, u, v)
    rr, aa = [0] * n, 0
    for i, xi in enumerate(x):
        for j in range(i + 1, n):
            gap = x[j] - xi
            kk = gap * (den - gap)
            aa += 2 * kk * kk
            rr[i] += kk
            rr[j] += kk
    return Q(n * n * aa - 2 * n * sum(t * t for t in rr) + sum(rr) ** 2, den**4)


def direct_beta(r, c, u, v):
    return 2 * direct_f(r, c, u, v) / n_factors(c, u, v) ** 4


def response(x, counts, u, v):
    n = dot(counts, (u, v))
    return 2 * dot(row(u, v), x) / (u * u * v * v * n**4)


def solve_line(samples, counts, extra, rhs):
    rows = [row(u, v) for u, v in samples]
    vals = [b * dot((u, v), counts)**4 * u*u*v*v / 2 for (u, v), b in samples.items()]
    x, (w,) = rref(rows + extra, vals + rhs)
    return x, w


def recover13(samples, counts):
    """Exact rational beta samples, known counts, heavy colour first."""
    s = Q(counts[1], counts[0])
    assert 0 < s <= 1
    a, b, d = [jet(j, 0, s) for j in range(3)]
    x, w = solve_line(samples, counts, [a], [s*s/36])
    slope = dot(w, d) / dot(w, b)
    assert slope <= s
    intercept = dot(x, d) - slope * dot(x, b)
    disc = slope**2 + 36 * intercept / (s*s)
    root = Q(isqrt(disc.numerator), isqrt(disc.denominator))
    assert root**2 == disc
    value = (s*s) * (slope + root) / 18
    assert value >= s**3 / 18
    out = translate(x, w, (value - dot(b, x)) / dot(b, w))
    assert dot(d, out) == 9 * value**2 / (s*s)
    return out


ALT_ROWS = [jet(j) for j in range(3)] + [
    [a - b + d for a, b, d in zip(jet(0, 1), jet(1, 1), jet(2, 1))]
]
ALT_RHS = [Q(1, 36), Q(1, 18), Q(1, 36), 0]


def alt_forms(x):
    def f(j, h):
        return dot(x, jet(j, h))
    delta = 15 * (f(0, 1) + 2 * f(0, 0))
    ell = -9 * (f(1, 1) + f(1, 0))
    omega = (f(0, 2) + 2 * f(0, 1) + 3 * f(0, 0)
             - f(1, 2) - f(1, 1) - f(1, 0) + f(2, 2))
    kappa = x[1] - 2 * x[0]
    return ell, delta, omega, kappa


def alt_moments(ell, delta, omega, kappa):
    j = Q(5, 12) * ell**2 - Q(15, 4) * omega
    h = j + delta
    return j, h, kappa - j / 15 - 2 * j * h / 9


def alt_certificate(shape):
    rows = ALT_ROWS + [row(*p) for p in sites(shape)]
    _, (z,) = rref(rows, [0] * 14)
    ell, delta, omega, kappa = alt_forms(z)
    w = [Q(1), Q(0), Q(0), Q(0)]
    if shape == ALT_OK:
        assert (ell, delta, omega, kappa) == (Q(900, 17), Q(-1200, 17), Q(360, 17), Q(-160, 51))
        # Bound for d phi: J' <= -600/17, H' <= J', J+H >= 1/2.
        assert kappa + Q(600, 17) * (Q(1, 15) + Q(1, 9)) > 0
    else:
        assert (ell, delta, omega, kappa) == (-750, 1525, 120, Q(-305, 6))
        w = [Q(0), Q(0), Q(0), Q(1)]
    # Independent direction on the affine space, changing only kappa.
    d = [list(alt_forms([Q(i == j) for i in range(15)])) for j in range(15)]
    rr = ALT_ROWS + [list(t) for t in zip(*d)]
    g, _ = rref(rr, [0] * 4 + list(w))
    assert list(alt_forms(g)) == w
    return dict(shape=shape, forms=list(map(str, [ell, delta, omega, kappa])),
                direction=list(map(str, z)), secondary_direction=list(map(str, g)))


def recover10(samples, m):
    """Rational alternating cycles. Parametrize the solution line by L in (0,1)."""
    x, w = solve_line(samples, (m, m), ALT_ROWS, ALT_RHS)
    l0 = alt_forms(x)[0]
    wl = alt_forms(w)[0]
    w = [a / wl for a in w]
    x = translate(x, w, -l0)
    a, b = alt_forms(x), alt_forms(w)
    assert a[0] == 0 and b[0] == 1
    # phi(L) = kappa - J/15 - 2 J H/9, with J,H quadratic.
    j = [-Q(15, 4) * a[2], -Q(15, 4) * b[2], Q(5, 12)]
    h = translate(j, [a[1], b[1], Q(0)], 1)
    coeff = [a[3], b[3], Q(0), Q(0), Q(0)]
    for i in range(3):
        coeff[i] -= j[i] / 15
        for k in range(3):
            coeff[i + k] -= 2 * j[i] * h[k] / 9
    assert coeff[4] == -Q(25, 648)
    bound = abs(int(coeff[4] * lcm(*(v.denominator for v in coeff))))
    lo, hi = Q(0), Q(1)
    while (hi - lo) * (4 * bound**2) > 1:
        ell = (lo + hi) / 2
        J, H, phi = alt_moments(*translate(a, b, ell))
        if min(J, H) < 0 or J + H < Q(1, 2) or phi > 0:
            hi = ell
        else:
            lo = ell
    ell = ((lo + hi) / 2).limit_denominator(bound)
    result = translate(x, w, ell)
    J, H, phi = alt_moments(*alt_forms(result))
    assert 0 < ell < 1 and J >= ell**2 and H >= (1 - ell)**2 and phi == 0
    assert sum(t * ell**i for i, t in enumerate(coeff)) == 0
    return result


def mod_det(matrix):
    a = [r[:] for r in matrix]
    n = len(a)
    det = 1
    for k in range(n):
        i = next(i for i in range(k, n) if a[i][k])
        if i != k:
            a[k], a[i] = a[i], a[k]
            det = -det
        det = det * a[k][k] % P
        inv = pow(a[k][k], -1, P)
        for j in range(k + 1, n):
            c = a[j][k] * inv % P
            a[j] = [(u - c*v) % P for u, v in zip(a[j], a[k])]
    return det


def witness(r, shape, expected, alternating=False):
    m, col = len(r) // 2, len(sites(shape))
    if alternating:
        c = [0, 1] * m
        assert sorted(r[::2]) == sorted(r[1::2])
    else:
        c = [0] * m + [1] * m
    matrix = []
    for u, v in sites(shape):
        line = []
        for i in range(col):
            vals = []
            for h in (-2, -1, 1, 2):
                rr = r[:]
                rr[i] += h
                rr[-1] -= h
                assert min(rr) > 0
                vals.append(direct_f(rr, c, u, v))
            slope = dot((1, -8, 8, -1), vals) / 12
            line.append(slope.numerator * pow(slope.denominator, -1, P) % P)
        matrix.append(line)
    det = mod_det(matrix)
    assert det == expected
    return dict(r=r, sum_r=sum(r), colours=c, shape=shape, entries=col**2, det_mod_p=det)


def audit_costs():
    ans = []
    for shape, lo, hi in zip(SHAPES, [Q(0), Q(1, 2), Q(2, 3)],
                             [Q(1, 2), Q(2, 3), Q(1)]):
        pairs = sites(shape)
        skipped = [(i, w+1) for i, w in enumerate(shape + (0,), 1)]
        for s in (lo, hi):
            def cost(p):
                return dot(p, (1, s))
            for i, p in enumerate(skipped):
                prev = pairs if shape != SHAPES[0] or i >= 2 else [
                    t for t in pairs if t[0] <= i+1]
                assert max(map(cost, prev)) <= cost(p)
            assert max(map(cost, pairs)) <= 3 * (1 + s)
        ans.append(dict(shape=shape, total_u=sum(u for u, v in pairs),
                        total_v=sum(v for u, v in pairs)))
    assert sorted(sum(p) for p in sites(ALT_OK)) == [2, 3, 3, 4, 4, 4, 5, 5, 5, 6]
    assert set(sites(ALT_BAD)) == {(u, v) for u in range(1, 5) for v in range(1, 6-u)}
    return ans


def reference_moments(r, c, x):
    n, k = c.count(0), c.count(1)
    s = Q(k, n)
    ll = [Q(t, sum(r)) for t in r]
    aa = [sum(z**2 for z, col in zip(ll, c) if col == j) for j in (0, 1)]
    bb = [sum(z**3 for z, col in zip(ll, c) if col == j) for j in (0, 1)]
    # Cross-check degree zero at five t, hence identically.
    for t in [Q(j) for j in range(1, 6)]:
        num = n*t + k
        g = aa[0]/t + aa[1]
        hm = bb[0]/t**2 + bb[1]
        a = Q(1, 36) + num*g/15 + num**2 * (g**2/9 - 4*hm/15)
        assert sum(x[j]*t**j for j in range(5)) == a*t*t
    q = [(-s, Q(1))[j] for j in c]
    mid = [sum(q[:i]) + z/2 for i, z in enumerate(q)]
    avg = dot(ll, mid)
    c2 = -2 * sum(z*((b-avg)**2 + h*h/12) for z, b, h in zip(ll, mid, q))
    value = dot(jet(1, 0, s), x)
    alt = all(u != v for u, v in zip(c, c[1:] + c[:1]))
    assert value == -s*c2/3 and value >= s**3/18 and (value == s**3/18) == alt
    if alt:
        assert [dot(rw, x) for rw in ALT_ROWS] == ALT_RHS
        L, delta, omega, kappa = alt_forms(x)
        J, H, phi = alt_moments(L, delta, omega, kappa)
        assert phi == 0 and [J, H] == [n*z for z in aa]
        assert L == sum(z for z, col in zip(ll, c) if col == 0)
    return alt


def verify_examples():
    cases = [
        ([2, 1, 3, 5, 2], [0, 0, 1, 0, 1]),
        ([1, 1, 1], [0, 1, 0]),
        ([1, 2, 4, 3], [0, 1, 0, 1]),
        ([1, 1, 1, 1], [1, 0, 1, 0]),
        ([1, 2, 3, 4, 5, 6], [1, 0, 1, 0, 1, 0]),
        (ALT6, [0, 1] * 6),
        (ALT10, [0, 1] * 10),
        (BASE, [0] * 10 + [1] * 10),
        ([1, 7, 4, 2, 3, 5, 1, 8, 2], [0] * 8 + [1]),
    ]
    result = []
    for r, c in cases:
        probes = {p for shape in SHAPES + [ALT_OK] for p in sites(shape)}
        check = {(u, v) for u in range(1, 7) for v in range(1, 8)}
        samples = {p: direct_beta(r, c, *p) for p in probes | check}
        counts = (c.count(0), c.count(1))
        coeffs = [recover13({p: samples[p] for p in sites(shape)}, counts) for shape in SHAPES]
        x = coeffs[0]
        assert all(y == x for y in coeffs)
        alt = reference_moments(r, c, x)
        if alt:
            assert recover10({p: samples[p] for p in sites(ALT_OK)}, counts[0]) == x
        for p, b in samples.items():
            assert response(x, counts, *p) == b
        # Unequal refinement may destroy alternation. Check actual second-step samples.
        u, v = 2, 3
        a = [Q(u)**(i+j-2) * Q(v)**(2+j-i) for j in range(3) for i in range(5)]
        y = [z*w for z, w in zip(x, a)]
        r2, c2 = [], []
        for t, k in zip(r, c):
            f = (u, v)[k]
            r2.extend([t * (u*v//f)] * f)
            c2.extend([k] * f)
        counts2 = (counts[0]*u, counts[1]*v)
        for p, q in [(1, 1), (1, 3), (2, 1), (3, 2)]:
            beta = direct_beta(r2, c2, p, q)
            assert response(y, counts2, p, q) == response(x, counts, u*p, v*q) == beta
        result.append(dict(r=r, colours=c, counts=counts, beta_3_5=str(samples[(3,5)]),
                           alternating=alt, reconstructions=4+int(alt),
                           direct_matches=len(samples), materialized_second_step=4))
    return result


def main():
    assert all(P % t != 0 for t in range(2, isqrt(P) + 1))
    report = dict(
        prime=P,
        signs=[sign_certificate(w) for w in SHAPES],
        costs=audit_costs(),
        alternating=[alt_certificate(w) for w in (ALT_OK, ALT_BAD)],
        rank=[witness(BASE, SHAPES[2], 675482),
              witness(ALT6, ALT_OK, 533092, True), witness(ALT10, ALT_OK, 870805, True)],
        examples=verify_examples())
    print(json.dumps(report, indent=2))


if __name__ == "__main__":
    main()
