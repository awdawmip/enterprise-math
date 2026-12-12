"""Exact mixed-index tests for rank counts, coefficient matrices and joint lattice indices."""
from collections import Counter
from fractions import Fraction as F
from hashlib import sha256
from importlib.util import module_from_spec, spec_from_file_location
from itertools import combinations, product
from math import gcd, lcm, prod
from pathlib import Path
import json

import sympy as sp

if not __debug__:
    raise RuntimeError("Run without -O.")

SOURCE = Path(__file__).resolve().parents[1]/"x6cm_moments"/"verify.py"
REF = SOURCE.with_name("verification.json")
assert sha256(SOURCE.read_bytes()).hexdigest() == "876dbc090e00a3ded95e19e68c9eb82017f87596d21228e864cb8dca9869c52f"
assert sha256(REF.read_bytes()).hexdigest() == "30d5bc09a62054f0e8a0ace37a1a1f4865ee8d3791b3d47f47056bdd7ed98a71"
spec = spec_from_file_location("moments", SOURCE)
moments = module_from_spec(spec)
spec.loader.exec_module(moments)
base, flags, balls, c = moments.base, moments.flags, moments.balls, moments.c


def minors(A):
    s, r = A.shape
    return {I: abs(int(A[:, I].det())) for I in combinations(range(r), s)}


def columns(Z):
    V = flags.hnf(Z)
    J = V.T.rref()[1]
    A = V[J, :].inv()*Z[J, :]
    assert c.integral(A) and V*A == Z
    D = minors(A)
    assert gcd(*D.values()) == 1
    assert int((A*A.T).det()) == sum(t*t for t in D.values())
    maximum = max(D.values())
    determinant2 = int((V.T*V).det())
    for I, minor in D.items():
        ZI = Z[:, I]
        expected = minor**2*determinant2
        assert int((ZI.T*ZI).det()) == expected
        assert expected <= prod(int(Z[:, j].dot(Z[:, j])) for j in I)
    return V, A, maximum


def numerator(mask, size, r, weights):
    """Ordered tuples with exact set of distinct sign representatives."""
    indices = [i for i in range(size) if mask >> i & 1]
    using_all = 0
    for m in range(1 << len(indices)):
        selection = [weights[j] for i, j in enumerate(indices) if m >> i & 1]
        using_all += (-1)**(len(indices)-len(selection))*sum(selection)**r
    return using_all


def rank_moments(case):
    d, B, p, q = case["d"], case["B"], 17, 19
    Xu = F(case["u"])*case["X"]
    records, rays = moments.catalogue(d, B, Xu, p, q)
    vectors = [z["generator"] for z in rays]
    left, _ = moments.incidences(p, vectors)
    right, _ = moments.incidences(q, vectors)
    joint = [a*b for a, b in zip(left, right)]
    hit = moments.mobius(joint, len(rays))
    order = {base.primitive(z): i for i, z in enumerate(vectors)}
    labels = [order[base.primitive(z)] for z, Q, support in records]
    weights = [2*len(support) for z, Q, support in records]  # Both signs.
    size = len(records)
    heights, profiles, trail = Counter(), Counter(), []
    values = {r: Counter() for r in range(1, 6)}
    for mask in range(1, 1 << size):
        if mask.bit_count() > 5:
            continue
        ids = [i for i in range(size) if mask >> i & 1]
        rows = [records[i][0] for i in ids]
        Z = sp.Matrix(rows).T
        V, A, M = columns(Z)
        s = V.cols
        sp0, sq0 = (c.mod_rank(rows, prime) for prime in (p, q))
        assert all(c.mod_rank(c.imat(V.T), prime) == rank
                   for prime, rank in ((p, sp0), (q, sq0)))
        tag = sum(1 << j for j in {labels[i] for i in ids})
        assert F(joint[tag], joint[0]) <= F(128, 123)**2/F(p**sp0*q**sq0)
        heights[M] += 1
        profiles[f"{s}_{sp0}_{sq0}"] += 1
        trail.append([mask, c.imat(V), c.imat(A), M, sp0, sq0])
        for r in range(len(ids), 6):
            count = numerator(mask, size, r, weights)
            assert count > 0
            values[r][s] += count*joint[tag]
    for r in range(1, 6):
        line = case["moment_numerators"][r-1]
        same = line["ordered_same_direction"]
        total = line["all_ordered"]
        assert same <= values[r][1]
        assert total-same <= sum(n for s, n in values[r].items() if s >= 2)
        direct = sum(w*sum(t for t, j in zip(weights, labels) if m >> j & 1)**r
                     for m, w in enumerate(hit))
        assert sum(values[r].values()) == direct
        assert direct >= total
    return dict(N=case["N"], tables=joint[0], signed_choices=sum(weights), subsets=len(trail),
                profile_counts=profiles, height_counts=heights, rank_numerators=values,
                basis_hash=base.digest(trail))


def joint_index(d, A, b):
    s, r = A.shape
    assert r == len(b)
    D = minors(A)
    assert gcd(*D.values()) == 1
    Delta = prod(v**6 for v in D.values() if v)
    L = lcm(*b)
    ordinary = base.lattice(d)
    conditions = []
    for j in range(r):
        form = sp.Matrix.hstack(*(int(A[i, j])*ordinary for i in range(s)))
        conditions.append(moments.inverse(d*b[j])*form)
    Fmat = sp.Matrix.vstack(*conditions)
    H = flags.hnf((L*sp.eye(6*s)).row_join(L*Fmat.T))
    dual = L*H.inv().T
    assert c.integral(dual) and c.integral(Fmat*dual)
    J = int(dual.det())
    assert J == L**(6*s)//int(H.det())
    assert prod(b) % J == 0
    shared = Counter()
    for l, n in sp.factorint(L).items():
        for j in range(1, int(n)+1):
            S = tuple(i for i, bi in enumerate(b) if bi % int(l)**j == 0)
            shared[S] = (shared[S] or 1)*int(l)
    P = prod(c0**A[:, S].rank() for S, c0 in shared.items())
    assert all(prod(c0 for S, c0 in shared.items() if i in S) == bi for i, bi in enumerate(b))
    assert P == lcm(*(prod(b[i] for i in I) for I, determinant in D.items() if determinant))
    assert J % (P//gcd(P, Delta)) == 0
    for I, det in D.items():
        if det:
            assert (J*det**6) % prod(b[i] for i in I) == 0
    rank_one = sum(A[:, S].rank() == 1 for k in range(2, r+1) for S in combinations(range(r), k))
    assert rank_one <= 2**(r-s+1)-(r-s+1)-1
    return dict(d=d, b=b, rank=s, P=P, J=J, Delta=Delta,
                height=max(D.values()), parallel_subsets=rank_one)


def indices():
    cases = [
        [[1, 1, 2, 3, -4]],
        [[1, 0, 1, 2, 3], [0, 1, 1, 2, -1]],
        [[1, 0, 0, 2, 0], [0, 1, 0, 0, 3], [0, 0, 1, 0, 2]],
        [[1, 0, 0, 0, 7], [0, 1, 0, 0, 0], [0, 0, 1, 0, 0], [0, 0, 0, 1, 0]],
        c.imat(sp.eye(5))
    ]
    samples = []
    for coeff in cases:
        for d, b in product((6, 165), ((2, 3, 4, 6, 10), (7, 35, 77, 49, 14),
                                     (4, 6, 8, 9, 12), (1, 1, 1, 1, 1))):
            samples.append(joint_index(d, sp.Matrix(coeff), b))
    assert any(item["J"] < item["P"] for item in samples)
    return dict(matrices=cases, controls=samples)


def defects():
    results = []
    for p, first in ((17, (0, 1, 3)), (19, (0, 2, 3))):
        q, d = 31, 10
        assert all(moments.trial_prime(l) and l % 7 in (3, 5) for l in (p, q))
        N = d*p*q
        X = 1 << (N.bit_length()-1)
        vectors = [(0, b, c0, a, 0, 0) for a, b, c0 in (first, (2, -3, 0), (2, 2, -2))]
        assert all(moments.order(d, z) == 1 and balls.dot(z, z)**3 < X for z in vectors)
        Z = sp.Matrix(vectors).T
        V, A, M = columns(Z)
        assert int(Z[1:4, :].det()) == 2*p
        assert V.cols == 3 and M == 1
        assert c.mod_rank(vectors, p) == 2 and c.mod_rank(vectors, q) == 3
        assert all(c.mod_rank(list(pair), p) == 2 for pair in combinations(vectors, 2))
        support, local = moments.incidences(p, vectors)
        second, large = moments.incidences(q, vectors)
        assert support[-1] > 0 and second[-1] > 0
        exact = F(support[-1]*second[-1], support[0]*second[0])
        assert F(128, 123)**2/(p*q)**3 < exact <= F(128, 123)**2/(p**2*q**3)
        results.append(dict(N=N, X=X, d=d, B=1, u=1, p=p, q=q, Z=c.imat(Z),
                            V=c.imat(V), A=c.imat(A), height=M,
                            ranks=[3, 2, 3], at_p=local, at_q=large, at_p_joint=support[-1],
                            at_q_joint=second[-1], joint=str(exact)))
    return results


def main():
    prior = json.loads(REF.read_bytes())
    result = dict(pins=base.PINS, locks=base.locks(), rank_moments=[rank_moments(case)
                  for case in prior["cases"]], lattice_checks=indices(), rank_drop=defects())
    print(json.dumps(result, sort_keys=True, indent=2))


if __name__ == "__main__":
    main()
