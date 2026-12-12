"""Finite arithmetic, projections, and normalization checks for the mode sums."""
from fractions import Fraction as F
from pathlib import Path
import hashlib
import importlib.util
import json
from itertools import product
from math import exp, fsum, isqrt, pi, prod, sqrt
import cmath


def need(test, detail):
    if not test:
        raise ArithmeticError(detail)


path = Path(__file__).resolve().parent.parent / "cubic_prime" / "check.py"
sha = hashlib.sha256(path.read_bytes()).hexdigest()
need(sha == "5e864a0de8633f621cb0fb3070724efcf0ee523d1747aa8c7b60c98284c6abaa", "source")
spec = importlib.util.spec_from_file_location("ring", path)
ring = importlib.util.module_from_spec(spec)
spec.loader.exec_module(ring)
norm, many, times, bar = ring.norm, ring.many, ring.times, ring.bar
local, trace, reps = ring.local, ring.trace, ring.reps
ONE, LAM = (1, 0), (1, 2)
ZERO = (0, 0)
EPS = ring.UNITS
SIX = tuple((sign * u, sign * v) for u, v in EPS for sign in (1, -1))
ETA = (ONE,) + tuple(times((-3, 0), u) for u in EPS)


def lattice(n, primary=False):
    # a^2 - ab + b^2 >= 3/4 max(a^2,b^2)
    r = isqrt((4 * n) // 3)
    for a in range(-r, r + 1):
        for b in range(-r, r + 1):
            if primary and ((a - 1) % 3 or b % 3):
                continue
            z = a, b
            if 1 <= norm(z) <= n:
                yield z


def power(z, i):
    return many([z] * i)


def signs():
    count = exact = 0
    for i in range(3):
        for u in EPS:
            base = times(u, power(LAM, i))
            # The two signs add 2 or -1, the geometric tail adds 1.
            value = 2 if base[1] % 3 == 0 else -1
            need(value + 1 == 3 * int(base in ETA), ("branch", base))
            for t, j, r, sign in product(lattice(28, True), lattice(28, True), range(4), (1, -1)):
                h = many((base, t, power(j, 3), power(LAM, 3*r), (sign, 0)))
                phase = trace(times(h, bar(ring.THREE_LAMBDA))) % 27
                expected = 0 if r else (9 * sign * base[1]) % 27
                need(phase == expected, ("phase", base, t, j, r, sign))
                for p in ring.PRIMES:
                    hch = local(p, h)
                    x = local(p, times(base, t))
                    need(hch == (None if local(p, j) is None else x), ("cube", p, h))
                    exact += 1
                count += 1
    return dict(signed_classes=count, residue_tests=exact, surviving_twists=ETA)


def euler():
    # We divide by the unrestricted weight. The remaining exponents are integers.
    ps = ring.PRIMES + (bar(ring.PRIMES[-1]),)
    terms = tests = 0
    for m in product(range(3), repeat=len(ps)):
        target = prod((F(norm(p)**2 - 1, norm(p)**2) *
                       (F(norm(p), norm(p) + 1) if k else 1)) for p, k in zip(ps, m))
        u = many(power(p, k) for p, k in zip(ps, m))
        total = F(0)
        for bits in product(range(2), repeat=len(ps)):
            v = tuple((x - b) % 3 for x, b in zip(m, bits))
            d = many(p for p, b in zip(ps, bits) if b)
            preimage = many(power(p, k) for p, k in zip(ps, v))
            j = many(p for p, x, b in zip(ps, m, bits) if b and not x)
            need(times(d, preimage) == times(u, power(j, 3)), ("return", m, bits))
            scale = norm(d)**4 * norm(preimage)
            need(scale == norm(u) * (norm(d)*norm(j))**3, "normalization")
            total += F((-1)**sum(bits), norm(d)*norm(j))
            terms += 1
        need(total == target, ("Euler product", m))
        tests += 1
    return dict(ideal_vectors=tests, mobius_terms=terms)


def prime_rows(n):
    primes = []
    for z in sorted(lattice(n, True), key=lambda x: (norm(x), x)):
        if z != ONE and all(not ring.congruent(z, ZERO, p) for p in primes):
            primes.append(z)
    return primes


def leading():
    # Weights are cubed, with the common squarefree density divided out.
    cutoff = 144
    ps = prime_rows(cutoff)
    table = {}
    for t in lattice(cutoff, True):
        factors = [p for p in ps if ring.congruent(t, ZERO, p)]
        if any(ring.congruent(t, ZERO, power(p, 3)) for p in factors):
            continue
        for e in ETA:
            v = times(e, t)
            if norm(v) > cutoff:
                continue
            w = F(1, norm(v)) * prod(F(norm(p), norm(p)+1)**3 for p in factors)
            need(v not in table, ("duplicate", v))
            table[v] = w
    seq = sorted(table, key=lambda x: (-table[x], x))
    need(seq[:2] == [ONE, (-2, 0)] and set(seq[2:5]) == set(ETA[1:]), "order")
    need(table[seq[1]] == F(16, 125) and table[seq[2]] == F(1, 9), "first gaps")
    need(table[seq[11]] > F(1, cutoff), "tail")
    return dict(cutoff=cutoff, count=len(table),
                first_twelve=[dict(v=v, cube=str(table[v])) for v in seq[:12]])


def roots():
    ps = prime_rows(36)
    cases = nonzero = 0
    for p, u, a in product(ps, ps[:5], lattice(18, True)):
        primes = [v for v in ps if ring.congruent(a, ZERO, v)]
        # Only squarefree a are needed here, both sides vanish otherwise.
        if any(ring.congruent(a, ZERO, power(v, 2)) for v in primes):
            continue
        if len(set(primes + [u])) < 1 + len(primes):
            continue
        x = local(p, a)
        y = local(p, u)
        z = local(p, times(a, u))
        if x is None or y is None:
            need(z is None, "noncoprime")
        else:
            need((y - z + x) % 3 == 0, "projection twist")
            need(y == local(u, p), "reciprocity")
            nonzero += 1
        cases += 1
    return dict(projection_cases=cases, nonzero=nonzero)



def grouped_gram():
    # Equal radial weights in this exact finite identity. Distinct classes may
    # agree on the sample primes. We only test the grouping by formal characters.
    cutoff, y = 100, 127
    prime_list = prime_rows(2*y)
    rows = [p for p in prime_list if y <= norm(p) <= 2*y]
    base = [p for p in prime_list if norm(p) <= cutoff]
    columns = {}
    for t in lattice(cutoff, True):
        def exponent(p):
            return sum(ring.congruent(t, ZERO, power(p, m)) for m in (1,2,3))
        code = tuple(exponent(p) for p in base)
        if 3 in code:
            continue
        for i, e in enumerate(ETA):
            u = times(e, t)
            if norm(u) > cutoff:
                continue
            key = (0 if not i else 2, (i-1) % 3 if i else 0) + code
            need(key not in columns, "class duplicate")
            columns[key] = tuple(local(p, u) for p in rows)
    groups = {}
    counts = {}
    total = 0
    for x, y0 in product(columns, repeat=2):
        if x == y0:
            continue
        code = tuple((u-v) % 3 for u,v in zip(x,y0))
        sample = tuple((u-v) % 3 for u,v in zip(columns[x],columns[y0]))
        need(any(code), "nontrivial Kummer class")
        counts[code] = counts.get(code, 0) + 1
        need(groups.setdefault(code, sample) == sample, "equal class")
        total += norm((sample.count(0)-sample.count(2), sample.count(1)-sample.count(2)))
    grouped = 0
    for code, sample in groups.items():
        value = ZERO
        for k in sample:
            value = ring.plus(value, EPS[k])
        grouped += counts[code] * norm(value)
        conductor = prod(norm(p) for p,k in zip(base, code[2:]) if k)
        need(conductor <= cutoff**2, "conductor")
    need(total == grouped, "Gram off-diagonal square sum")
    return dict(B=y, T=cutoff, primes=len(rows), modes=len(columns), classes=len(groups),
                pairs=sum(counts.values()), maximum_multiplicity=max(counts.values()),
                off_diagonal_squared_sum=str(F(total, len(rows)**2)))

def numerical():
    # A Gaussian is used only to test the finite Poisson normalization.
    def add(xs):
        vals = list(xs)
        return complex(fsum(x.real for x in vals), fsum(x.imag for x in vals))

    def unit(t):
        return cmath.exp(2j * pi * (t % 1))

    def chi(p, z):
        value = local(p, z)
        return 0j if value is None else unit(value / 3)

    def gauss(p):
        n = norm(p)
        value = add(chi(p, u) * unit(trace(times(u, bar(p))) / n) for u in reps(p)) / sqrt(n)
        need(abs(abs(value) - 1) < 1e-12, ("Gauss", p))
        return value

    cases = left_count = right_count = 0
    for p, q, a in product(ring.PRIMES, ring.PRIMES, (13, 31, 61)):
        if p == q:
            continue
        n = norm(p) * norm(q)
        x = list(lattice(8 * a, True))
        h = list(lattice(8 * 27 * n // a))
        left = (gauss(p) * gauss(q).conjugate() *
                add(exp(-2*pi*norm(z)/a) * chi(p,z).conjugate() * chi(q,z) for z in x))
        right = (a / (9*sqrt(3*n)) *
                 add(exp(-2*pi*a*norm(z)/(27*n)) * unit((z[1] % 3)/3) *
                     chi(p,z) * chi(q,z).conjugate() for z in h))
        need(abs(left - right) < 1e-10, ("Poisson normalization", p, q, a, left, right))
        cases += 1
        left_count += len(x)
        right_count += len(h)
    return dict(ordered_gram_entries=cases, primary_terms=left_count, dual_terms=right_count,
                tolerance="1e-10", cutoff_norm_ratio=8)


if __name__ == "__main__":
    print(json.dumps(dict(source_sha256=sha, signs=signs(), euler=euler(), leading=leading(),
                          projection=roots(), gaussian=numerical(), gram=grouped_gram()), sort_keys=True, indent=2))
