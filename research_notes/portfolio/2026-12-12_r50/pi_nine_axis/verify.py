"""Rank-four terminal certificate and checks of the rank-nine special value."""
from fractions import Fraction as F
from hashlib import sha256
from math import comb, gcd, prod
from pathlib import Path
import json

HERE = Path(__file__).resolve().parent
CONSTANT = 195035136


def det(rows):
    a = [row[:] for row in rows]
    sign = 1
    last = 1
    for j in range(len(a)-1):
        i = next((i for i in range(j, len(a)) if a[i][j]), None)
        if i is None:
            return 0
        if i != j:
            sign *= -1
            a[i], a[j] = a[j], a[i]
        d = a[j][j]
        for i in range(j+1, len(a)):
            for k in range(j+1, len(a)):
                z = d*a[i][k]-a[i][j]*a[j][k]
                assert z % last == 0
                a[i][k] = z//last
        last = d
    return sign*a[-1][-1]


def matrix(n):
    keys = [(i, d-i) for d in range(2*n-1) for i in range(n) if 0 <= d-i < n]
    keys.remove((1, 3))
    keys.append((1, 3))
    assert len(keys) == n*n and keys[13] == (4, 0)
    falling = []
    for m in range(n):
        v = [1]
        for i in range(1, n):
            v.append(v[-1]*(m-i+1))
        falling.append(v)
    rows = []
    for m in range(n):
        w = [comb(2*q, q)**4*256**(m-q) for q in range(m+1)]
        g = gcd(*w)
        moments = [sum((c//g)*falling[k][j] for k, c in enumerate(w))
                   for j in range(n)]
        rows.append([falling[m][i]*moments[j] for i, j in keys])
    return rows


def saturate(rows, p):
    pivots = []
    divisions = []
    for row in rows:
        v = row[:]
        d = 0
        while True:
            for j, a in pivots:
                c = v[j] % p
                if c:
                    v = [x-c*y for x, y in zip(v, a)]
            k = next((j for j, t in enumerate(v) if t % p), None)
            if k is not None:
                break
            assert any(v)
            v = [x//p for x in v]
            d += 1
        assert all(k != j for j, _ in pivots)
        inv = pow(v[k], -1, p)
        pivots.append((k, [x*inv for x in v]))
        divisions.append(d)
        if sum(j < 14 for j, _ in pivots) == 14:
            return dict(p=p, rows=len(pivots), pivots=[j for j, _ in pivots],
                        divisions=divisions)
    raise ArithmeticError(p)


def algebra():
    a = matrix(40)
    minors = [det([r[:14] for r in a[i:i+14]]) for i in range(27)]
    g = gcd(*minors)
    assert g
    factors = {}
    for p in (2, 3, 5, 7, 11, 13, 17, 19):
        while g % p == 0:
            factors[p] = factors.get(p, 0)+1
            g //= p
    assert g == 1
    return dict(minors=minors, factors=factors,
                small=[saturate(a, p) for p in factors if p != 2])


def dougall():
    h = F(1, 2)
    def harmonic(n):
        return sum((1/(j+h) for j in range(n)), F(0))
    values = []
    for n in range(25):
        x = -n-h
        a = h+2*x
        t = F(1)
        left = F(0)
        for j in range(1, n+1):
            t *= ((x+j-h)/(x+j))**4
            left += t*(F(1, j)+1/(j+a))
        assert left == 4*harmonic(n)-harmonic(2*n)
        values.append(str(left))
    return values


def mod(t, m):
    return t.numerator*pow(t.denominator, -1, m) % m


def special(p):
    # Compute p^[p=5] * 195035136 Z_p(5) modulo p^6 by Volkenborn moments.
    bern = [F(1)]
    for k in range(1, 8):
        bern.append(-sum(comb(k+1, i)*x for i, x in enumerate(bern))/(k+1))
    m = p**6
    scale = F(CONSTANT*p**int(p == 5), 4*p)
    exact = sum(scale*(-p)**k*comb(k+3, 3)*b*sum(F(1, i**(k+4)) for i in range(1, p))
                for k, b in enumerate(bern))
    return mod(exact, m)


def diagnostics():
    # Cross-check with normalized values directly evaluated in the first package.
    file = HERE.parent/"pi_nine"/"checked.json"
    checked = json.loads(file.read_text())
    direct = []
    for case in checked["direct"]:
        p = case["p"]
        z = special(p)
        count = 0
        for a, row in enumerate(case["values"], 1):
            for j, val in enumerate(row, 1):
                k = a
                while j % p == 0:
                    k += 1
                    j //= p
                assert (val-z) % p**min(k, 6) == 0
                count += 1
        direct.append(dict(p=p, constant=z, checks=count))
    for case in checked["roots"]:
        assert case["coeff"][0] == special(case["p"])
    return dict(rank_nine_sha256=sha256(file.read_bytes()).hexdigest(), direct=direct)


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Enable assertions.")
    assert 2**19*12*31 == CONSTANT
    print(json.dumps(dict(sha256=sha256(Path(__file__).read_bytes()).hexdigest(),
                          algebra=algebra(), dougall=dougall(),
                          diagnostics=diagnostics()), indent=2))
