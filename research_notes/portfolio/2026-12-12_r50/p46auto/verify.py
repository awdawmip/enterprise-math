"""Coefficient checks for the geometric polarized automorphism groups of P46."""
from hashlib import sha256
from itertools import permutations
from pathlib import Path
from runpy import run_path
import json


source = Path(__file__).resolve().parent.parent/'p46net'/'verify.py'
digest = sha256(source.read_bytes()).hexdigest()
assert digest == '44dea97a6af279f735b189c5292eab7a395458b1f3a278e5fcb5909219e76de4'
base = run_path(str(source))


def norm(x):
    r = base['r']
    a, b, c = [z.v for z in (x, x*r, x*r*r)]
    return (a[0]*(b[1]*c[2]-b[2]*c[1])
            - a[1]*(b[0]*c[2]-b[2]*c[0])
            + a[2]*(b[0]*c[1]-b[1]*c[0]))


def integral():
    r, B, C = base['r'], base['B'], base['C']
    N = 2*r-9
    assert B+N == 5*(r-3)
    assert B*B-(36-C) == 4*C
    assert N*N+3 == 4*(r*r-9*r+21)
    assert norm(r*r-9*r+21) == 27
    L, M = 2*(B-N), C-39
    res = L*L*(36-C)+2*B*L*M+M*M
    assert res == -9*(70*r*r-160*r-649)
    assert norm(res) == 3**6 * 383**2
    assert all(383 % i for i in range(2, 20))
    assert (332**3-6*332**2+36) % 383 == 0
    assert (70*332*332-160*332-649) % 383
    assert (332-6) % 383 == (-57) % 383
    assert (332*(332-6)) % 383 == 226
    return dict(resultant=res.v, norm=norm(res))


class Field:
    """F_p[j] for j^2 = m, using the current p and m."""
    def __init__(self, a=0, b=0):
        self.a, self.b = a % p, b % p

    def pair(self):
        return self.a, self.b

    def __eq__(self, x):
        return self.pair() == (x if isinstance(x, Field) else Field(x)).pair()

    def __add__(self, x):
        x = x if isinstance(x, Field) else Field(x)
        return Field(self.a+x.a, self.b+x.b)

    __radd__ = __add__

    def __neg__(self):
        return Field(-self.a, -self.b)

    def __sub__(self, x):
        return self+(-x)

    def __rsub__(self, x):
        return (-self)+x

    def __mul__(self, x):
        x = x if isinstance(x, Field) else Field(x)
        return Field(self.a*x.a+m*self.b*x.b, self.a*x.b+self.b*x.a)

    __rmul__ = __mul__

    def __pow__(self, n):
        assert n >= 0
        return Field(1) if n == 0 else self*(self**(n-1))

    def inv(self):
        return Field(self.a, -self.b)*pow(self.a*self.a-m*self.b*self.b, -1, p)

    def __truediv__(self, x):
        return self*(x if isinstance(x, Field) else Field(x)).inv()


def ratios(case, r, t, h, B, C):
    assert r**3-6*r*r+36 == 0 and t*t == 12 and h*h == C
    d = [B+2*h, B-2*h, -(r+t)*(t-3)/(r-t), -(r-t)*(-t-3)/(r+t)]
    assert d[0]*d[1] == 36-C and d[2]*d[3] == -3
    assert d[2]+d[3] == 2*(2*r-9)
    allowed = []
    for perm in permutations(range(4)):
        scale = d[perm[0]]/d[0]
        if all(scale*x == d[perm[i]] for i, x in enumerate(d)):
            allowed.append(dict(perm=perm, scale=scale.pair()))
    assert len(allowed) == [4, 2, 2][case]
    if case == 2:
        assert d[0] == d[3] and len(set(x.pair() for x in d)) == 3
    return dict(d=[x.pair() for x in d], allowed=allowed)


def bigonal(case, r, t, B, C):
    j = Field(0, 1)
    a, b = -r+t, -r-t
    c, d = 2*r, r*r-12
    assert a+b == -c and a*b == d and b*b != C
    k = Field(2) if case == 0 else 2-j
    assert k*k == d/C and d != C
    s, u = a+B+C/a, b+B+C/b
    assert s != u and s != 0 and u != 0
    B1, C1 = (s+u)/2, (s-u)**2/16
    c1 = ((1+k*k)*(B1-B)+2*c)/(1+k)**2
    d1 = C1*((1-k)/(1+k))**2
    if case == 0:
        scale = Field(3)
        v, w = scale*a, scale*b
        assert (B1, C1, c1, d1) == (0, 2, 2, 3)
    else:
        scale = 2+3*j
        beta, gamma = 4*j, 3*j
        assert beta+gamma == -B and beta*gamma == C
        v, w = [scale*beta*(x-gamma)/(x-beta) for x in (a, b)]
        assert (B1, C1, c1, d1) == (3+j, 3+3*j, 4+2*j, 2)
    assert B1 == scale*B and C1 == scale*scale*C
    assert v+w == -c1 and v*w == d1
    assert all(x*x+B1*x+C1 != 0 for x in (v, w))
    return dict(kappa=k.pair(), scale=scale.pair(), a=a.pair(), b=b.pair(),
                rho=[s.pair(), u.pair()], target=[x.pair() for x in (B1, C1, c1, d1)],
                transformed_roots=[v.pair(), w.pair()])


def mul(f, g):
    h = [Field()]*(len(f)+len(g)-1)
    for i, x in enumerate(f):
        for j, y in enumerate(g):
            h[i+j] += x*y
    return h


def elliptic(r, t, B, C):
    assert r*r-57*r+226 == 0
    assert 70*r*r-160*r-649 == 0
    a, b = -r-t, -r+t
    L = Field(4, 115)
    H = [Field(18, 190), Field(97, 339), Field(1)]
    U = mul([C, B, Field(1)], mul([-b, Field(1)], [-b, Field(1)]))
    V = [Field()]+mul([-a, Field(1)], [-a, Field(1)])+[Field()]
    assert all(x-L*y == z for x, y, z in zip(U, V, mul(H, H)))
    assert a != b and a*b != 0 and all(x*x+B*x+C != 0 for x in (a, b))
    return dict(a=a.pair(), b=b.pair(), L=L.pair(), H=[x.pair() for x in H],
                square=[x.pair() for x in mul(H, H)])


def run(case):
    global p, m
    p, m = (5, 2) if case != 2 else (383, 5)
    assert pow(m, (p-1)//2, p) == p-1
    r, t, h = [(Field(2), Field(0, 1), Field(0, 2)),
               (Field(2, 1), Field(0, 1), Field(2)),
               (Field(220, 82), Field(65), Field(117, 95))][case]
    B, C = 3*r-6, 3*r*r-12*r
    out = dict(p=p, j_squared=m, r=r.pair(), t=t.pair(), h=h.pair(),
               determinants=ratios(case, r, t, h, B, C))
    if case < 2:
        out['bigonal'] = bigonal(case, r, t, B, C)
    else:
        out['elliptic'] = elliptic(r, t, B, C)
    return out


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Assertions required")
    output = dict(source_sha256=digest, integer=integral(), cases=[run(i) for i in range(3)])
    print(json.dumps(output, sort_keys=True, indent=2))
