"""Finite algebra for the double-squarefree cubic matrix. Python 3.10+."""
from collections import Counter, defaultdict
from fractions import Fraction as F
from functools import lru_cache
from itertools import product
from pathlib import Path
from math import isqrt, prod
import hashlib
import importlib.util
import json


def need(ok, detail):
    if not ok:
        raise ArithmeticError(detail)


path = Path(__file__).resolve().parent.parent / "cubic_prime" / "check.py"
sha = hashlib.sha256(path.read_bytes()).hexdigest()
need(sha == "5e864a0de8633f621cb0fb3070724efcf0ee523d1747aa8c7b60c98284c6abaa", "source hash")
spec = importlib.util.spec_from_file_location("cubic", path)
ring = importlib.util.module_from_spec(spec)
spec.loader.exec_module(ring)
local = lru_cache(None)(ring.local)
ONE = (1, 0)
ETA = (ONE,) + tuple(ring.times((-3, 0), z) for z in ring.UNITS)
PS = ring.PRIMES


def configurations():
    for f, m, l, d, t in product(range(2), range(2), range(2), range(2), range(3)):
        if m <= f and f + l <= 1 and f + d <= 1:
            yield f, m, l, d, t


def permitted(row, i):
    f, m, l, d, t = row
    return f + l <= i and not (i > f and (d or t))


def effective(row):
    f, m, l, d, t = row
    return (t + d - f - m) % 3


def local_table():
    # Laurent polynomials, key k means (N rho)^(k/3).
    records = defaultdict(Counter)
    for row in configurations():
        f, m, l, d, t = row
        for i, j in product(range(2), repeat=2):
            if not permitted(row, i) or not permitted(row, j):
                continue
            h = f - 2*m - 4*d - t
            sign = (-1)**(m+l+d)
            for a in product((0, 1), repeat=(i+j-2*f)):
                records[effective(row), i, j][h - 3*sum(a)] += sign*(-1)**sum(a)
    reduced = {''.join(map(str, k)): {str(j): c for j, c in row.items() if c}
               for k, row in records.items() if any(row.values())}
    expected = {
        "000": {"0": 1, "-6": -1},
        "001": {"0": 1, "-3": -1},
        "010": {"0": 1, "-3": -1},
        "011": {"0": 1, "-3": -1},
        "100": {"-1": 1, "-4": -1},
        "200": {"-2": 1, "-5": -1},
        "211": {"1": 1, "-2": -1},
    }
    need(reduced == expected, ("local blocks", reduced))
    return reduced


def actual_symbol(primes, value):
    residue = 0
    for p in primes:
        c = local(p, value)
        if c is None:
            return None
        residue += c
    return residue % 3


def phase_tests():
    # Two numerators at the same complete coefficient and the same outside primes.
    # Compute the original characters directly on n and n/f by local residues.
    support = PS[:2]
    variants = list(product((0,1), repeat=len(PS)))
    nums = {v: tuple(p for p, i in zip(PS,v) if i) for v in variants}
    seen = zeros = paired = 0
    for config in product(configurations(), repeat=len(support)):
        f, m, l, d, t = zip(*config)
        z = tuple(map(effective, config))
        def make(code):
            return ring.many(p for p,i in zip(support, code) for _ in range(i))
        fm = ring.times(make(f), make(m))
        dd = make(d)
        for eta in ETA:
            v = ring.times(eta, make(t))
            twist = ring.times(eta, make(z))
            offsets = []
            for x in variants:
                if not all(xi >= fi+li for xi, fi, li in zip(x,f,l)):
                    continue
                n = nums[x]
                p = tuple(a for a in n if a not in nums[f + (0,0)])
                left = (actual_symbol(p, v), actual_symbol(p, fm), actual_symbol(n, dd))
                ok = all(permitted(c, xi) for c, xi in zip(config, x))
                need((None not in left) == ok, ("zero test", x, config))
                seen += 1
                if not ok:
                    zeros += 1
                    continue
                nz = tuple(a for a in n if not any(a == b and e for b,e in zip(support,z)))
                right = actual_symbol(nz, twist)
                need(right is not None, ("effective", config, x))
                offsets.append((left[0] - left[1] + left[2] - right) % 3)
            need(len(set(offsets)) <= 1, (config, eta, offsets))
            paired += len(offsets)**2
    return dict(attempted=seen, zeros=zeros, ordered_surviving_pairs=paired)


def tilt():
    # Compare all f,m,l allocations against the product compensation.
    # The prime norms are sixth powers, so the tilted coefficients are rational.
    primes = (2**6, 3**6, 4**6, 5**6, 6**6, 7**6)
    z = [F(1,i) for i in range(2,8)]
    g = [1/(1-t-t**2-t**5) for t in z]
    rows = [(0,0,0), (1,0,0), (1,1,0), (0,0,1)]
    result = F(0)
    for choices in product(rows, repeat=len(primes)):
        result += prod((z[i]**(f+4*m+2*l) / g[i]**(1-f-l))
                       for i,(f,m,l) in enumerate(choices))
    need(result == 1, "tilt")
    return dict(allocations=len(rows)**len(primes), normalized_total=str(result))


def interval_tests():
    # Strict bounds by integer square roots, no floating estimates of the infinite product.
    scale = 10**12
    lo, hi = F(1), F(1)
    checked = 0
    for n in range(2, 601):
        if n % 3 == 0 or any(n % k == 0 for k in range(2, isqrt(n)+1)):
            continue
        x = n if n % 3 == 1 else n*n
        if x > 600:
            continue
        reps = 2 if x == n else 1
        root = isqrt((x*x+4*x)*scale**2)
        qlo = (x+2+F(root,scale))/2
        qhi = qlo + F(1,2*scale)
        factor = F(x-1, x*(x+1))
        need(qlo > x+1 and qhi < x+2, "q range")
        need(F(x*x,1) / qlo**3 < F(1,9), "ramified gap")
        need(0 < factor*qlo <= factor*qhi < 1, "positive factors")
        lo *= (factor*qlo)**reps
        hi *= (factor*qhi)**reps
        checked += reps
    return dict(norm_limit=600, ideals=checked, scale=scale,
                product_floor=lo.numerator*scale//lo.denominator,
                product_ceil=-((-hi.numerator*scale)//hi.denominator))



def gaussian():
    """Test the full cofactor Poisson identity with the actual normalized Gauss sums."""
    import cmath
    from math import fsum, pi, exp, sqrt

    def unit(t):
        return cmath.exp(2j*pi*(t % 1))

    def add(values):
        values = list(values)
        return complex(fsum(x.real for x in values), fsum(x.imag for x in values))

    def points(n, primary):
        r = isqrt((4*n)//3)
        for a in range(-r, r+1):
            for b in range(-r, r+1):
                if primary and ((a-1) % 3 or b % 3):
                    continue
                if 1 <= ring.norm((a,b)) <= n:
                    yield (a,b)

    def chi(ps, x):
        c = actual_symbol(ps,x)
        return 0j if c is None else unit(c/3)

    def gauss(ps):
        z = ring.many(ps)
        n = ring.norm(z)
        value = add(chi(ps,y)*unit(ring.trace(ring.times(y, ring.bar(z)))/n)
                    for y in ring.reps(z)) / sqrt(n)
        need(abs(abs(value)-1) < 1e-12, ("Gauss", ps))
        return value

    cases = original = dual = count = 0
    for f0, p0, q0 in (((0,),(1,),(2,)), ((1,),(0,),(3,)), ((0,1),(2,),(3,)),
                       ((3,),(1,2),(0,)), ((0,2),(),(1,3))):
        f,p,q = (tuple(PS[i] for i in row) for row in (f0,p0,q0))
        F = ring.many(f)
        b,c = f+p,f+q
        h = gauss(b)*gauss(c).conjugate()
        n = ring.norm(ring.many(p+q))
        for a in (307, 601):
            X = list(points(8*a, True))
            original += len(X)
            lhs = h * add(exp(-2*pi*ring.norm(x)/a)*chi(b,x).conjugate()*chi(c,x) for x in X)
            rhs = 0j
            for mask in product((0,1), repeat=len(f)):
                m = ring.many(v for v,i in zip(f,mask) if i)
                K = ring.times(F,m)
                M = ring.norm(m)
                Ys = list(points(8*27*n*M//a, False))
                dual += len(Ys)
                phase = chi(p,K).conjugate() * chi(q,K)
                rhs += ((-1)**sum(mask)*a/(9*M*sqrt(3*n))*phase *
                        add(unit((y[1] % 3)/3)*exp(-2*pi*ring.norm(y)*a/(27*n*M)) *
                            chi(p,y)*chi(q,y).conjugate() for y in Ys))
                count += 1
            need(abs(lhs-rhs) < 1e-10, ("Poisson", b,c,a,lhs,rhs))
            cases += 1
            local.cache_clear()
    return dict(pairs=cases, cofactor_terms=count, original_terms=original, dual_terms=dual,
                tolerance="1e-10", norm_cutoff=8)

if __name__ == "__main__":
    print(json.dumps(dict(source=sha, blocks=local_table(), phases=phase_tests(),
                          compensation=tilt(), finite_product=interval_tests(), gaussian=gaussian()),
                     sort_keys=True, indent=2))
