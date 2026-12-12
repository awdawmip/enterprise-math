"""Exact certificates for the rank-seven quotient and the centered WZ pair."""
from fractions import Fraction as Q
from hashlib import sha256
from itertools import combinations
from math import comb, isqrt
from pathlib import Path
import json
import sys

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "pi_power"))
from verify import det  # noqa: E402


def val(n, p):
    assert n
    v = 0
    while n % p == 0:
        n //= p
        v += 1
    return v


def mul(a, b):
    c = [Q(0)]*(len(a)+len(b)-1)
    for i, x in enumerate(a):
        for j, y in enumerate(b):
            c[i+j] += x*y
    return c


def interpolate(v):
    out = [Q(0)]*len(v)
    basis = [1]
    for j in range(len(v)):
        if j:
            v = [(b-a)/j for a, b in zip(v, v[1:])]
            basis = mul(basis, [1-j, 1])
        for i, x in enumerate(basis):
            out[i] += v[0]*x
    return out


def project(g):
    a = [Q(comb(7, i), 2**(7-i)) for i in range(8)]
    for j in range(len(g)-7, -1, -1):
        c = mul(a, [comb(j, i) for i in range(j+1)])
        assert c.pop() == 1 and c[-1] == Q(2*j+7, 2)
        top = g[j+6]/c[-1]
        for i, d in enumerate(c):
            g[i] -= d*top
        assert g.pop() == 0
    assert len(g) == 6
    return g


def singular():
    grid, modulus = 52, 7**19
    b = [Q(1)]
    for i in range(7*grid-1):
        b.append(b[-1]*Q(2*i+1, 2*i+2)**7)
    columns = []
    for k in range(6):
        data = [sum(b[7*n+i]/b[n]*(7*n+i)**k for i in range(7))
                for n in range(grid)]
        rem = project(interpolate(data))
        columns.append([v.numerator*pow(v.denominator, -1, modulus) % modulus
                        for v in rem])
    matrix = [list(v) for v in zip(*columns)]
    profile = [0]
    witnesses = []
    for size in range(1, 7):
        idx = list(combinations(range(6), size))
        minors = [(det([[matrix[i][j] for j in cols] for i in rows]), rows, cols)
                  for rows in idx for cols in idx]
        best, rr, cc = min((val(d, 7), r, c) for d, r, c in minors if d)
        profile.append(best)
        assert all(d % (7**best) == 0 for d, _, _ in minors)
        witnesses.append(dict(rows=rr, columns=cc))
    assert profile == [0, 0, 1, 3, 7, 12, 18]
    return dict(grid=grid, modulus=modulus, matrix=matrix,
                minor_valuations=profile[1:], witnesses=witnesses,
                elementary_exponents=[v-u for u, v in zip(profile, profile[1:])])


def w(x, y):
    return 168*y**3+76*y**2+14*y+1-16*x*x*(6*y+1)


def F(x, y):
    return -8192*(2*x+1)*(2*y-1)


def centered_wz():
    data = []
    for x in range(10):
        for y in range(10):
            a = (y-x)**2*(4*x+2*y+1)**2*(4*x+2*y+3)**2
            b = (y+x+1)**2*(4*x-2*y+1)**2*(4*x-2*y+3)**2
            left = a*w(x+1, y)-b*w(x, y)
            right = -(2*y+1)**4*(4*x+2*y+1)**2*(4*x-2*y+3)**2*(2*x+1)
            right -= y**3*(y-x)**2*(x+y+1)**2*F(x, y)
            assert left == right
            data.append(left)
    return dict(grid=len(data), sha256=sha256(
        ",".join(map(str, data)).encode("ascii")).hexdigest())


def normalized(p, indices, digits):
    """Return L(0,m) from W_{pm}, W_m with explicit lost-digit checks."""
    indices = list(indices)
    targets = {n for m in indices for n in (m, p*m)}
    log = 0
    while p**log <= 2*max(targets):
        log += 1
    precision = digits + 14*log
    mod, out = p**precision, p**digits
    unit = 1
    v = total = 0
    values = {}
    for n in range(1, max(targets)+1):
        total = (total+unit*pow(p, v, mod)*w(0, n-1)) % mod
        u, b = 2*n-1, n
        while u % p == 0:
            u //= p
            v += 7
        while b % p == 0:
            b //= p
            v -= 7
        unit = unit*pow(u, 7, mod)*pow(8192*b**7, -1, mod) % mod
        assert 0 <= v < 7*log
        if n in targets:
            values[n] = total, unit, v
    sign = (-1)**((p-1)//2)
    ans = {}
    for m in indices:
        big, u, v = values[p*m]
        diff = (big-sign*p**3*values[m][0]) % mod
        a = val(p*m, p)
        loss = 7*a+v
        assert precision >= loss+digits and diff % (p**loss) == 0
        den = (p*m//(p**a))**7 * u
        ans[m] = diff//p**loss * pow(den, -1, out) % out
    return ans


def zero5(digits=128):
    p = 5
    mod = p**digits
    grid = p*digits
    data = list(normalized(p, range(1, grid+1), digits).values())
    assert data[0] % 5 == 3 and data[4] % 5 == 0
    delta = []
    for k in range(grid):
        delta.append(data[0])
        data = [(b-a) % mod for a, b in zip(data, data[1:])]

    def evaluate(x):
        term = 1
        ans = 0
        for k, c in enumerate(delta):
            ans += term*c
            term = term*(x-1-k)//(k+1)
        return ans % mod

    x = 0
    path = []
    for r in range(1, digits):
        s = evaluate(x) % (p**(r+1))
        assert s % (p**r) == 0
        t = -(s//p**r)*pow(3, -1, p) % p
        path.append([r, x, s, t])
        x += t*p**r
    assert evaluate(x) == 0
    return dict(grid=grid, digits=digits, one=delta[0],
                zeroth=evaluate(0), root=x, lifts=path)


def orthogonal(rows):
    gram = []
    lengths = []
    mu = []
    for row in rows:
        v = row[:]
        co = [Q(0)]*len(rows)
        for j, u in enumerate(gram):
            co[j] = sum(x*y for x, y in zip(row, u))*Q(1, lengths[j])
            v = [a-co[j]*b for a, b in zip(v, u)]
        mu.append(co)
        lengths.append(sum(x*x for x in v))
        gram.append(v)
    return mu, lengths


def lattice(x, mod, degree):
    size = degree+1
    rows = [[mod]+[0]*degree]
    for k in range(1, size):
        v = [-pow(x, k, mod)]+[0]*degree
        v[k] = 1
        rows.append(v)
    mu, lengths = orthogonal(rows)
    i = 1
    while i < size:
        for j in range(i-1, -1, -1):
            a = round(mu[i][j])
            if a:
                rows[i] = [v-a*w for v, w in zip(rows[i], rows[j])]
                mu[i][j] -= a
                for k in range(j):
                    mu[i][k] -= a*mu[j][k]
        u = mu[i][i-1]
        old = lengths[i-1]
        new = lengths[i]+u*u*old
        if 4*new >= 3*old:
            i += 1
            continue
        rows[i], rows[i-1] = rows[i-1], rows[i]
        for k in range(i-1):
            mu[i][k], mu[i-1][k] = mu[i-1][k], mu[i][k]
        v = u*old/new
        mu[i][i-1] = v
        lengths[i-1], lengths[i] = new, lengths[i]*old/new
        for k in range(i+1, size):
            a, b = mu[k][i-1], mu[k][i]
            mu[k][i] = a-u*b
            mu[k][i-1] = b+v*mu[k][i]
        i = max(1, i-1)
    assert (mu, lengths) == orthogonal(rows)
    return rows, isqrt(int(min(lengths)/size))-1


def exclusion(root):
    mod = 5**root["digits"]
    x = root["root"]
    result = []
    for degree in range(1, 11):
        rows, height = lattice(x, mod, degree)
        assert abs(det(rows)) == mod
        assert all(sum(c*x**j for j, c in enumerate(row)) % mod == 0 for row in rows)
        _, lengths = orthogonal(rows)
        assert (degree+1)*height**2 < min(lengths)
        result.append(dict(degree=degree, height=height, basis=rows))
    return result


def average(p, s):
    n = p**s
    mod = n**2
    total = sum((-1)**(j//2)*pow(j, -3, mod)
                for j in range(1, 4*n, 2) if j % p) % mod
    assert total % n == 0
    return total//n*pow(4, -1, n) % n


def euler(n):
    # Euler numbers in sech(t).
    a = [1]
    for j in range(1, n+1):
        a.append(-sum(comb(j, i)*a[i] for i in range(j % 2, j, 2)))
    return a[n]


def diagnostics(p, d):
    a0 = average(p, d)
    assert average(p, d+1) % p**d == a0
    c = -16384*a0 % p**d
    if p > 5:
        z = euler(p-5)*pow(2, -1, p) % p
        assert 3*z % p == a0 % p
    rows = []
    for a in range(1, d+1):
        args = [p**(a-1)*j for j in range(1, 5)]
        y = normalized(p, args, a)
        for m, b in y.items():
            fix = 3*m if p == 5 else 0
            assert b == (c+fix) % p**a, (p, a, m, b)
        rows.append(dict(a=a, values=list(y.values())))
    result = dict(p=p, depth=d, constant=c, checks=rows)
    if p > 5:
        old = 1536*z % p
        result.update(beta_mod_p=z, example6_2_mod_p=old,
                      measured_mod_p=rows[0]["values"][0])
    return result


if __name__ == "__main__":
    files = [Path(__file__).resolve(), ROOT / "pi_power" / "verify.py"]
    hashes = {str(f.relative_to(ROOT)): sha256(f.read_bytes()).hexdigest() for f in files}
    root = zero5()
    tests = [diagnostics(p, d) for p, d in ((5, 5), (7, 4), (11, 3), (13, 3),
                                           (17, 2), (19, 2), (23, 2), (29, 2),
                                           (31, 1), (37, 1), (41, 1), (43, 1))]
    print(json.dumps(dict(sha256=hashes, centered_wz=centered_wz(),
                          singular=singular(), diagnostics=tests, root5=root,
                          small_polynomial_exclusion=exclusion(root)), indent=2))
