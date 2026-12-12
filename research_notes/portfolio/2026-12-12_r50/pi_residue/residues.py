"""Rank-five singular transfer certificate and direct checks. Python 3.10+."""
from fractions import Fraction as Q
from functools import lru_cache
from hashlib import sha256
from itertools import combinations
from math import comb, prod
from pathlib import Path
import json
import sys

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "pi_power"))
from verify import det, kernel, weight  # noqa: E402

HALF = Q(1, 2)


def val(x, p):
    assert x
    n = 0
    while x % p == 0:
        x //= p
        n += 1
    return n


def mul(a, b):
    ans = [Q(0)]*(len(a)+len(b)-1)
    for i, x in enumerate(a):
        for j, y in enumerate(b):
            ans[i+j] += x*y
    return ans


def interpolate(y):
    """Exact Newton interpolation on 0,...,len(y)-1."""
    basis = [1]
    coeff = [Q(0)]*len(y)
    for k in range(len(y)):
        if k:
            y = [(v-u)/k for u, v in zip(y, y[1:])]
            basis = mul(basis, [1-k, 1])
        for i, b in enumerate(basis):
            coeff[i] += b*y[0]
    return coeff


def project(g, alpha):
    """Exact division by D^o with upper alpha and z=1, at X=0."""
    a = [1]
    for w in alpha:
        a = mul(a, [w, 1])
    for j in range(len(g)-5, -1, -1):
        coeff = mul(a, [comb(j, k) for k in range(j+1)])
        assert coeff.pop() == 1 and coeff[-1] == j+Q(5, 2)
        u = g[j+4]/coeff[-1]
        for k, c in enumerate(coeff):
            g[k] -= c*u
        assert g.pop() == 0
    assert len(g) == 4
    return g


def resonance(kind):
    alpha = [HALF]*3 + ([Q(1, 4), Q(3, 4)] if kind == "A" else [HALF]*2)
    n, mod = 32, 5**9
    b = [Q(1)]
    for i in range(5*n-1):
        b.append(b[-1]*prod((i+a)/(i+1) for a in alpha))
    cols = []
    for k in range(4):
        data = [sum(b[5*j+i]/b[j]*(5*j+i)**k for i in range(5))
                for j in range(n)]
        coeff = interpolate(data)
        rem = project(coeff, alpha)
        cols.append([x.numerator*pow(x.denominator, -1, mod) % mod for x in rem])
    matrix = [list(c) for c in zip(*cols)]
    profile = [0]
    witnesses = []
    for size in range(1, 5):
        indices = list(combinations(range(4), size))
        minors = [(det([[matrix[i][j] for j in cols] for i in rows]), rows, cols)
                  for rows in indices for cols in indices]
        best, rr, cc = min((val(d, 5), r, c) for d, r, c in minors if d)
        profile.append(best)
        assert all(d % (5**best) == 0 for d, _, _ in minors)
        witnesses.append(dict(rows=rr, columns=cc))
    assert profile == [0, 0, 1, 4, 8]
    return dict(grid=n, modulus=mod, matrix=matrix,
                minor_valuations=profile[1:], witnesses=witnesses,
                elementary_exponents=[v-u for u, v in zip(profile, profile[1:])])


def residue(x, m):
    return x.numerator*pow(x.denominator, -1, m) % m


def harmonic2(p, d):
    n = p**((d+2)//2)
    mod = n**2*p**d
    s = 2*sum(pow(j, -1, mod) for j in range(1, n) if j % p) % mod
    assert s % (n*n) == 0
    return s//(n*n)


@lru_cache(maxsize=None)
def central(k):
    return Q(comb(2*k, k)**2, 16**k)


def block(kind, x, n):
    """Return W_n(x), b_n(x) by the original ratios."""
    b = Q(1)
    s = Q(0)
    for y in range(n):
        s += b*weight(kind, x, y)
        t = y+HALF
        b *= t**3/((y+1)**3*(x+y+1)**2)
        if kind == "A":
            b *= (2*y+HALF-x)*(2*y+1+HALF-x)/64
        else:
            b *= -(t-x)*(t+x)/4
    if x == 0:
        assert b == kernel(kind, n)
    return s, b


def xaxis(kind, p, x):
    kappa = 256 if kind == "A" else 16

    def s(n):
        return sum(central(i)/(2*i+1) for i in range(n))

    return -2*kappa*(s(p*x)-s(x)/p)/((p*x)**2*central(p*x))


def sample(kind, p, x, y):
    if not y:
        return xaxis(kind, p, x)
    big, b = block(kind, p*x, p*y)
    small, _ = block(kind, x, y)
    g = central(x)/central(p*x)
    return (big-p*p*g*small)/(p**5*y**3*(x+y)**2*b)


def differences(kind, p, n):
    # The origin uses the theorem's constant to enough digits.
    from math import factorial
    need = 1+2*val(factorial(n), p)
    target = -14*(256 if kind == "A" else 16)*harmonic2(p, need)
    data = [[sample(kind, p, i, j) if i+j else Q(target)
             for j in range(n+1)] for i in range(n+1)]
    checks = 0
    for i in range(n+1):
        row = data[0]
        for j in range(n+1):
            v = val(factorial(i)*factorial(j), p)
            if i+j:
                assert residue(row[0], p**(v+1)) == 0
                checks += 1
            row = [b-a for a, b in zip(row, row[1:])]
        data = [[b-a for a, b in zip(u, v)] for u, v in zip(data, data[1:])]
    return dict(p=p, side=n+1, mixed_checks=checks)


def direct(kind):
    kappa = 256 if kind == "A" else 16
    out = []
    for p, d in ((5, 4), (7, 3), (11, 2), (13, 2), (17, 1), (19, 1),
                 (23, 1), (29, 1), (31, 1), (37, 1), (41, 1), (43, 1)):
        h = harmonic2(p, d)
        tests = 0
        for a in range(1, d+1):
            for m in range(1, 5 if p**a < 200 else 2):
                t = p**(a-1)*m
                w = sample(kind, p, 0, t)
                c = sample(kind, p, t, 0)
                assert residue(w, p**a) == residue(c, p**a) == -14*kappa*h % p**a
                tests += 1
        out.append(dict(p=p, depth=d, normalized_mod_pd=-14*kappa*h % p**d,
                        paired_tests=tests))
    return out


def zero7(kind):
    f1 = residue(sample(kind, 7, 0, 1), 49)
    f2 = residue(sample(kind, 7, 0, 2), 49)
    assert f1 % 7 == f2 % 7 == 0
    slope = (f2-f1)//7 % 7
    intercept = (f1//7-slope) % 7
    inv = pow(slope, -1, 7)
    x = -intercept*inv % 7
    lifts = []
    for r in range(1, 4):
        # L(0,x)/7 vanishes modulo 7^r.
        f = residue(sample(kind, 7, 0, x), 7**(r+2))
        assert f % (7**(r+1)) == 0
        digit = -(f // 7**(r+1))*inv % 7
        lifts.append(dict(r=r, x=x, value=f, next_digit=digit))
        x += digit*7**r
    return dict(mod49=[f1, f2], intercept=intercept, slope=slope,
                steps=lifts, root_mod_2401=x)


def report(kind):
    return dict(singular=resonance(kind), zero7=zero7(kind), layers=direct(kind),
                mixed=[differences(kind, p, n) for p, n in ((5, 7), (7, 8), (11, 3))])


if __name__ == "__main__":
    files = [Path(__file__).resolve(), ROOT / "pi_power" / "verify.py"]
    hashes = {str(f.relative_to(ROOT)): sha256(f.read_bytes()).hexdigest() for f in files}
    print(json.dumps(dict(sha256=hashes, A=report("A"), B=report("B")), indent=2))
