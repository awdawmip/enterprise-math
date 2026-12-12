"""Constructive checks in the CRT coordinates (row mod p^k, row mod q)."""
from math import comb
from pathlib import Path
import json
import sys
sys.path.insert(0, str(Path(__file__).resolve().parent))
from covers import coverage, permutation

HERE = Path(__file__).resolve().parent
P = 211
N = P*P
F = range(P)


def sparse(q):
    assert q > N//4 and q % P != 0
    slopes = [(0, 1, -1)[i % 3] if i < q-q % 3 else 0 for i in range(q)]
    assert sorted((i+d) % q for i, d in enumerate(slopes)) == list(range(q))
    for i in range(q):
        segment = [slopes[(i+j) % q] for j in range(30)]
        assert all(segment.count(d) >= 5 for d in (-1, 0, 1))
    assert q > 12*P
    for i in F:
        for j in F:
            a, b = 3*(P+i), 3*j+1
            c, n = 2*a-b, a-b
            assert 0 < n < N and slopes[a] == 0 and slopes[b] == 1 and slopes[c] == -1
            assert a == b+n == c-n
    return dict(q=q, triple_cells=N, cyclic_windows=q, permutation=True)


def root_hits(pairs, q, r):
    projections = [(y+(1 if r else 0)*x) % P for x, y in pairs]
    a, b = sorted(set(projections)-{0})[:2]
    positions = [j for j in F if (r+P*j+1) % q == 0]
    assert len(positions) >= (4 if q <= P//4 else 3)
    i = positions[0]
    for j in positions[1:]:
        step = (a-b)*pow(i-j, -1, P) % P
        c = (a*pow(step, -1, P)-i) % P
        if c:
            assert (c+j)*step % P == b
            return dict(c=c, shift=step, root_indices=[0, projections.index(a), projections.index(b)],
                        columns=[r+P*t for t in [(-c) % P, i, j]])
    raise ValueError()


def small(q):
    assert 1 <= q <= P//3
    if q <= P//4:
        R = [(a*x % P, a*pow(x, -1, P) % P) for a in (1, 85) for x in [pow(34, i, P) for i in range(21)]]
        u, v = R[0]
        R = [((x-u) % P, (y-v) % P) for x, y in R]
    else:
        R = list(map(tuple, json.loads((HERE/'strong.json').read_text())[str(P)]))
    rest = sorted(set((0, y) for y in F)-set(R))
    R += rest[:max(0, q-len(R))]
    assert R[0] == (0, 0)
    assert coverage(P, R, q > P//4)[1][0][0] >= 1
    hits = [root_hits(R, q, r) for r in (0, q)]
    c, d = (hit["c"] for hit in hits)
    inv = pow(q, -1, P)

    def child(u, v, i):
        x, y = R[i]
        carry = (q*u+v)//P
        Y = (y+c*u) % P
        X = (x+y+d*u-carry-Y)*inv % P
        return u+P*X, v+P*Y, i % q

    reached0, reached1 = bytearray(N*q), bytearray(N*q)
    for u in F:
        for v in F:
            for i in range(len(R)):
                a, b, h = child(u, v, i)
                reached0[b*q+h] = 1
                reached1[(q*a+b) % N*q+h] = 1
    assert all(reached0) and all(reached1)

    checks = 0
    for r, hit in zip((0, q), hits):
        for s in F:
            for t in F:
                u = (s+hit["shift"]) % P
                v = (t+(s-u)*r) % P
                a, b, h = child(u, v, 0)
                for n, i in zip(hit["columns"], hit["root_indices"]):
                    aa, bb, hh = child(s, t, i)
                    assert n % P == r and 0 <= n < N
                    assert ((a-aa)*n+b-bb) % N == 0
                    assert (h-hh)*(n+1) % q == 0
                    checks += 1
    return dict(q=q, child_points=len(R), tests=N*len(R), covered_per_endpoint=N*q,
                possible_root_intersections=checks, root_parameters=hits)


def three(q):
    assert P//3 < q < P
    c = q
    m = P//3
    a, b = permutation(P, 0, 0), permutation(P, 0, 1)
    slots = [[((b[t]-a[t]) % P, a[t]) for t in range(j*m, (j+1)*m if j != 2 else P)]
             for j in range(3)]
    for R in slots:
        assert coverage(P, R)[1][0][0] >= 1
    inv = pow(c, -1, P)
    # For p=211 the zero translations suffice. Test the whole construction directly.
    families = set()
    columns = sorted(range(q-1, N, q))[:4]
    assert len({n % P for n in columns}) == 4
    previous, least = None, P
    for h in range(q):
        samples = [[set() for t in F] for n in columns]
        yes, yes2 = bytearray(N), bytearray(N)
        for k in range(3):
            for v in F:
                u = (3*h+k+inv*((v ^ 1)-v if v < 4 else 0)) % P
                families.add((u, v))
                carry = (c*u+v)//P
                for x, y in slots[k]:
                    X = (x-carry)*inv % P
                    d, e = u+P*X, v+P*y
                    yes[e] = 1
                    yes2[(c*d+e) % N] = 1
                    if k == 0 and v >= 4:
                        for j, n in enumerate(columns):
                            t = (n*d+e) % N
                            samples[j][t % P].add(t//P)
        assert all(yes) and all(yes2)
        if previous is not None:
            for old, cur in zip(previous, samples):
                found = sum(not s.isdisjoint(t) for s, t in zip(old, cur))
                assert found >= 4
                least = min(found, least)
        previous = samples
    assert len(families) == N
    return dict(q=q, tests=q*N, distinct_low_lines=N, covered_per_endpoint=N*q,
                common_columns=columns, min_common_low_rows=least, zero_shifts=True)


def hyperbola():
    sizes = []
    for z in F:
        S = {0} | {((1-z)*a+z*pow(a, -1, P)) % P for a in range(1, P)}
        assert len({(x-y) % P for x in S for y in S}) == P
        sizes.append(len(S))
    return dict(directions=P, minimum_size=min(sizes), translates_per_direction=P)


def higher(q):
    assert 1 <= q < P
    squares = {i*i % P for i in F}
    pairs = [(a, b) for a in range(2, P) for b in range(2, a)
             if (a in squares) == (b in squares) and ((a-1) in squares) == ((b-1) in squares)]
    a, b = min(pairs)
    f = [(a if i in squares else b)*i % P for i in F]
    assert set(f) == set(F) == {(f[i]-i) % P for i in F}
    minimum = P
    for s in F:
        slopes = {q*(f[u]-f[s])*pow(u-s, -1, P) % P for u in F if u != s}
        assert len(slopes) >= 2
        minimum = min(minimum, len(slopes))
    for t in F:
        for r in (0, q):
            assert {(t-r*u+q*f[u]) % P % q for u in F} == set(range(q))
    assert {(q*i-1) % P for i in range(1, P+1)} == set(F)
    return dict(q=q, a=a, b=b, min_distinct_meetings=minimum, low_classes=N)


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Assertions required")
    assert 4*P*comb(P, 3)*6**(P-11) < 7**(P-11)
    out = dict(p=P, sparse=[sparse(q) for q in range(11131, 11134)],
               small=[small(q) for q in (1, 42, 52, 53, 70)],
               three=[three(q) for q in (71, 210)],
               hyperbola=hyperbola(), higher=[higher(q) for q in (1, 2, 210)])
    print(json.dumps(out, indent=2, sort_keys=True))
