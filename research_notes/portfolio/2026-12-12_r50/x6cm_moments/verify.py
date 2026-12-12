"""Exact regressions for mixed multiplier support, local indices and overlap moments."""
from collections import Counter, defaultdict
from fractions import Fraction as F
from functools import lru_cache
from hashlib import sha256
from importlib.util import module_from_spec, spec_from_file_location
from itertools import combinations
from math import comb, gcd, isqrt, lcm, prod
from pathlib import Path
import json

import sympy as sp

if not __debug__:
    raise RuntimeError("Run without -O.")

SOURCE = Path(__file__).resolve().parents[1]/"x6cm_global"/"verify.py"
REF = SOURCE.with_name("verification.json")
assert sha256(SOURCE.read_bytes()).hexdigest() == "bcfabb47d51cdb982437c031adcc7c8c9f1400bede1d06a99a496c82b97c3fef"
assert sha256(REF.read_bytes()).hexdigest() == "3b47fa42361a2026a9ebb859f83d6eda9a080c47960daca9dac1f19c496f8860"
spec = spec_from_file_location("mixed", SOURCE)
base = module_from_spec(spec)
spec.loader.exec_module(base)
flags, balls, c = base.flags, base.balls, base.c


@lru_cache(None)
def inverse(n):
    return base.lattice(n).inv()


def order(n, z):
    """Smallest g with g*z in M(n)."""
    return lcm(*(int(x.q) for x in inverse(n)*sp.Matrix(z)))


def scale(z, g):
    return tuple(g*t for t in z)


def catalogue(d, B, Xu, p, q):
    maximum = 0
    while (maximum+1)**3 < Xu*B:
        maximum += 1
    assert maximum < min(p, q)
    rows = base.window_candidates(d, B, maximum, lambda Q, b: Q**3 < Xu*b)
    primitives = sorted({base.primitive(z) for z, _, _ in rows})
    restored = defaultdict(list)
    rays = []
    for z in primitives:
        v = scale(z, order(d, z))
        Q = balls.dot(v, v)
        entries = []
        for b in range(1, B+1):
            g = order(d*b, v)
            assert b % g == 0
            j = 1
            while (j*g)**6*Q**3 < Xu*b:
                restored[scale(v, j*g)].append(b)
                j += 1
            if j > 1:
                entries.append([b, g, j-1])
        assert entries
        rays.append(dict(generator=v, squared_length=Q, support=entries))
    assert dict(restored) == {z: support for z, _, support in rows}
    assert len(restored) == len(rows)
    return rows, rays


@lru_cache(None)
def forbidden(p):
    return balls.good_complement(p)[0]


def incidences(p, vectors):
    assert p % 7 in (3, 5)
    labels = [balls.tag(v, p) for v in vectors]
    assert len(set(labels)) == len(vectors)
    bad = forbidden(p)
    histogram = Counter(sum(1 << i for i, v in enumerate(labels) if balls.dot(v, seed) % p == 0)
                        for seed in bad)
    full = balls.projective_size(p)
    assert 128*(full-len(bad)) >= 123*full
    rows = []
    for mask in range(1 << len(labels)):
        rank = c.mod_rank([z for i, z in enumerate(labels) if (mask >> i) & 1], p)
        assert mask.bit_count() > 2 or rank == mask.bit_count()
        raw = balls.projective_size(p, 6-rank)
        excluded = sum(m for t, m in histogram.items() if t & mask == mask)
        rows.append(raw-excluded)
    assert min(rows) >= 0 and rows[0] == full-len(bad)
    for i, j in combinations(range(len(labels)), 2):
        a, b = 1 << i, 1 << j
        assert rows[a+b] < min(rows[a], rows[b])
    return rows, dict(p=p, labels=labels, full=full, good=rows[0], joint_hash=base.digest(rows))


def mobius(values, size):
    out = values.copy()
    for i in range(size):
        for t in range(1 << size):
            if not t >> i & 1:
                out[t] -= out[t+(1 << i)]
    assert min(out) >= 0 and sum(out) == values[0]
    return out


def overlap_rows(rays, hits, B):
    """Two independent counts of ordered tuples with some common active direction."""
    available = [sum(1 << (b-1) for b, g, last in ray["support"])
                 for i, ray in enumerate(rays) if hits >> i & 1]
    sizes = [mask.bit_count() for mask in available]
    cross = sum(sizes)**2-sum(s*s for s in sizes)
    all_bits = (1 << B)-1
    intersections = [all_bits]
    for n in range(1, 1 << len(available)):
        bit = n & -n
        intersections.append(intersections[n-bit] & available[bit.bit_length()-1])
    ie = Counter()
    for n in range(1, len(intersections)):
        ie[intersections[n].bit_count()] += 1 if n.bit_count() % 2 else -1

    # For each multiplier, retain all active directions that can supply its witness.
    single = [sum(1 << i for i, m in enumerate(available) if m >> j & 1) for j in range(B)]
    T = sum(bool(m) for m in single)
    states = Counter({(1 << len(available))-1: 1})
    result = []
    for r in range(1, 9):
        new = Counter()
        for previous, n in states.items():
            for m in single:
                new[previous & m] += n
        states = new
        assert sum(states.values()) == B**r
        same = sum(n for m, n in states.items() if m)
        assert same == sum(n*t**r for t, n in ie.items())
        weighted = sum(t**r for t in sizes)
        assert weighted == sum(n*m.bit_count() for m, n in states.items())
        assert 0 <= same <= min(weighted, T**r)
        if r == 1:
            assert same == T
        else:
            assert T**r-same <= comb(r, 2)*B**(r-2)*cross
        result.append((same, weighted, T**r))
    return T, result


def mixed(d, B, Xu, p=17, q=19):
    N = d*p*q
    X = 1 << (N.bit_length()-1)
    rows, rays = catalogue(d, B, Xu, p, q)
    vectors = [ray["generator"] for ray in rays]
    left, lp = incidences(p, vectors)
    right, lq = incidences(q, vectors)
    joint = [a*b for a, b in zip(left, right)]
    mass = mobius(joint, len(rays))
    histogram = Counter()
    sums = [[0]*3 for _ in range(8)]
    for hits, w in enumerate(mass):
        T, moments = overlap_rows(rays, hits, B)
        histogram[T] += w
        for r, line in enumerate(moments):
            for j, count in enumerate(line):
                sums[r][j] += w*count
    denominator = joint[0]
    assert sum(histogram.values()) == denominator
    assert sums[0][0] == sum(t*w for t, w in histogram.items())
    assert sums[0][0]**2 <= sums[1][2]*(denominator-histogram[0])
    for r, (same, weighted, total) in enumerate(sums, 1):
        assert weighted == sum(len(z["support"])**r*joint[1 << i] for i, z in enumerate(rays))
        assert total == sum(w*t**r for t, w in histogram.items())
    if d == 78:
        prior = json.loads(REF.read_bytes())["actual"]
        assert prior["intersection_digest"] == base.digest(joint)
        assert prior["hits_digest"] == base.digest(mass)
        assert prior["event_count"] == denominator-histogram[0]
    return dict(N=N, d=d, X=X, B=B, u=str(F(Xu, X)), tables=denominator,
                before_large_primes=rows, directions=rays, local=[lp, lq],
                multiplier_histogram=histogram, directional_hits_hash=base.digest(mass),
                moment_numerators=[dict(r=r, ordered_same_direction=same,
                                       with_direction_multiplicity=weighted, all_ordered=total)
                                   for r, (same, weighted, total) in enumerate(sums, 1)],
                union=str(F(denominator-histogram[0], denominator)),
                conditional_mean=str(F(sums[0][0], denominator-histogram[0])),
                cauchy_lower=str(F(sums[0][0]**2, sums[1][2]*denominator)))


@lru_cache(None)
def local_order(d, p):
    V = p*base.lattice(d)
    ok = [c.integral(inverse(d*p**(1+a))*V) for a in range(6)]
    assert ok[0] and ok == sorted(ok, reverse=True)
    return sum(ok)-1


def scalar_indices():
    diagnostics, atom_counts = [], []
    for p in (2, 3, 5, 7, 11, 13, 29):
        for d in (1, p):
            a = local_order(d, p)
            if d == 1 and p != 7:
                assert a == c.residue_degree(p)-1
            exact, atoms = {}, 0
            for e in range(6):
                for t in range(3):
                    g = p**t
                    b = g*p**e
                    D = flags.hnf(inverse(d)*base.lattice(d*b))
                    preimage = flags.intersect(g*sp.eye(6), D)/g
                    assert c.integral(preimage)
                    J = int(preimage.det())
                    assert J % (b//gcd(b, g**6)) == 0 and b % J == 0
                    if e >= 1 and t == 1:
                        assert (J == 1) == (e <= a)
                    exact[e, t] = J
                    diagnostics.append([p, d, e, t, J])
            # All cost-one atoms have t=0 and binary e, or one t=1 and one 1<=e<=5.
            # A repeated identical local condition still contributes just one index.
            for mask in range(1, 64):
                assert all(exact[mask >> i & 1, 0] in (1, p) for i in range(6))
                assert max(exact[mask >> i & 1, 0] for i in range(6)) == p
                atoms += 1
            atoms += 6*sum(exact[e, 1] == 1 for e in range(1, 6))
            assert atoms == 63+6*a
            atom_counts.append(dict(p=p, d=d, a=a, cost_one=atoms))

    joint = []
    for d in (6, 78, 165):
        rows = {}
        for b in range(1, 11):
            D = flags.hnf(inverse(d)*base.lattice(d*b))
            for g in range(1, b+1):
                if b % g == 0:
                    rows[b, g] = flags.hnf(flags.intersect(g*sp.eye(6), D)/g)
        for (b, g), (c0, h) in combinations(rows, 2):
            J = int(flags.intersect(rows[b, g], rows[c0, h]).det())
            L = lcm(b, c0)
            assert J % lcm(b//gcd(b, g**6), c0//gcd(c0, h**6)) == 0
            assert J % (L//gcd(L, (g*h)**6)) == 0 and L % J == 0
            joint.append([d, b, g, c0, h, J])
    return dict(atoms=atom_counts, local=len(diagnostics), index_hash=base.digest(diagnostics),
                joint=len(joint), joint_hash=base.digest(joint))


def trial_prime(n):
    return n >= 2 and all(n % t for t in range(2, isqrt(n)+1))


def recover_six():
    d, C = 165, 30
    z = (0, 1, 0, 1, -1, 0)
    X = 2**80
    p, q = 85596864391, 85596864491
    N = d*p*q
    B, T = 6000, 16
    u = F(1, 42**3)
    assert X <= N < 2*X and p < q and 1 <= B <= 80**3 and 1 <= 80**3*u
    assert all(trial_prime(l) and l % 7 in (3, 5) and X**89 <= l**200 <= X**93
               for l in (p, q))
    Q = balls.dot(z, z)
    assert gcd(*z) == 1 and order(d*C, z) == 1 and Q**3 < X*u*T**6/(4096*B**5)
    target = [4018, 5203, 4901, 4210, 4215, 5055]
    positions = defaultdict(list)
    extracted = []
    for i, b in enumerate(target, 1):
        g = order(d*b, z)
        assert b % g == 0 and g**6*Q**3 < X*u*b
        h = b//g
        e = gcd(g, h)
        assert T < 2*h <= 2*T and B < 2*b <= 2*B
        labels = {}
        for l, exp in sp.factorint(h).items():
            l, exp = int(l), int(exp)
            if e % l == 0:
                assert exp <= local_order(d, l)
                labels[l] = exp
            else:
                assert exp == 1
                positions[l].append(i)
        for l, exp in sp.factorint(g).items():
            assert exp == 1 and order(d*int(l), z) == l
        extracted.append(dict(b=b, g=g, h=h, e=e, t=g//e, labels=labels))
    assert [a["e"] for a in extracted] == [7, 11, 13, 1, 1, 1]
    assert [a["t"] for a in extracted] == [41, 43, 29, 421, 281, 337]
    assert dict(positions) == {2: [1, 4], 3: [5, 6], 5: [4, 5, 6]}
    # A useful negative control. Any normal killing this tiny v violates its own gate.
    assert 42**3*Q**3 < p < q
    assert all(gcd(a["g"], p*q) == 1 for a in extracted)
    return dict(X=X, N=N, d=d, B=B, T=T, u=str(u), p=p, q=q, vector=z,
                ordinary_positions=positions, recovered=extracted,
                veto_at_each_large_prime=dict(lhs=42**3*Q**3, first_level="empty"))


def main():
    cases = [mixed(78, 10, 32), mixed(165, 7, 33), mixed(770, 3, 257)]
    assert any(len(row["before_large_primes"]) > len(row["directions"]) for row in cases)
    assert any(row["moment_numerators"][1]["ordered_same_direction"] <
               row["moment_numerators"][1]["all_ordered"] for row in cases)
    report = dict(pins=base.PINS, locks=base.locks(), cases=cases,
                  indices=scalar_indices(), sixth_recovery=recover_six())
    print(json.dumps(report, indent=2, sort_keys=True))


if __name__ == "__main__":
    main()
