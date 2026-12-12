"""P46 sign field, configuration invariants and one integral identity."""
import json
import sys
from itertools import combinations, permutations
from math import prod
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.dont_write_bytecode = True
sys.path.insert(0, str(HERE))
import p46 as p


def unpack(upper):
    matrix = [[None]*4 for _ in range(4)]
    assert len(upper) == 10
    it = iter(upper)
    for i in range(4):
        for j in range(i, 4):
            c = next(it)
            matrix[i][j] = matrix[j][i] = p.K(tuple(c[:3]), tuple(c[3:]))
    return matrix


def decode(x):
    assert 0 <= x < 343
    return p.K((x % 7, (x//7) % 7, x//49))


def sign_values(inverses, samples):
    result = []
    for row in samples:
        c, b, a, q = map(decode, row['point'])
        assert q == 1
        s = (c-b*p.R+a*p.R**2, b-2*a*p.R, q, a)
        factors = [p.evaluate(m, s) for m in inverses]
        assert factors[0]**343 == factors[1] and factors[2]**343 == factors[3]
        value = prod(factors)
        assert value and value**343 == value
        chi = 1 if value**171 == 1 else -1
        assert value**171 == chi
        sign = (-1)**row['parity'][1]
        assert sign == -chi
        result.append(dict(point=row['point'], product=value.low,
                           chi=chi, observed_sign=sign))
    return result


def matmul(a, b):
    return [[sum(a[i][k]*b[k][j] for k in range(4)) for j in range(4)]
            for i in range(4)]


def det(a):
    return sum((-1)**sum(z[i] > z[j] for i, j in combinations(range(4), 2))
               * prod(a[i][z[i]] for i in range(4)) for z in permutations(range(4)))


def e2(a):
    return sum(a[i][i]*a[j][j]-a[i][j]*a[j][i] for i, j in combinations(range(4), 2))


def edge_invariants(j, hs, inverses):
    r = p.R**(7**(j-1))
    c = p.fp(r)
    h = p.A*(c/5)**86
    b = 3*r-6
    d = [b+2*h, b-2*h] + [-(r+t)*(t-3)/(r-t) for t in (p.A, -p.A)]
    assert all(det(m)/(m[2][2]**4) == c*z/4 for m, z in zip(hs, d))
    values = []
    for i, k in combinations(range(4), 2):
        T = matmul(inverses[i], hs[k])
        U = matmul(inverses[k], hs[i])
        assert sum(T[z][z] for z in range(4)) == sum(U[z][z] for z in range(4)) == 0
        J = e2(T)**2/det(T)
        assert J == e2(U)**2/det(U) == 2+d[i]/d[k]+d[k]/d[i]
        values.append(J)
    total = sum(values)
    assert total == 8-25*(r-4)**2
    return dict(delta_index=j, J_01_02_03_12_13_23=[v.code() for v in values],
                total=total.low)


# Arithmetic in Z[r,t]/(r^3 - 6 r^2 + 36, t^2 - 12).
class Cubic:
    def __init__(self, a, b=0, c=0):
        self.v = (a, b, c)

    def __mul__(self, y):
        a, b, c = self.v
        d, e, f = (y if isinstance(y, Cubic) else Cubic(y)).v
        m3 = b*f+c*e+6*c*f
        return Cubic(a*d-36*m3, a*e+b*d-36*c*f, a*f+b*e+c*d+6*m3)

    __rmul__ = __mul__

    def __add__(self, y):
        y = y if isinstance(y, Cubic) else Cubic(y)
        return Cubic(*(u+v for u, v in zip(self.v, y.v)))

    __radd__ = __add__


class Ring:
    def __init__(self, c, d=0):
        self.c = c if isinstance(c, Cubic) else Cubic(c)
        self.d = d if isinstance(d, Cubic) else Cubic(d)

    def pair(self):
        return self.c.v, self.d.v

    def __mul__(self, y):
        y = y if isinstance(y, Ring) else Ring(y)
        return Ring(self.c*y.c+12*self.d*y.d, self.c*y.d+self.d*y.c)

    __rmul__ = __mul__

    def __add__(self, y):
        y = y if isinstance(y, Ring) else Ring(y)
        return Ring(self.c+y.c, self.d+y.d)

    __radd__ = __add__

    def __neg__(self):
        return (-1)*self

    def __sub__(self, y):
        return self+(-y)

    def __rsub__(self, y):
        return (-self)+y


def integral_check():
    r = Ring(Cubic(0, 1))
    t = Ring(0, 1)
    C, D, B = 3*r*r-12*r, r*r-12, 3*r-6
    # The two sides of the mixed trace identity after multiplying by 2(r-t)^2.
    den = (r-t)*(r-t)
    columns = [([r*t, -r-t, 0, 1], -den), ([-t, 1, 0, 0], C*D),
               ([r, -1, 0, 0], 24*t*(t-3)), ([0, 0, 1, 0], 2*t*den)]
    L = [[sum(u[i]*u[j]*w for u, w in columns) for j in range(4)] for i in range(4)]
    # Degree at most three in b. Four integer values suffice in this torsion-free ring.
    for b in range(4):
        H = [[-72, 0, 0, b], [0, 12-2*b, 0, -1], [0, 0, 2, 0], [b, -1, 0, 0]]
        yz = Ring(0)
        for z in permutations(range(4)):
            sign = (-1)**sum(z[i] > z[j] for i, j in combinations(range(4), 2))
            for i in range(4):
                yz += sign*L[i][z[i]]*prod(H[j][z[j]] for j in range(4) if i != j)
        expected = 4*den*((b-r)*(b-r)-C)*(t*(b-r)-r*r+6*r-6)
        assert yz.pair() == expected.pair()
    N = 2*(2*r-9)
    assert (D*N).pair() == (6*(r*r-8*r+12)).pair()
    assert (2*B+N).pair() == (10*(r-3)).pair()
    assert (36*B-6*N*(36-C)).pair() == (5*(r-6)*(r-6)*(36-C)).pair()
    assert ((r-3)*(r-6)*(r-6)).pair() == (-9*(r-4)*(r-4)).pair()
    return dict(mixed_trace_integer_b=list(range(4)), reduced_total='8-25*(r-4)^2')


def run():
    output = dict(integral_identities=integral_check(), quotients=[])
    data = json.loads((HERE/'p46.json').read_text())
    assert len(data['two_torsion']) == 3
    for j, row in enumerate(data['two_torsion'], start=1):
        assert j == row['delta_index']
        hs = list(map(unpack, row['hessians_01_prym_23_ramification']))
        inverses = list(map(p.mat_inverse, hs))
        output['quotients'].append(edge_invariants(j, hs, inverses))
        if j == 1:
            samples = json.loads((HERE/'gauss.json').read_text())['witnesses']
            assert len(samples) == 4
            output['sign_field_samples'] = sign_values(inverses, samples)
    assert len({x['total'] for x in output['quotients']}) == 3
    return output


if __name__ == '__main__':
    if not __debug__:
        raise SystemExit('Assertions must be enabled')
    print(json.dumps(run(), indent=2, sort_keys=True))
