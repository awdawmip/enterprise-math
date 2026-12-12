"""Exact finite checks for mixed short-ball counts in the frozen cyclotomic model."""
from collections import Counter
from fractions import Fraction
from functools import lru_cache
from hashlib import sha1, sha256
from importlib.util import module_from_spec, spec_from_file_location
from itertools import combinations, product
from math import gcd, lcm
from pathlib import Path
import json

import sympy as sp

if not __debug__:
    raise RuntimeError("Run without -O.")

ROOT = Path(__file__).resolve().parents[4]
PINS = {
    "flags": ("experiments/x6_intermediate_flags_20260910/verify.py",
              "c41fdd1a468d8d7ee52c96c3a739dd59c78892ec"),
    "ideal": ("experiments/x6_cyclotomic_compatibility_20260910/verify.py",
              "0d4ea1d29281236c80ae8502de7d75a5d76c39e9"),
    "balls": ("research_notes/portable_direct/20261118_fair_queue_6b0fba/fiftyseventh/balls_check.py",
              "b18be1ad173233e1134b7671917fafe289832c31"),
}
LOCKS = {(2, 0): (1, 1, 1), (3, 0): (1, 2, 2, 2, 1, 0),
         (13, 0): (1, 2), (2, 1): (0, 1, 0)}


def frozen(name):
    path, blob = PINS[name]
    raw = (ROOT/path).read_bytes()
    assert sha1(b"blob "+str(len(raw)).encode()+b"\0"+raw).hexdigest() == blob
    spec = spec_from_file_location("upper_"+name, ROOT/path)
    mod = module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


flags, balls = frozen("flags"), frozen("balls")
assert (flags.PARENT_PATH, flags.PARENT_BLOB) == PINS["ideal"]
flags.configure(ROOT)
c = flags.c


def digest(data):
    return sha256(json.dumps(data, sort_keys=True, separators=(",", ":")).encode()).hexdigest()


@lru_cache(None)
def block(p, r):
    # Finite test completions use the first coordinate only outside the four locks.
    A, B, U, Q, _ = flags.block(p, r)
    f = c.residue_degree(p)
    assert f > 1 and p**(f-1) < 6**6  # All seeds good at every such depth.
    coeffs = LOCKS.get((p, r), (1,)+(0,)*(f-1))
    first = sp.Matrix([coeffs])*Q
    orbit = sp.Matrix.vstack(*(first*U**j for j in range(f))).applyfunc(lambda x: int(x) % p)
    assert c.mod_rank(orbit.tolist(), p) == f
    assert flags.hnf(A*flags.modular_kernel(orbit, p)) == B
    return A, orbit


@lru_cache(None)
def local(p, j):
    r, s = divmod(j, c.residue_degree(p))
    if s == 0:
        return c.ideal(p**j)
    A, lines = block(p, r)
    return flags.hnf(A*flags.modular_kernel(lines[:s, :], p))


@lru_cache(None)
def lattice(n):
    mat = sp.eye(6)
    for p, j in sp.factorint(n).items():
        mat = flags.intersect(mat, local(int(p), int(j)))
    assert mat.det() == n
    return mat


def congruences(base, test):
    change = test.inv()*base
    lines = []
    for row in change.tolist():
        den = lcm(*(int(x.q) for x in row))
        if den != 1:
            lines.append((den, tuple(int(den*x) % den for x in row)))
    return lines


def inside(z, lines):
    return all(balls.dot(z, a) % d == 0 for d, a in lines)


def locks():
    out, size = [], 1
    for (p, r), coeff in LOCKS.items():
        first = list(map(int, block(p, r)[1][0, :]))
        size *= balls.projective_size(p, len(coeff))
        out.append(dict(p=p, depth=r, coefficients=coeff, first_row_in_block=first))
    assert size == 249704
    assert [v["first_row_in_block"] for v in out[:3]] == [
        [1, 0, 0, 1, 1, 1], [1, 2, 2, 2, 1, 0], [6, 2, 1, 8, 1, 2]]
    return dict(locks=out, inverse_cylinder_probability=size)


def divisor_law():
    B = 10
    period = lcm(*range(1, B+1))

    def mask(bits):
        return sum(1 << j for j, flag in enumerate(bits) if flag)

    natural = Counter(mask(z % b == 0 for b in range(1, B+1)) for z in range(period))
    hnf_controls = []
    for d, D in ((1, 1), (2, 29), (16, 43), (39, 29), (416, 29*43)):
        initial = lattice(d*D)
        H = flags.hnf(initial.inv()*lattice(d*D*period))
        assert H.det() == period
        tests = [congruences(initial, lattice(d*D*b)) for b in range(1, B+1)]
        classes = product(*(range(int(H[j, j])) for j in range(6)))
        actual = Counter(mask(inside(z, t) for t in tests) for z in classes)
        assert actual == natural
        hnf_controls.append(dict(d=d, D=D, quotient_hnf=c.imat(H)))
    dyadic = sum(v for k, v in natural.items() if k >> (B//2))
    return dict(B=B, period=period, supports=dict(sorted(natural.items())),
                tests=hnf_controls, exact_interval_density=str(Fraction(dyadic, period)))


def scalar_check():
    count = 0
    for d in (1, 2, 6, 39, 78):
        for b in list(range(1, 11))+[2**11, 3**12, 7**12]:
            M = lattice(d*b)
            for g in (1, 2, 3, 4, 5, 6, 7, 11, 13, 15):
                preimage = flags.intersect(g*sp.eye(6), M)/g
                dp, bp = d//gcd(d, g), b//gcd(b, g**11)
                assert c.integral(lattice(dp*bp).inv()*preimage)
                count += 1
    # Blindly carrying the top partial layer down after division gives a false test.
    e = sp.eye(6)[:, 1]
    assert c.integral(lattice(3**7).inv()*(3*e)) and not c.integral(lattice(3).inv()*e)
    return dict(inclusions=count, naive_reduction_failure=dict(
        p=3, b=3**7, g=3, v=list(map(int, e)), high_coefficients=[1, 0, 0, 0, 0, 0],
        low_coefficients=LOCKS[3, 0]))


def norm_check():
    generators = {29: (0, 0, 0, 1, 1, 2), 43: (0, 0, 0, 0, 2, 1),
                  71: (0, 0, 1, 2, 0, 1)}
    roots, chosen, ctr = {}, {}, Counter()
    for p in generators:
        roots[p] = [t for t in range(2, p) if pow(t, 7, p) == 1]
        assert len(roots[p]) == 6
        chosen[p], = [t for t in roots[p] if
                      sum(v*pow(t, j, p) for j, v in enumerate(generators[p])) % p == 0]
    records = []
    for D in (29, 43, 71, 29*43):
        gen = sp.eye(6)
        for p, w in generators.items():
            if D % p == 0:
                gen = gen*c.norm_matrix(w)
        assert flags.hnf(gen) == lattice(D) and abs(gen.det()) == D
        gen_inv = gen.inv()
        for m in (2, 3, 6, 16, 39):
            ctr["strata"] += 1
            checks = congruences(sp.eye(6), lattice(D*m))
            for z in balls.ball(9):
                if not inside(z, checks):
                    continue
                v = gen_inv*sp.Matrix(z)
                assert c.integral(v)
                b = c.norm_matrix(v)
                h = abs(int(b.det()))
                M = c.norm_matrix(z)
                assert gen*b == M and h*D == abs(int(M.det()))
                L = flags.intersect(lattice(m), flags.hnf(b))
                assert int(L.det()) % lcm(m, h) == 0
                assert c.integral(L.inv()*sp.Matrix(z))
                assert c.integral(L.inv()*(m*h))
                ctr["vectors"] += 1
                ctr["common_factor"] += int(gcd(m, h) > 1)
                for p, rs in roots.items():
                    if p <= h:
                        continue
                    for t in rs:
                        if t != chosen[p]:
                            assert sum(x*pow(t, j, p) for j, x in enumerate(z)) % p
                            ctr["unused_local_checks"] += 1
                records.append([m, D, z, h, int(L.det())])
    assert ctr["common_factor"] and ctr["unused_local_checks"]
    return dict(counts=ctr, generators=generators, chosen_roots=chosen,
                reconstruction_digest=digest(records), examples=records[:3])


def window_candidates(d, B, bound, test):
    tests = [congruences(sp.eye(6), lattice(d*b)) for b in range(1, B+1)]
    rows = []
    for z in balls.ball(bound):
        Q = balls.dot(z, z)
        support = [b for b, check in enumerate(tests, 1) if test(Q, b) and inside(z, check)]
        if support:
            rows.append([z, Q, support])
    return rows


def primitive(z):
    g = gcd(*z)
    return tuple(x//g for x in z)


def actual_support():
    d, B, p, q, Xu = 78, 10, 17, 19, 32
    N = d*p*q
    X = 1 << (N.bit_length()-1)
    # Strict Q^3 < X*u*b for all b <= B. This is an auxiliary test of the theorem.
    assert 6**3 < Xu*B <= 7**3
    records = window_candidates(d, B, 6, lambda Q, b: Q**3 < Xu*b)
    vectors = sorted(set(primitive(z) for z, _, _ in records))
    assert len(vectors) == 9 and 6 < min(p, q)
    layers = {}
    intersections = {}
    rank_counts = {}
    size = 1 << len(vectors)
    for r in (p, q):
        excluded, trace = balls.good_complement(r)
        P = balls.projective_size(r)
        assert (P-len(excluded))*128 >= 123*P
        hits = Counter(sum(1 << j for j, v in enumerate(vectors) if balls.dot(v, h) % r == 0)
                       for h in excluded)
        rows, ranks = [], Counter()
        for mask in range(size):
            span = [v for j, v in enumerate(vectors) if mask >> j & 1]
            rank = c.mod_rank(span, r)
            if mask.bit_count() <= 2:
                assert rank == mask.bit_count()
            ranks[rank] += 1
            raw = balls.projective_size(r, 6-rank)
            veto = sum(w for t, w in hits.items() if t & mask == mask)
            rows.append(raw-veto)
        assert rows[0] == P-len(excluded)
        for i, j in combinations(range(len(vectors)), 2):
            a, b = 1 << i, 1 << j
            assert 0 <= rows[a+b] < min(rows[a], rows[b])
        intersections[r] = rows
        rank_counts[r] = ranks
        norm = Fraction(r**4*len(excluded), P*rows[0])
        assert sum((Fraction(rows[1 << j], rows[0])-Fraction(balls.projective_size(r, 5), P))**2
                   for j in range(len(vectors))) <= norm
        layers[r] = dict(raw=P, good=rows[0], layers=trace, gram_squared_norm=str(norm),
                         projective_labels=[balls.tag(v, r) for v in vectors])
    # Möbius inversion on all subsets of the actual directions.
    total = intersections[p][0]*intersections[q][0]
    raw = [a*b for a, b in zip(intersections[p], intersections[q])]
    sums = Counter()
    for j, a in enumerate(raw):
        sums[j.bit_count()] += a
    mass = raw.copy()
    for bit in range(len(vectors)):
        for j in range(size):
            if not (j >> bit & 1):
                mass[j] -= mass[j+(1 << bit)]
    assert min(mass) >= 0 and sum(mass) == total
    hist = Counter()
    for j, v in enumerate(mass):
        hist[j.bit_count()] += v
    assert sums[1] == sum(i*v for i, v in hist.items())
    assert 2*sums[2] == sum(i*(i-1)*v for i, v in hist.items())
    assert sum((-1)**(i+1)*v for i, v in sums.items() if i) == total-hist[0]
    assert sums[1]-sums[2] <= total-hist[0] <= sums[1]
    assert sums[1]**2 <= (total-hist[0])*(sums[1]+2*sums[2])
    return dict(N=N, X=X, B=B, u=str(Fraction(Xu, X)), d=d, candidate_support=records,
                primitive_representatives=vectors, local=layers, ranks=rank_counts,
                table_size=total, histogram=hist, event_count=total-hist[0],
                first=str(Fraction(sums[1], total)), factorial_second_half=str(Fraction(sums[2], total)),
                exact_union=str(Fraction(total-hist[0], total)),
                intersection_digest=digest(raw), hits_digest=digest(mass))


def weighted_check():
    # Scan the complete nonzero projective input at one genuinely screened block.
    # int32 is exact here: the largest dot product is 6*16**2, counts below 17**6.
    import numpy as np
    p = 17
    bad = sorted(balls.good_complement(p)[0])
    vetoes = np.asarray(bad, dtype=np.int32).T
    full = balls.projective_size(p)
    retained = full-len(bad)
    a = balls.projective_size(p, 5)
    hist = Counter()
    for pivot in range(6):
        count = p**(5-pivot)
        for start in range(0, count, 4096):
            ids = np.arange(start, min(count, start+4096), dtype=np.int32)
            vectors = np.zeros((len(ids), 6), dtype=np.int32)
            vectors[:, pivot] = 1
            for col in range(pivot+1, 6):
                vectors[:, col] = ids % p
                ids //= p
            rejected = ((vectors@vetoes) % p == 0).sum(axis=1)
            hist.update((a-rejected).tolist())
    assert sum(hist.values()) == full and sum(r*t for r, t in hist.items()) == retained*a
    assert sum(t*(Fraction(r, retained)-Fraction(a, full))**2 for r, t in hist.items()) == (
        Fraction(p**4*len(bad), full*retained))
    # Include zero among the residues, with weight zero for the nonzero-jet event.
    mean = sum((p-1)*t*Fraction(p*r, retained) for r, t in hist.items())/p**6
    assert mean == 1-Fraction(1, p**5)
    q = 11
    f = c.residue_degree(q)
    assert f == 3 and q**(f-1) < 6**6
    normals = list(balls.projective(q, f))
    qhist = Counter(sum(balls.dot(h, v) % q == 0 for h in normals) if any(v) else 0
                    for v in product(range(q), repeat=f))
    combined = sum((p-1)*s*t*Fraction(p*i, retained)*Fraction(q*j, len(normals))
                   for i, s in hist.items() for j, t in qhist.items())/(p**6*q**f)
    assert combined == mean*(1-Fraction(1, q**(f-1)))
    return dict(p=p, points=full, through_good_normals=hist, g_mean=str(mean),
                q=q, q_residue_histogram=qhist, crt_product_mean=str(combined))


def original_scale():
    p, q, d, B = 1_000_037, 1_000_039, 6, 10
    assert all(sp.isprime(x) and x % 7 in (3, 5) for x in (p, q))
    N = d*p*q

    def test(Q, b):
        k = (b*N).bit_length()-1
        return (42*k*Q)**3 < b*N  # Original gamma = 1/2, strict squared length test.

    bound = 0
    while any(test(bound+1, b) for b in range(1, B+1)):
        bound += 1
    rows = window_candidates(d, B, bound, test)
    # The large-block incidences are not treated as samples of good seed choices.
    directions = {primitive(z) for z, Q, support in rows}
    assert bound < min(p, q)
    assert len({balls.tag(v, p) for v in directions}) == len(directions)
    assert len({balls.tag(v, q) for v in directions}) == len(directions)
    return dict(N=N, p=p, q=q, d=d, B=B, gamma="1/2", max_squared_length=bound,
                multiplier_incidence=sum(len(b) for _, _, b in rows),
                candidates=len(rows), directions=len(directions),
                support_counts=Counter(len(b) for _, _, b in rows),
                multiplicities=Counter(Counter(primitive(z) for z, _, _ in rows).values()),
                provenance_digest=digest(rows), examples=rows[:4])


def main():
    report = dict(pins=PINS, locked=locks(), divisors=divisor_law(), scalar=scalar_check(),
                  norms=norm_check(), actual=actual_support(), weights=weighted_check(),
                  original=original_scale())
    print(json.dumps(report, indent=2, sort_keys=True))


if __name__ == "__main__":
    main()
