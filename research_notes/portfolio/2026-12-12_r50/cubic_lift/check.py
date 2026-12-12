"""Finite algebra and exact integer checks. Python 3.10+, standard library."""
from collections import Counter
from functools import lru_cache
from hashlib import sha256
from itertools import product
from math import prod
from pathlib import Path
import json
import runpy


def require(condition, context):
    if not condition:
        raise ArithmeticError(context)


source = Path(__file__).resolve().parent.parent / "cubic_prime" / "check.py"
hash_value = sha256(source.read_bytes()).hexdigest()
require(hash_value == "5e864a0de8633f621cb0fb3070724efcf0ee523d1747aa8c7b60c98284c6abaa",
        "cubic_prime/check.py")
ring = runpy.run_path(str(source))
plus, times, many, norm, trace, bar, reps = (
    ring[key] for key in ("plus", "times", "many", "norm", "trace", "bar", "reps")
)
local = lru_cache(None)(ring["local"])
ONE = (1, 0)
ZETA = ring["UNITS"]
LAM = (1, 2)
ETA = (ONE,) + tuple(times((-3, 0), z) for z in ZETA)
CLASSES = tuple((1 + 3*a, 3*b) for a, b in product(range(3), repeat=2))
PRIMES = ring["PRIMES"]


def chi(p, k, j):
    # Exponent mod 3 for (omega^k lambda^j / p).
    a, b = (p[0]-1)//3, p[1]//3
    return (k*(2*a-b) - j*b) % 3


def supplementary():
    def prime(n):
        return n > 1 and all(n % t for t in range(2, int(n**0.5)+1))

    count = pairs = 0
    seen = set()
    for a, b in product(range(-15, 16), repeat=2):
        p = 1+3*a, 3*b
        if not (prime(norm(p)) or (b == 0 and prime(abs(p[0])) and abs(p[0]) % 3 == 2)):
            continue
        count += 1
        seen.add((a % 3, b % 3))
        for k, j in product(range(3), repeat=2):
            v = times(ZETA[k], many([LAM]*j))
            require(local(p, v) == chi(p, k, j), ("supplement", p, v))
            pairs += 1
    require(len(seen) == 9, "all nine residues")
    return dict(primes=count, residues=len(seen), character_values=pairs)


def crt():
    """Verify the modulus-9 complete transform by additive coefficient histograms."""
    d = times((9, 0), LAM)
    nd = norm(d)
    require(nd == 243, "N(9 lambda)")
    cases = pairs = zeros = 0
    moved = 0
    for p, q in product(PRIMES[:3], repeat=2):
        if p == q:
            continue
        c = times(p, q)
        nc = norm(c)
        dual = bar(times(d, c))
        rs = tuple(reps(c))
        gs = []
        for i, j in product(reps(p), reps(q)):
            a, b = local(p, i), local(q, j)
            if a is None or b is None:
                continue
            idx = nd*trace(times(plus(times(i, q), times(j, p)), bar(c)))
            gs.append((idx, b-a))
        for u in CLASSES:
            # c^{-1} = c^2 on primary classes modulo 9.
            C = times(u, times(c, c))
            data = []
            for r in rs:
                n = plus(u, times((9, 0), r))
                a, b = local(p, n), local(q, n)
                if a is not None and b is not None:
                    data.append((times(n, dual), b-a))
            for y in rs:
                hist = {}

                def record(i, j, sign):
                    i %= nd*nc
                    a, b = ZETA[j % 3]
                    hist[i] = plus(hist.get(i, (0, 0)), (sign*a, sign*b))

                for n, phase in data:
                    record(trace(times(y, n)), phase, 1)
                a, b = local(p, y), local(q, y)
                if a is None or b is None:
                    zeros += 1
                else:
                    shift = nc*trace(many((y, C, bar(d))))
                    delta = a - local(p, times(d, q)) - b + local(q, times(d, p))
                    require((delta-a+b-local(p, LAM)+local(q, LAM)) % 3 == 0,
                            ("denominator", p, q, y))
                    moved += int((delta-a+b) % 3 != 0)
                    for i, phase in gs:
                        record(i+shift, phase+delta, -1)
                require(all(z == (0, 0) for z in hist.values()), ("CRT", p, q, u, y))
                cases += 1
                pairs += nc
    return dict(transforms=cases, nonunit_frequencies=zeros,
                shifted_ramified_character=moved, residue_pairs=pairs)


def rank_one():
    """Represent 18 times both sides in 3^(-1/3), zeta_9, using zeta_9^6=-1-zeta_9^3."""
    cases = nonreal = 0
    totals = [[0]*4 for _ in range(4)]
    for h, p, q in product(CLASSES, repeat=3):
        H = many((h, p, p, q, q))

        def add(poly, degree, index, factor):
            if degree == 3:
                require(factor % 3 == 0, "integer scaling")
                degree = 0
                factor //= 3
            index %= 9
            if index < 6:
                poly[degree, index] += factor
            else:
                poly[degree, index-6] -= factor
                poly[degree, index-3] -= factor

        lhs, rhs = Counter(), Counter()
        for i, k, sign in product(range(3), range(3), (1, -1)):
            # r>=2 gives phase 1 and total ramified weight 1/6.
            for r, factor in ((0, 18), (1, 6), (2, 3)):
                u = many([H, ZETA[k]] + [LAM]*(i+3*r))
                idx = sign*u[1]+3*(chi(p, k, i+1)-chi(q, k, i+1))
                add(lhs, 1+i, idx, factor)
        for a, b in product(range(-1, 3), repeat=2):
            def coord(k, v):
                if k == -1:
                    return 0
                return ZETA[-k % 3][1] + 3*(chi(h, k, 2)+chi(v, k, 2))

            idx = coord(a, p)-coord(b, q)
            totals[a+1][b+1] += int(idx % 9 != 0)
            add(rhs, int(a >= 0) + int(b >= 0), idx, 18)
        require(lhs == rhs, ("rank one", h, p, q, lhs, rhs))
        cases += 1
        nonreal += int(any(rhs[d, j] for d in range(3) for j in (1, 2, 4, 5)))
    return dict(class_triples=cases, phase_terms=cases*54, outer_products=cases*16,
                nontrivial_ninth_root_components=nonreal, nonzero_exponent_counts=totals)


def missing_prime():
    # Formal terms x^(-k/3), k the integer degree.
    coeff = [Counter() for _ in range(3)]
    for i, e, j in product(range(3), range(2), range(3)):
        coeff[(i+e-j) % 3][i+4*e+2*j] += (-1)**(j+e)
    reduced = [{str(i): c for i, c in sorted(d.items()) if c} for d in coeff]
    require(reduced[2] == {}, ("missing prime", reduced))
    require(reduced[0] == {"0": 1, "3": -1, "6": 1, "9": -1}, reduced)
    require(reduced[1] == {"1": 1, "4": -1, "7": 1, "10": -1}, reduced)
    return dict(formal_terms=18, restrictions=reduced)


def column_reduction():
    """Check (16) and the two following divisor expansions, with actual cubic symbols."""
    ps = PRIMES[:3]
    pi = (19, 6)  # N pi=283.
    require(norm(pi) == 283, "test prime")
    nps = len(ps)
    all_bits = (1 << nps)-1

    def options():
        for f, m, l, d, t in product(range(2), range(2), range(2), range(2), range(3)):
            if m <= f and f+l <= 1 and f+d <= 1:
                yield f, m, l, d, t

    def submasks(m):
        return (k for k in range(m+1) if k & m == k)

    def mask(e):
        return sum(x << i for i, x in enumerate(e))

    def value(e):
        return many(ps[i] for i, h in enumerate(e) for _ in range(h))

    @lru_cache(None)
    def num(m):
        return many(p for i, p in enumerate(ps) if (m >> i) & 1)

    @lru_cache(None)
    def ch(m, z):
        components = [local(p, z) for i, p in enumerate(ps) if (m >> i) & 1]
        return None if None in components else sum(components) % 3

    @lru_cache(None)
    def gp(m):
        # G(prod primes) / prod G(prime) as exponent mod 3.
        return -sum(local(p, q) for i, p in enumerate(ps) for j, q in enumerate(ps)
                    if i < j and (m >> i) & (m >> j) & 1)

    @lru_cache(None)
    def phi(m):
        return prod(norm(p)-1 for i, p in enumerate(ps) if (m >> i) & 1)

    def phase(s, negative, positive, scale):
        if None in negative+positive:
            return (0, 0)
        a, b = ZETA[(s-sum(negative)+sum(positive)) % 3]
        return scale*a, scale*b

    checks = nonzero = terms = recovered_zeros = 0
    for rows in product(options(), repeat=2):
        f0, m0, l0, d0, t0 = zip(*rows)
        f, m, l, d = map(mask, (f0, m0, l0, d0))
        t = value(t0)
        fm = times(num(f), num(m))
        k = f | l
        u0 = tuple(f+l+t+d+2*(f+m) for f, m, l, d, t in rows) + (0,)
        U0 = value(u0)
        require(U0 == many([num(k), t, num(d), fm, fm]), "U0")
        q_bits = mask(tuple(int(j >= 3) for j in u0))
        for eta in ETA:
            pieta = times(pi, eta)
            constants = (ch(k, many([pieta, num(d)])), ch(l, t))
            pos = (ch(l, fm),)
            for b1 in submasks(all_bits ^ k):
                b = k | b1
                p = b ^ f
                # Scale all entries by N(p) to keep integer coefficients.
                lhs = phase(gp(b), (ch(b, pieta), ch(p, t), ch(b, num(d))),
                            (ch(p, fm),), phi(p))
                middle = phase(gp(k)+gp(b1),
                               constants+(ch(b1, times(pieta, U0)),), pos, phi(l)*phi(b1))
                require(lhs == middle, ("(16)", rows, eta, b, lhs, middle))
                rhs = (0, 0)
                nz = 0
                for d1 in submasks(b1):
                    if ch(d1, U0) is None:
                        continue
                    u = tuple((x+((d1 >> i) & 1)) % 3 for i, x in enumerate(u0))
                    U = value(u)
                    b2 = b1 ^ d1
                    for r in submasks(q_bits & b2):
                        if ch(r, U) is None:
                            continue
                        b3 = b2 ^ r
                        scale = phi(l)*norm(num(b2))*(-1)**(d1.bit_count()+r.bit_count())
                        factors = (ch(d1, times(pieta, U0)), ch(r, times(pieta, U)),
                                   ch(b3, many([pieta, U, num(r)])))
                        entry = phase(gp(k)+gp(d1)+gp(r)+gp(b3), constants+factors, pos, scale)
                        rhs = plus(rhs, entry)
                        terms += 1
                        nz += int(entry != (0, 0))
                require(rhs == lhs, ("divisors", rows, eta, b, lhs, rhs))
                checks += 1
                nonzero += int(lhs != (0, 0))
                recovered_zeros += int(lhs == (0, 0) and nz >= 2)
    require(recovered_zeros > 0, "cube correction untested")
    return dict(identities=checks, nonzero=nonzero, inclusion_exclusion_terms=terms,
                zeros_from_nonzero_terms=recovered_zeros)


def main():
    out = dict(source_sha256=hash_value, supplementary=supplementary(), crt=crt(),
               ramified=rank_one(), missing_prime=missing_prime(), columns=column_reduction())
    print(json.dumps(out, indent=2, sort_keys=True))


if __name__ == "__main__":
    main()
