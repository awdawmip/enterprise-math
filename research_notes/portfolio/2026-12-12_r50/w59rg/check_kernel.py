"""Rational polynomial checks. No phase, spectrum, root or physical state input."""
from fractions import Fraction as F
from itertools import product
import json

from t5_jacobi import constant_cube, jacobi_rows, witness


def moments(k, n, shift=None):
    m = [F(1)]
    if shift is None:
        for i in range(k, k+n):
            m.append(m[-1] * F(2*i*i, (i+1)*(2*i+1)))
    else:
        for i in range(n):
            t = k+i - F(shift, 6)
            m.append(m[-1]*t/(t+F(3, 2)))
    return m


def dot(a, b):
    return sum((x*y for x, y in zip(a, b, strict=True)), F())


def apply(m, vec):
    n = len(vec)
    return [dot(m[i:i+n], vec) for i in range(n)]


def solve(m, target):
    """Reference dense solve by elimination in the monomial basis."""
    n = len(target)
    H = [m[i:i+n] + [target[i]] for i in range(n)]
    for j in range(n):
        assert H[j][j] > 0
        for i in range(j+1, n):
            x = H[i][j]/H[j][j]
            H[i] = [v-x*u for v, u in zip(H[i], H[j])]
    v = [F()]*n
    for j in range(n-1, -1, -1):
        v[j] = (H[j][-1] - dot(H[j][:-1], v))/H[j][j]
    assert apply(m, v) == target
    return v


def epsilon(k, d):
    t, a = k-F(1, 3), F(1, 2)
    r = [F()] + [F(i)*(i+a)/(2*i+t+a-1) for i in range(1, d+3)]
    return (3*max(y-x for x, y in zip(r, r[1:])))**2


def fourth(d):
    a = F(1, 2)
    return d*(d+a)*((4*d+2*a)**2 + (d-1)*(d-1+a))/2025


def iterate(k, d, v, L, den, target, m, optimum, eps):
    """Check the rational refinements at sufficient concentration, for 1 to 4 steps."""
    base = [F(x, den) for x in v]
    # Columns of J are integer multiples of the Jacobi basis. A_i is the
    # reciprocal normalized squared norm of each column.
    rows = [(poly+[0]*(d-j), F(x, y)) for j, (poly, x, y)
            in enumerate(jacobi_rows(k, d))]
    w = base
    for it in range(1, 5):
        ratio = dot(w, apply(m, w)) / dot(w, target)**2 / optimum
        bound = 1/(1-(eps/(1-eps))**(2*it))
        assert 1 <= ratio <= bound
        raw = apply(m, w)
        mapped = [F()]*(d+1)
        for poly, inv_norm in rows:
            a = dot(poly, raw)*inv_norm
            mapped = [x+a*y for x, y in zip(mapped, poly)]
        assert L > 0 and dot(w, target) > 0
        w = [x+y-z for x, y, z in zip(base, w, mapped)]
    return 4


def check_one(k, d, z, iterative):
    m = moments(k, 2*d)
    a = 1/z
    target = [a**j for j in range(d+1)]
    sol = solve(m, target)
    opt = 1/dot(sol, target)
    mono = z**(2*d)*m[-1]
    assert (opt < mono) == (d > 0)
    for shift in (0, 2):
        v, den, val = witness(k, d, z, shift)
        coeff = [F(x, den) for x in v]
        jmom = moments(k, 2*d, shift)
        assert dot(coeff, target) == 1
        assert apply(jmom, coeff) == [x*val for x in target]
        if shift == 0:
            low = val * F(2*k, 2*k+1)
    actual = dot(coeff, apply(m, coeff))
    assert low <= opt <= actual
    assert (actual / low)**3 <= constant_cube(k, d)
    eps = epsilon(k, d)
    if eps < 1:
        assert actual/opt <= 1+eps**2/(4*(1-eps))
    extra = iterate(k, d, v, val, den, target, m, opt, eps) if iterative and eps < F(1, 2) else 0
    return actual/opt, extra


def norms():
    n = 0
    for k, shift in product((1, 2, 7, 100, 2**16), (0, 2)):
        t = k-F(shift, 6)
        m = moments(k, 26, shift)
        H = []
        for j, (q, u, v) in enumerate(jacobi_rows(k, 12, shift)):
            for i in range(j):
                assert dot(m[i:i+j+1], q) == 0
            assert dot(q, apply(m, q)) == F(v, u)
            H.append(F(v, u*q[-1]**2))
            if j:
                a = F(1, 2)
                assert H[j]/H[j-1] == (j*(j+a)*(j+t-1)*(j+t+a-1)/
                    ((2*j+t+a-1)**2*(2*j+t+a)*(2*j+t+a-2)))
            n += 1
    return n


def main():
    assert fourth(1) == F(1, 54)
    probes = (F(1), F(1, 2), F(2, 5), F(1, 4096), F(9999, 10000))
    finite = extra = 0
    worst = []
    for k, d, z in product((1, 2, 3, 8, 18, 65, 256, 4096), range(10), probes):
        ratio, steps = check_one(k, d, z, True)
        worst.append((ratio, k, d, z))
        finite += 1
        extra += steps
    large = []
    for d, k in product((1, 2, 4, 8), (2**10, 2**20)):
        row = []
        for z in (F(1, 2), F(1, 4), F(1, 4096)):
            ratio, _ = check_one(k, d, z, False)
            scaled = (ratio - 1)*k**4 / fourth(d)
            row.append(int(scaled * 10**8))
            if k == 2**20:
                assert abs(scaled - 1) < F(1, 1000)
        large.append(dict(d=d, k=k, scaled_ratio_floor_1e8=row))
    peak, k, d, z = max(worst)
    return dict(orthogonal_rows=norms(), finite=finite,
                iterative_comparisons=extra, extreme_comparisons=3*len(large),
                max_sample_loss=dict(k=k, d=d, z=str(z), floor_1e8=int(10**8*peak)),
                exterior_z_order=['1/2', '1/4', '1/4096'], leading_term=large)


if __name__ == '__main__':
    print(json.dumps(main(), indent=2, sort_keys=True))
