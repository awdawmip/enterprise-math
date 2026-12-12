"""Exact finite identities used by the sixfold degree note. Python 3.10+."""
import hashlib
import json
from itertools import product
from math import comb
from pathlib import Path


def add(x, y):
    return x[0] + y[0], x[1] + y[1]


def mul(x, y):
    a, b = x
    c, d = y
    return a * c - b * d, a * d + b * c


def scale(x, n):
    return n * x[0], n * x[1]


def conjugate(x):
    return x[0], -x[1]


def power(x, n):
    out = (1, 0)
    for _ in range(n):
        out = mul(out, x)
    return out


def product_ring():
    # Coordinates 1,d,j,p,dj. Last coefficient is mod two.
    def times(u, v):
        a, b, c, e, f = u
        x, y, z, r, s = v
        return (a * x, a * y + b * x, a * z + c * x,
                a * r + e * x - 2 * (b * y + c * z),
                (a * s + f * x + b * z + c * y) % 2)

    def line(a, b):
        ans = (1, 0, 0, 0, 0)
        for _ in range(abs(a)):
            ans = times(ans, (1, -1 if a > 0 else 1, 0, -1, 0))
        for _ in range(abs(b)):
            ans = times(ans, (1, 0, -1 if b > 0 else 1, -1, 0))
        return ans

    for a, b in product(range(-6, 7), repeat=2):
        assert line(a, b) == (1, -a, -b, -a*a - b*b, (a*b) % 2)
    assert line(3, 4) == (1, -3, -4, -25, 0)
    assert line(-4, 3) == (1, 4, -3, -25, 0)
    return {"line_exponent_pairs": 169, "pullback_d_j_rows": [[3, 4], [-4, 3]]}


# Exterior algebra over Gaussian integers, bit masks ordered by elliptic
# coordinate x1,x2,x3,y1,y2,y3, then real and imaginary parts.
ONE = {0: (1, 0)}


def plus(*forms):
    out = {}
    for form in forms:
        for k, v in form.items():
            out[k] = add(out.get(k, (0, 0)), v)
    return {k: v for k, v in out.items() if v != (0, 0)}


def scalar(form, a, b=0):
    return plus({k: mul(v, (a, b)) for k, v in form.items()})


def wedge(*forms):
    out = ONE
    for form in forms:
        tmp = {}
        for left, a in out.items():
            for right, b in form.items():
                if left & right:
                    continue
                parity, mask = 0, right
                while mask:
                    bit = mask & -mask
                    parity ^= (left // bit).bit_count() % 2
                    mask ^= bit
                v = scale(mul(a, b), (-1)**parity)
                tmp[left | right] = add(tmp.get(left | right, (0, 0)), v)
        out = plus(tmp)
    return out


def unit(k):
    return {1 << k: (1, 0)}


def pullback(form):
    basis = []
    for ell in range(6):
        x, y = unit(2*ell), unit(2*ell+1)
        s = 1 if ell < 3 else -1
        basis.extend([plus(scalar(x, 2), scalar(y, -s)),
                      plus(scalar(x, s), scalar(y, 2))])
    return plus(*(scalar(wedge(*(x for k, x in enumerate(basis)
                                if mask >> k & 1)), *v)
                  for mask, v in form.items()))


def integrate(form):
    assert set(form) <= {4095}
    return form.get(4095, (0, 0))


def pairing(form, i, j):
    x = wedge(*(plus(unit(2*k), scalar(unit(2*k+1), 0, 1))
                for k in range(i, i+3)))
    y = wedge(*(plus(unit(2*k), scalar(unit(2*k+1), 0, -1))
                for k in range(j, j+3)))
    a, b = integrate(scalar(wedge(form, x, y), 0, 1))
    assert a % 8 == b % 8 == 0
    return a // 8, b // 8


def lattice():
    total = ONE
    for k in range(3):
        a, b, r, s = [unit(x) for x in (2*k, 2*k+1, 2*k+6, 2*k+7)]
        axes = plus(wedge(a, b), wedge(r, s))
        d = plus(wedge(plus(r, scalar(a, -1)), plus(s, scalar(b, -1))),
                 scalar(axes, -1))
        j = plus(wedge(plus(r, b), plus(s, scalar(a, -1))), scalar(axes, -1))
        assert d == plus(scalar(wedge(a, s), -1), wedge(b, r))
        assert j == plus(wedge(a, r), wedge(b, s))
        assert pullback(d) == plus(scalar(d, 3), scalar(j, 4))
        assert pullback(j) == plus(scalar(d, -4), scalar(j, 3))
        total = wedge(total, plus(d, scalar(j, 0, 1)))
    D, S = [plus({k: (v[i], 0) for k, v in total.items()}) for i in range(2)]
    assert pullback(D) == plus(scalar(D, -117), scalar(S, 44))
    assert pullback(S) == plus(scalar(D, -44), scalar(S, -117))
    theta = plus(*(scalar(wedge(unit(2*k), unit(2*k+1)), 3 if k == 5 else 1)
                   for k in range(6)))
    theta3 = wedge(theta, theta, theta)
    assert all(x % 6 == 0 and y == 0 for x, y in theta3.values())
    h = {k: (x//6, 0) for k, (x, _) in theta3.items()}
    forms = [h, D, S]
    assert [len(x) for x in forms] == [20, 32, 32]
    assert len(set().union(*forms)) == 84
    assert all(any(abs(x) == 1 and y == 0 for x, y in f.values()) for f in forms)
    assert all(abs(x) == 1 and y == 0 for f in [D, S] for x, y in f.values())
    gram = [[integrate(wedge(a, b)) for b in forms] for a in forms]
    assert all(y == 0 for row in gram for x, y in row)
    gram = [[x for x, y in row] for row in gram]
    assert gram == [[60, 0, 0], [0, -32, 0], [0, 0, -32]]
    mats = [[[pairing(f, i, j) for j in (0, 3)] for i in (0, 3)] for f in forms]
    assert mats[0] == [[(3, 0), (0, 0)], [(0, 0), (1, 0)]]
    for f in mats[1:]:
        assert f[0][0] == f[1][1] == (0, 0)
        assert mul(f[0][1], f[1][0]) == (16, 0)
    assert mul(mats[1][0][1], conjugate(mats[2][0][1]))[0] == 0
    possible = {}
    for a in range(1, 7):
        possible[a] = sorted({b*b+c*c for b, c in product(range(a+1), repeat=2)
                              if 0 < 16*(b*b+c*c) < 3*a*a})
    assert possible[1] == possible[2] == [] and possible[3] == [1]
    assert possible[4] == [1, 2]
    return {"support_sizes": [len(f) for f in forms], "intersection": gram,
            "hermitian_matrices_as_gaussian_pairs": mats,
            "squared_norms_before_triple_cover_exclusion": possible}


def polynomials():
    alpha, beta = (2, 1), (2, -1)
    lam = power(alpha, 6)
    assert lam == (-117, 44)
    assert mul(lam, conjugate(lam)) == (15625, 0)
    eig = {(u, v): mul(power(alpha, u), power(beta, v))
           for u, v in product(range(7), repeat=2)}
    assert len(set(eig.values())) == 49
    pair = {(6, 0), (0, 6)}
    H = [(1, 0)]
    for ij, root in eig.items():
        if ij in pair:
            continue
        tmp = [(0, 0)] * (len(H)+1)
        for k, a in enumerate(H):
            tmp[k] = add(tmp[k], scale(mul(root, a), -1))
            tmp[k+1] = add(tmp[k+1], a)
        H = tmp
    assert len(H) == 48 and all(y == 0 for x, y in H)

    def value(z):
        v = (0, 0)
        for x in reversed(H):
            v = add(mul(v, z), x)
        return v

    assert {k for k, z in eig.items() if value(z) != (0, 0)} == pair
    total, selected = 0, 0
    for p, q in product(range(7), repeat=2):
        subtotal = 0
        for i, j in product(range(4), repeat=2):
            if not 0 <= p-i <= 3 or not 0 <= q-j <= 3:
                continue
            u, v = i+j, p+q-i-j
            count = comb(3, i)*comb(3, p-i)*comb(3, j)*comb(3, q-j)
            subtotal += count
            if (u, v) in pair:
                assert p == q == 3
                selected += count
        assert subtotal == comb(6, p)*comb(6, q)
        total += subtotal
    assert total == 4096 and selected == 2
    e = [sum(p-j+1 for p in range(j, 7)) for j in range(1, 7)]
    assert sum(e[::2]) == 34 and sum(e[1::2]) == 22
    x = power(value(lam), 34)
    y = power(value(add((-234, 0), scale(lam, -1))), 34)
    c, im = mul(x, y)
    assert c > 0 and im == 0
    return {"eigenvalues": len(eig), "H_degree": len(H)-1,
            "exterior_basis": total, "HH_powers": e,
            "HC_relative_powers": [sum(e[::2]), sum(e[1::2])],
            "uniform_multiplier_bits": c.bit_length(),
            "multiplier_bytes_big_endian_sha256": hashlib.sha256(
                c.to_bytes((c.bit_length()+7)//8, "big")).hexdigest()}


class Poly(dict):
    """Z[Z,u,s,v,eps]/(eps^2), with weight 2 for u and 0 for eps."""

    def __init__(self, items):
        if isinstance(items, int):
            items = {(0, 0, 0, 0, 0): items}
        super().__init__({k: a for k, a in items.items() if a and k[-1] < 2})

    def __add__(self, other):
        other = Poly(other)
        return Poly({k: self.get(k, 0) + other.get(k, 0) for k in self.keys() | other.keys()})

    __radd__ = __add__

    def __neg__(self):
        return Poly({k: -v for k, v in self.items()})

    def __sub__(self, other):
        return self + (-Poly(other))

    def __mul__(self, other):
        out = {}
        other = Poly(other)
        for k, a in self.items():
            for ell, b in other.items():
                idx = tuple(x+y for x, y in zip(k, ell))
                out[idx] = out.get(idx, 0) + a*b
        return Poly(out)

    __rmul__ = __mul__

    def __pow__(self, n):
        out = Poly(1)
        for _ in range(n):
            out *= self
        return out

    def dz(self):
        return Poly({(i-1, *r): i*c for (i, *r), c in self.items() if i})

    def weight(self):
        w = {i+2*j+k+l for i, j, k, l, eps in self}
        assert len(w) == 1
        return w.pop()

    def divide(self, modulus):
        d = max(k[0] for k in modulus)
        assert [(k, a) for k, a in modulus.items() if k[0] == d] == [((d, 0, 0, 0, 0), 1)]
        rem, quo = self, Poly(0)
        while rem:
            m = max(k[0] for k in rem)
            if m < d:
                break
            cut = Poly({(m-d, *r): c for (i, *r), c in rem.items() if i == m})
            rem = rem - cut * modulus
            quo = quo + cut
        assert modulus * quo + rem == self
        return quo, rem


def projection():
    z, u, s, v, eps = [Poly({tuple(int(k == j) for k in range(5)): 1}) for j in range(5)]
    # A quadratic sheet z=s+w, w^2=u, and a linear sheet z=v.
    # X=A+B*w on the first, X=C on the second, all over dual numbers.
    P = ((z-s)**2-u)*(z-v)
    A, B, C = 2*s-v+eps*v, 1+4*eps, s+2*v+eps*s

    def traces(a, b, c):
        return 2*(a*(z-s)+b*u)*(z-v)+c*((z-s)**2-u)

    R = traces(A, B, C)
    S = traces(A**3+3*A*B**2*u, 3*A**2*B+B**3*u, C**3)
    assert [P.weight(), R.weight(), S.weight()] == [3, 3, 5]
    Q, rem = (R**3-P.dz()**2*S).divide(P)
    assert Q.weight() == 6 and not rem and any(k[-1] == 1 for k in Q)
    b, c, d = -2*s-v, s**2-u+2*s*v, (u-s**2)*v
    assert P == z**3+b*z**2+c*z+d
    disc = b*b*c*c-4*c**3-4*b**3*d-27*d*d+18*b*c*d
    assert disc == 4*u*((v-s)**2-u)**2
    # Squaring instead of cubing fails at a triple ramification point.
    assert (3*z)**2 == (z**3-u).dz()*3
    # A cusp has discriminant order 3.
    cusp = z**2-u**3
    assert (2*u)**3-cusp.dz()**2*2 == -8*cusp
    return {"degrees_P_R_S_Q": [f.weight() for f in [P, R, S, Q]],
            "quotient_terms": len(Q), "nilpotent_quotient_terms": sum(k[-1] for k in Q),
            "discriminant_divisor_orders": [1, 2],
            "vanishing_remainder": True}


def sources():
    root = Path(__file__).resolve().parents[4]
    key = "HODGE_STAGE_H0M_WEIL_SIXFOLD_SEMIREGULARITY_OBSTRUCTION_CANCELLATION"
    origin = "RS-HODGE-H0M-WEIL-SIXFOLD-SEMIREGULARITY-OBSTRUCTION-CANCELLATION"
    files = [f"research_tasks/{key}_V2_20260831.md",
             f"research_task_records/{origin}/TP2-4D8C1A7E2B609F35C614.json",
             "research_notes/driver/2026-12-02_hodge_h0m_inert_minus_frozen_result_routing_audit.md"]
    files.extend("research_notes/portfolio/2026-12-12_r50/hodge/"+p+".md"
                 for p in ["nine", "cycles", "transverse"])
    return {p: hashlib.sha256((root / p).read_bytes()).hexdigest() for p in files}


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Run without -O. Assertions are required.")
    print(json.dumps({"product_ring": product_ring(), "lattice": lattice(),
                      "eigenvalue_checks": polynomials(), "projection": projection(),
                      "source_sha256": sources()}, indent=2, sort_keys=True))
