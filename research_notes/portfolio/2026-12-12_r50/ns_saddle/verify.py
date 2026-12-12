"""Rational checks for both stationary points and the six full shifts."""
from fractions import Fraction as Q
from hashlib import sha256
from itertools import combinations, product
from math import isqrt
from pathlib import Path
import json


zero = (0, 0, 0)
ones = (1, 1, 1)
basis = tuple(tuple(int(i == j) for j in range(3)) for i in range(3))


def add(a, b):
    return tuple(x+y for x, y in zip(a, b))


def scale(t, a):
    return tuple(t*x for x in a)


def dot(a, b):
    return sum(x*y for x, y in zip(a, b))


def cross(a, b):
    return tuple(a[i-2]*b[i-1]-a[i-1]*b[i-2] for i in range(3))


def apply(m, v):
    return tuple(dot(row, v) for row in m)


def project(k, v):
    return add(v, scale(-Q(dot(k, v), dot(k, k)), k))


def det(m):
    return dot(m[0], cross(m[1], m[2]))


def expected(t):
    return ((0, -1, -1), (-1, 0, -1), (-1, -1, 0)) if t == 1 else \
        tuple(scale(Q(1, 3), row) for row in ((2, -1, 1), (-1, 2, 1), (1, 1, -4)))


def shifts(t):
    # sin(t_i), cos(t_i)/sqrt(2).
    s, c = (ones, zero) if t == 1 else ((Q(1, 3), Q(1, 3), -1),
                                         (Q(-2, 3), Q(2, 3), 0))
    assert all(a*a+2*b*b == 1 for a, b in zip(s, c))
    assert cross(ones, s) == scale(2, c)
    out = []
    for i, e in enumerate(basis):
        p = add(ones, scale(-1, e))
        k = cross(p, e)
        # c_p = sqrt(2)*re + i*im in the velocity b.
        re = add(scale(c[i]*Q(1, 2), e), scale(-s[i]*Q(1, 4), k))
        im = add(scale(s[i]*Q(1, 2), e), scale(c[i]*Q(1, 2), k))
        for sign in (-1, 1):
            w, v = scale(sign, p), scale(sign, im)
            assert dot(w, re) == dot(w, v) == 0
            assert cross(w, re) == v
            assert scale(-1, cross(w, v)) == scale(2, re)
            assert 2*dot(re, re)+dot(v, v) == Q(1, 2)
            out.append((w, re, v))
    for j in (1, 2):
        assert all(sum(row[j][i] for row in out) == 0 for i in range(3))
    mat = tuple(tuple(-sum(v[i]*p[j] for p, _, v in out)
                      for j in range(3)) for i in range(3))
    assert mat == expected(t)
    for a in range(-2, 2):
        p = det([add(scale(a, e), scale(-1, row)) for e, row in zip(basis, mat)])
        if t == 1:
            assert p == (a-1)**2*(a+2)
        else:
            assert p == (a-1)*(a*a+a-Q(2, 3))
    return out, mat


def finite_differences(t):
    terms, mat = shifts(t)
    klist = [k for k in product(range(-1, 2), repeat=3) if k != zero]
    cases = 0
    # Arbitrary 1-jet by linearity: a constant basis vector times
    # a constant or coordinate affine scalar. The imaginary part of the limiting jet vanishes.
    for k, a, l in product(klist, basis, (zero,)+basis):
        z = dot(l, k) if l != zero else 1
        target = add(scale(-dot(l, apply(mat, k)), a), scale(z, apply(mat, a)))
        for n in (2, 5):
            real, imag, remainder, imag_remainder = zero, zero, zero, zero
            for p, re, im in terms:
                dz = -Q(dot(l, p), n)
                for i, (c, sign) in enumerate(((im, -1), (re, 1))):
                    v = scale(sign*(z+dz), add(scale(n*dot(k, c), a),
                                                 scale(dot(p, a), c)))
                    err = scale(sign*dz*dot(p, a), c)
                    if i == 0:
                        real, remainder = add(real, v), add(remainder, err)
                    else:
                        imag, imag_remainder = add(imag, v), add(imag_remainder, err)
            assert add(target, remainder) == real
            assert imag == imag_remainder
            cases += 1
    return cases


def vorticity():
    jet_checks = energy = 0
    for k in product(range(-3, 4), repeat=3):
        if k == zero:
            continue
        kk = dot(k, k)
        z = [Q((sum(k)-w)**2, 2*kk) for w in k]
        s1 = Q(sum(a*b for a, b in combinations(k, 2)), kk)
        d1 = Q(sum((a*b)**2 for a, b in combinations(k, 2)), kk**2)
        val = sum(v*(1-v) for v in z)
        assert val == Q(1, 2)-d1+s1*s1/2 and val <= Q(2, 3)
        energy += 1
        for mat, h in product((expected(1), expected(2)), basis):
            assert add(apply(mat, cross(k, h)), add(cross(apply(mat, k), h),
                                                   cross(k, apply(mat, h)))) == zero
            assert scale(-Q(1, kk), cross(k, cross(k, h))) == project(k, h)
            jet_checks += 1
    return dict(cross_identities=jet_checks, energy_directions=energy)


def slopes():
    unit = 10**12
    disc = isqrt(11*unit*unit//3)
    assert 3*disc**2 < 11*unit*unit < 3*(disc+1)**2
    low = Q(disc-unit, 2*unit)
    high = Q(disc+1-unit, 2*unit)
    assert Q(45, 100) < low < high < Q(46, 100)
    rho = Q(1, 100)
    assert 2*rho+(Q(3, 2)+2*rho)*8*rho < Q(1, 2)
    assert rho/16+8*rho/100 < rho/4
    assert (1+rho)**2*(Q(1, 2)+1/(2*low))+1/(2*(1+low)) < 3
    for b in (low, high):
        gamma = 1+b
        d = (1-b)/2
        assert 3-gamma/2 == 2+d
        assert 1-gamma/2 == d
        assert d/4 > Q(678, 10000)
    a, b = (1-high)/8, (1-low)/8
    return dict(scale=unit, beta=[low*unit//1, -(-high*unit//1)],
                theta=[a*unit//1, -(-b*unit//1)])


def lattice_counts():
    # Explicitly rotated boxes inside a k_3 slab, to check orientation independence.
    frame = [scale(Q(1, 3), row) for row in ((1, 2, 2), (2, 1, -2), (-2, 2, -1))]
    assert det(frame) == 1
    assert all(dot(a, b) == (i == j)
               for i, a in enumerate(frame) for j, b in enumerate(frame))
    # Only cardinalities of oblique boxes enter this check.
    counts = []
    for width in (9, 13, 17):
        count = 0
        for i, j, k in product(range(-55, 56), repeat=3):
            x, y, z = i+2*j+2*k, 2*i+j-2*k, -2*i+2*j-k
            count += int(abs(x) <= 3*width and abs(y) <= 36 and 48 <= z < 96)
        assert (2*width-4)*(24-4)*(16-4) <= count <= (2*width+4)*(24+4)*(16+4)
        counts.append(count)
    return counts


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Assertions needed.")
    f = Path(__file__).resolve()
    base = f.parent.parent
    files = [f, base/"ns_feedback/README.md", base/"ns_feedback/global.md"]
    hashes = {str(p.relative_to(base)): sha256(p.read_bytes()).hexdigest()
              for p in files}
    result = dict(sha256=hashes, stationary_points=2,
                  affine_tests=sum(finite_differences(i) for i in (1, 2)),
                  vector_identities=vorticity(), intervals=slopes(),
                  rotated_boxes=lattice_counts())
    print(json.dumps(result, indent=2))
