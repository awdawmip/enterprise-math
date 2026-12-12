"""Diagonal polynomial identity and Zhao rank-nine normalized endpoint values."""
from fractions import Fraction as Q
from hashlib import sha256
from math import comb
from pathlib import Path
import json
import sys

HERE = Path(__file__).resolve().parent
CULLEN = HERE.parent/"pi_nine"
sys.path.insert(0, str(CULLEN))
from finite import F, roots


def w(y):
    return 4528*y**4+3180*y**3+972*y**2+147*y+9


def polynomial(x, y):
    return (x**3*(1640*y**2+360*y+26)
            +x**2*(6560*y**3+2260*y**2+284*y+13)
            +x*(9160*y**4+4600*y**3+942*y**2+88*y+3)
            +y*w(y))


def identity():
    h = Q(1, 2)
    for x in range(12):
        for y in range(12):
            u = (x-h-2*y)*F(x-y-1, y)+32768*y**5*(4*x+2*y-3)*(x+y)**5
            v = 8*(x-h)**5*(x+3*y-1)*polynomial(x, y)
            assert u == v
    return dict(grid=12, degree=11)


def direct(p, d):
    modulus = p**(9*d+48)
    targets = {p**a*j for a in range(d+1) for j in range(1, 7)}
    data = {}
    b = v = 0
    u = 1
    for k in range(1+max(targets)):
        if k in targets:
            data[k] = b, u, v
        if k <= 24:
            method2 = ((-1)**k * comb(2*k, k)**7 * comb(4*k, 2*k) * comb(3*k, k)
                       * pow(2, -24*k, modulus))
            assert (method2-pow(p, v, modulus)*u) % modulus == 0
        b = (b+pow(p, v, modulus)*u*w(k)) % modulus
        c = -3*(2*k+1)**5*(4*k+1)*(4*k+3)*(3*k+1)*(3*k+2)
        e = 2**17*(k+1)**9
        while c % p == 0:
            c //= p
            v += 1
        while e % p == 0:
            e //= p
            v -= 1
        assert v >= 0
        u = u*c*pow(e, -1, modulus) % modulus
    out = []
    for a in range(1, d+1):
        row = []
        for j in range(1, 7):
            n = p**a*j
            full, unit, v = data[n]
            assert v == data[j][2]
            exponent = v+9-(p == 5)
            t = n//p
            while t % p == 0:
                t //= p
                exponent += 9
            diff = (full-p**4*data[n//p][0]) % modulus
            assert modulus % (p**(exponent+6)) == 0 and diff % (p**exponent) == 0
            row.append(diff//p**exponent*pow(t**9*unit, -1, p**6) % p**6)
        out.append(row)
    return dict(p=p, depth=d, first_digit=out[0][0] % p, values=out)


def check():
    source = HERE.parent/"pi_nine_axis"/"checked.json"
    axis = json.loads(source.read_text())["diagnostics"]["direct"]
    constants = {d["p"]: d["constant"] for d in axis}
    cases = [(3, 8), (5, 5), (7, 4), (11, 3), (13, 3), (17, 2),
             (19, 2), (23, 2), (29, 2), (31, 2), (37, 2), (283, 1)]
    raw = [direct(p, d) for p, d in cases]
    for rec in raw:
        p = rec["p"]
        if p not in constants:
            assert p == 283
            z = 3047424*sum(pow(i, -4, p*p) for i in range(1, p))
            assert z % p == 0
            constants[p] = (z//p)*16 % p
        for a, row in enumerate(rec["values"], 1):
            for n, v in enumerate(row, 1):
                k = a
                while n % p == 0:
                    k += 1
                    n //= p
                assert (64*v-constants[p]) % p**min(k, 6) == 0
    digits = [roots(r) for r in raw if r["p"] in (31, 37)]
    for u in digits:
        p = u["p"]
        assert (64*u["coeff"][0]-constants[p]) % p**6 == 0
    files = [Path(__file__).resolve(), CULLEN/"finite.py", source]
    hashes = {str(f.relative_to(HERE.parent)): sha256(f.read_bytes()).hexdigest()
              for f in files}
    return dict(sha256=hashes, identity=identity(), direct=raw, roots=digits)


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Enable assertions.")
    print(json.dumps(check(), indent=2))
