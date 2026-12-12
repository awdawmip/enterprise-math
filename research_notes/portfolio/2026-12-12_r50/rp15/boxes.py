"""Exact endpoint and transport checks, independent of the external package.

Each coordinate is (L, U, q, W) with mutable magnitude in [L,U], fixed
toward digit q and positive replica weight W. All arithmetic is rational.
"""
from fractions import Fraction as F
from itertools import product
import json

from guard_budget import pair_gate

if not __debug__:
    raise RuntimeError('checks require assertions')


def residual(atom, t):
    L, U, q, _ = atom
    return min(U, max(L, q*t)) - q*t


def objective(atoms, t):
    return sum(w*residual(a, t)**2 for a in atoms for w in [a[3]])


def optimum(atoms):
    """One-dimensional sweep. A minimizer is a kink or a stationary point."""
    assert all(0 <= L <= U and q >= 0 and w > 0 for L, U, q, w in atoms)
    cuts = sorted({F()} | {F(x, q) for L, U, q, _ in atoms if q for x in (L, U)})
    candidates = list(cuts)
    for left, right in zip(cuts, cuts[1:]):
        t = (left + right)/2
        c = j = 0
        for L, U, q, w in atoms:
            if q*t < L or q*t > U:
                c += w*q*q
                j += w*q*(L if q*t < L else U)
        if c and left <= F(j, c) <= right:
            candidates.append(F(j, c))
    return min(candidates, key=lambda t: objective(atoms, t))


def transport(atoms, t):
    """Greedy matching of positive and negative derivative contributions."""
    flows = [w*q*residual(a, t) for a in atoms for q, w in [a[2:]]]
    assert sum(flows) == 0
    pos = [i for i, v in enumerate(flows) if v > 0]
    neg = [i for i, v in enumerate(flows) if v < 0]
    edges = []
    while pos:
        i, j = pos[-1], neg[-1]
        mass = min(flows[i], -flows[j])
        a = mass / (atoms[i][2]*residual(atoms[i], t))
        b = -mass / (atoms[j][2]*residual(atoms[j], t))
        edges.append((i, j, a, b))
        flows[i] -= mass
        flows[j] += mass
        if not flows[i]:
            pos.pop()
        if not flows[j]:
            neg.pop()
    assert not neg
    return edges


def bound(atoms, edges):
    """Verify only edge capacities and the corner determinants, with no t."""
    unused = [w for _, _, _, w in atoms]
    total = F(sum(w*L**2 for L, _, q, w in atoms if not q))
    for i, j, a, b in edges:
        L, _, p, _ = atoms[i]
        _, U, q, _ = atoms[j]
        assert 0 < p and 0 < q and a > 0 and b > 0
        unused[i] -= a
        unused[j] -= b
        gap = q*L - p*U
        assert gap > 0
        total += F(a*b*gap**2, a*p*p + b*q*q)
    assert min(unused) >= 0
    return total


def signed_checks():
    total = count = 0
    for x in product(range(-3, 4), repeat=3):
        for y in product(range(-2, 3), repeat=3):
            if not any(y):
                continue
            W = (1, 1, 6)
            A = sum(w*u*u for w, u in zip(W, x))
            C = sum(w*v*v for w, v in zip(W, y))
            J = sum(w*u*v for w, u, v in zip(W, x, y))
            lost = A - F(J*J, C)
            for i, j in ((0, 1), (0, 2), (1, 2)):
                c = W[i]*y[i]**2 + W[j]*y[j]**2
                d = x[i]*y[j] - x[j]*y[i]
                if c:
                    assert F(W[i]*W[j]*d*d, c) <= lost
                    count += 1
            total += 1
    return dict(signed_fields=total, tested_pairs=count)


def production_checks():
    """Probe the actual routine at equality and one integer step on either side."""
    checks = early = second = 0
    for q in product(range(4), repeat=3):
        for r in product((0, 11, 153, 255), repeat=3):
            for k in (0, 2, 257):
                x = [(u*256 + v) << k for u, v in zip(q, r)]
                if k:
                    x[0] += (1 << k)-1
                    x[2] += 1
                n = [0]*18
                n[0], n[1], n[13] = x
                n[2] = 3 << (k+8)
                b = max(n).bit_length()
                assert b == k+10
                off = 6
                primes = (0, 1, 13)
                a = int(q[1] > q[0])
                limits = []
                for i, j in ((0, 1), (a, 2)):
                    w = 6 if j == 2 else 1
                    y = [v >> k for v in x]
                    vals = [(y[i]+u)*q[j]-(y[j]+v)*q[i]
                            for u, v in product(range(1+int(k > 0)), repeat=2)]
                    lo = 0 if min(vals) <= 0 <= max(vals) else min(map(abs, vals))
                    norm = q[i]**2 + w*q[j]**2
                    integer = (w*lo*lo << 16)//norm if norm else 0
                    limits.append((integer << (off + 2*k), (primes[i], primes[j], k, lo, norm)))
                cuts = {0} | {v+d for v, _ in limits for d in (-1, 0, 1) if v+d >= 0}
                for floor16 in sorted(cuts):
                    wit, probes = pair_gate(n, b, off, 2, floor16)
                    expected = next((w for v, w in limits if v > floor16), None)
                    assert wit == expected
                    assert probes == (1 if floor16 < limits[0][0] else 2)
                    checks += 1
                    if wit:
                        i, j, _, _, c = wit
                        p, qj = n[i] >> (k+8), n[j] >> (k+8)
                        exact = (6 if j == 13 else 1) * (n[i]*qj - n[j]*p)**2
                        assert (exact << (16+off)) >= (floor16 + 1)*c
                        early += 1
                        second += (j == 13)
    return dict(guard_calls=checks, rejected=early, second_pair=second)


def main():
    types = [(a, a+d, q, (1, 2, 6)[(a+d+q) % 3]) for a in (0, 2, 5)
             for d in (0, 1) for q in (0, 1, 3)]
    count = overlaps = 0
    for atoms in product(types, repeat=3):
        t = optimum(atoms)
        edges = transport(atoms, t)
        assert len(edges) <= max(0, sum(q > 0 for _, _, q, _ in atoms) - 1)
        assert bound(atoms, edges) == objective(atoms, t)
        count += 1
        overlaps += len(edges) == 2
    example = [(768+z, 769+z, 3, 1) for z in (10, 12, 16)]
    t = optimum(example)
    edges = transport(example, t)
    exact = bound(example, edges)
    assert F(35, 3) < F(25, 2) < exact == F(38, 3)
    assert len(edges) == 2 and exact == objective(example, t)
    return dict(boxes=count, overlapping_certificates=overlaps,
                example=dict(slope=str(t), exact=str(exact),
                             edges=[[i, j, str(a), str(b)] for i, j, a, b in edges]),
                **signed_checks(), **production_checks())


if __name__ == '__main__':
    print(json.dumps(main(), indent=2, sort_keys=True))
