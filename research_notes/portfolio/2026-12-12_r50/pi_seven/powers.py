"""Common-kernel certificate for the Gourevitch weights. Python 3.10+."""
from math import gcd, lcm
from hashlib import sha256
from pathlib import Path
import sys
import json

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
sys.path.insert(0, str(HERE.parent / "pi_power"))
from wz import terms
from verify import falling, det


def rows(n):
    pairs = [(i, d-i) for d in range(2*n-1) for i in range(d+1)
             if i < n and d-i < n]
    assert len(pairs) == n*n and pairs[27] == (6, 0)
    polys = [falling(q, n) for q in range(n)]
    matrix = []
    for r in range(n):
        b = terms(r)
        den = lcm(*(u.denominator for u in b))
        z = [int(u*den) for u in b]
        g = gcd(*z)
        z = [u//g for u in z]
        column = [sum(c*polys[q][j] for q, c in enumerate(z)) for j in range(n)]
        matrix.append([polys[r][i]*column[j] for i, j in pairs])
    return matrix


def saturated(a, p):
    pivots = []
    divisions = []
    for row in a:
        v = row[:]
        d = 0
        while True:
            for j, u in pivots:
                c = v[j] % p
                if c:
                    v = [x-c*y for x, y in zip(v, u)]
            j = next((i for i, x in enumerate(v) if x % p), None)
            if j is not None:
                break
            assert any(v)
            v = [x//p for x in v]
            d += 1
        c = pow(v[j], -1, p)
        pivots.append((j, [x*c for x in v]))
        divisions.append(d)
        if sum(k < 28 for k, _ in pivots) == 28:
            return dict(p=p, rows=len(pivots), pivots=[k for k, _ in pivots],
                        divisions=divisions)
    raise ArithmeticError((p, "not enough pivots"))


def algebra():
    a = rows(50)
    minors = [det([v[:28] for v in a[i:i+28]]) for i in range(23)]
    g = gcd(*minors)
    assert g
    factors = {}
    for p in (2, 3, 5, 7, 11, 13, 17, 19):
        while g % p == 0:
            factors[p] = factors.get(p, 0)+1
            g //= p
    assert g == 1
    small = [saturated(a, p) for p in (5, 7, 11, 13, 17, 19)]
    return dict(n=50, gcd_factorization=factors, saturated=small, minors=minors)


def direct(p, d):
    # Original, unshifted sum W_n and the terminal b_n.  Quotients retain
    # extra precision to check the predicted gain for all multiples 1,...,5.
    mod = p**(8*d+15)
    sign = (-1)**((p-1)//2)
    targets = {p**a*m for a in range(d+1) for m in range(1, 6)}
    unit = 1
    v = w = 0
    values = {}
    for n in range(1, max(targets)+1):
        k = n-1
        pol = 168*k**3+76*k**2+14*k+1
        w = (w+unit*pow(p, v, mod)*pol) % mod
        u, b = 2*n-1, n
        while u % p == 0:
            u //= p
            v += 7
        while b % p == 0:
            b //= p
            v -= 7
        unit = unit*pow(u, 7, mod)*pow(8192*b**7, -1, mod) % mod
        assert v >= 0
        if n in targets:
            values[n] = w, unit, v
    report = []
    for a in range(1, d+1):
        residues = []
        for m in range(1, 6):
            n = p**a*m
            full, u, v = values[n]
            diff = (full-sign*p**3*values[n//p][0]) % mod
            assert diff % (p**(7*a)) == 0
            residues.append(diff//(p**(7*a)) % p**a)
        report.append(dict(a=a, residuals=residues))
    return dict(p=p, checks=report)


if __name__ == "__main__":
    files = [Path(__file__).resolve(), HERE / "wz.py", HERE.parent / "pi_power" / "verify.py"]
    hashes = {str(f.relative_to(HERE.parent)): sha256(f.read_bytes()).hexdigest()
              for f in files}
    diagnostics = [direct(p, d) for p, d in ((5, 5), (7, 4), (11, 3), (13, 3),
                                               (17, 2), (19, 2), (23, 2), (29, 2))]
    print(json.dumps(dict(sha256=hashes, algebra=algebra(), direct=diagnostics), indent=2))
