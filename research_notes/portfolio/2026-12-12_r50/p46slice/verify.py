"""Discriminants for the line section of the P46 conic net."""
from hashlib import sha256
from math import isqrt
from pathlib import Path
from runpy import run_path
import json


source = Path(__file__).resolve().parent.parent/'p46net'/'verify.py'
digest = sha256(source.read_bytes()).hexdigest()
assert digest == '44dea97a6af279f735b189c5292eab7a395458b1f3a278e5fcb5909219e76de4'
base = run_path(str(source))
Cubic, r, B, C = [base[k] for k in ('Cubic', 'r', 'B', 'C')]


def det(A):
    # Subsets describe columns already used in the permutation expansion.
    n = len(A)
    states = {0: Cubic(1)}
    for row in A:
        new = {}
        for used, c in states.items():
            for j, z in enumerate(row):
                if used & (1 << j) or z == 0:
                    continue
                sign = -1 if (used >> (j+1)).bit_count() % 2 else 1
                k = used | (1 << j)
                new[k] = new.get(k, Cubic()) + sign*c*z
        states = new
    return states.get((1 << n)-1, Cubic())


def resultant(f):
    # Sylvester matrix of f and f'. Input by increasing degree.
    g = [i*x for i, x in enumerate(f)][1:]
    rows = []
    for h, length in ((f, len(g)-1), (g, len(f)-1)):
        for j in range(length):
            rows.append([0]*j+h[::-1]+[0]*(length-1-j))
    return det(rows)


def norm(z):
    cols = [(z*r**i).v for i in range(3)]
    n = det(list(zip(*cols)))
    assert n.v[1:] == (0, 0)
    return n.v[0]


def val(f, t):
    v = Cubic()
    for x in f[::-1]:
        v = t*v+x
    return v


def reduce_mod(z, x, p):
    a, b, c = (z if isinstance(z, Cubic) else Cubic(z)).v
    return (a+b*x+c*x*x) % p


def gcd_mod(f, g, p):
    def trim(h):
        while h and h[-1] % p == 0:
            h.pop()
        return h

    f, g = trim(f.copy()), trim(g.copy())
    while g:
        while len(f) >= len(g):
            n = len(f)-len(g)
            c = f[-1]*pow(g[-1], -1, p) % p
            for i, x in enumerate(g):
                f[i+n] = (f[i+n]-c*x) % p
            trim(f)
        f, g = g, f
    return [(x*pow(f[-1], -1, p)) % p for x in f]


def main():
    V = [36*(r-6), 12*(r*r-18), 2*(r*r-6*r+6), -2*r, Cubic(-1)]
    P = [Cubic(), 24*C, 24*B, Cubic(24), Cubic()]
    D = [Cubic(62208), 124416-20736*r-3456*r*r,
         31104-34560*r+7200*r*r, 33696-7776*r+144*r*r,
         -72-1932*r+408*r*r, 288+252*r-58*r*r, -96-8*r+7*r*r]
    # Both resultants are compared before division by their leading coefficient.
    for t in range(8):
        f = [x-t*y for x, y in zip(P, V)]
        assert f[-1] == t
        assert resultant(f) == -(2**14)*(3**6)*t*val(D, t)
    H = 4714331093*r*r-5036873672*r-33646180632
    assert resultant(D) == 2**46 * 3**25 * D[-1] * H
    assert norm(D[-1]) == -2**4 * 3**2 * 5**4
    assert norm(H) == -2**4 * 3**2 * (397*6410647)**3
    assert reduce_mod(H, 2, 5) != 0
    assert gcd_mod([36, 0, -6, 1], list(D[-1].v), 5) == [2, 1, 1]
    assert not any((x*x+x+2) % 5 == 0 for x in range(5))
    special = []
    for p, x, t in [(397, 263, 34), (6410647, 1541471, 897462)]:
        assert all(p % n for n in range(2, isqrt(p)+1))
        assert gcd_mod([36, 0, -6, 1], list(H.v), p) == [p-x, 1]
        h = [reduce_mod(z, x, p) for z in D]
        g = [i*d % p for i, d in enumerate(h)][1:]
        assert gcd_mod(h, g, p) == [p-t, 1]
        special.append(dict(characteristic=p, r=x, t=t, D=h))
    return dict(source_sha256=digest, D=[z.v for z in D],
                norm_D6=norm(D[-1]), H=H.v, norm_H=norm(H), special=special,
                at_5=dict(D6_f_gcd=[2, 1, 1], basis="ascending powers of r"))


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Assertions required")
    print(json.dumps(main(), sort_keys=True, ensure_ascii=False, indent=2))
