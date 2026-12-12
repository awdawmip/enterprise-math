"""Odd critical case. Exact BRC trajectories and finite algebra regression checks."""
from collections import Counter
from fractions import Fraction as Q
from hashlib import sha256
from importlib.util import module_from_spec, spec_from_file_location
from itertools import product
from pathlib import Path
import json

if not __debug__:
    raise RuntimeError("Run without -O.")

source = Path(__file__).resolve().parent.parent/"rf_rigidity"/"verify.py"
digest = sha256(source.read_bytes()).hexdigest()
assert digest == "feb3d9b1b49709703404c08c82b4c7f9521ecf9db84e7b5d8d044860ac09bb61"
spec = spec_from_file_location("r50_rf_rigidity_verify", source)
rig = module_from_spec(spec)
spec.loader.exec_module(rig)
rf = rig.rf


def critical_path(u, s, lam, T):
    assert 0 <= min(u) <= max(u) <= 1 and rig.periodic(u, 2*s)
    mu = sum(u)/len(u)
    assert 2*lam*mu == 1
    rows = rf.path(u, T, lam)
    obs = []
    first = None
    for t, v in enumerate(rows):
        assert rig.periodic(v, 2*s)
        a, b, c, d = rf.means(v, s)
        assert (a, b) == (c, d) and a+b == 2*mu
        # Observation from an antiperiodic primitive with the old end at s-1.
        first_sum = sum(v[:s])-s*mu
        anti = -first_sum/2
        assert a == mu-2*anti/s
        obs.append(anti)
        if rig.periodic(v, s) and first is None:
            first = t
        if first is not None:
            assert rig.periodic(v, s) and anti == 0
    return rows, tuple(obs), first


def census(s, D, lam, T):
    # Enumerate 2s-site periods, physically run each on the target 4s-site ring.
    target = Q(s*D)/lam
    assert target.denominator == 1
    starts = Counter()
    counts = [set() for _ in range(T+1)]
    upper = set()
    size = 0
    for z in product(range(D+1), repeat=2*s):
        if sum(z) != target:
            continue
        u = tuple(Q(y, D) for y in z)*2
        rows, obs, first = critical_path(u, s, lam, T)
        size += 1
        for t in range(T+1):
            counts[t].add(obs[:t+1])
        if first is not None:
            starts[str(first)] += 1
        # With the same prefix, equal terminals certify equal future histories.
        upper.add((obs, rows[-1][:2*s] if first is None else ()))
    L = list(map(len, counts))
    U = len(upper)
    assert L[-1] <= U <= size
    return dict(n=4*s, width=s, grid_den=D, lam=lam, mean=1/(2*lam),
                inputs=size, first_periodic=starts, prefixes=L, terminal_refinement=U)


def examples():
    def build(t):
        return tuple(Q(z, z+t[i-1])+Q((-1)**i*(z+t[i-1]), 100)
                     for i, z in enumerate(t))

    u = build((1, 2, 1)*4)
    v = build((2, 1, 1)*4)
    U, A, a = critical_path(u, 3, Q(1), 5)
    V, B, b = critical_path(v, 3, Q(1), 5)
    assert A == B and a == b == 1 and U[1] != V[1]
    for x, y, value in zip(U, V, A):
        rig.identities(x, y, Q(1))
        assert x != y
        for w in (x, y):
            W = rig.primitive(w)
            assert (W[2]-W[5])/2 == value
    return dict(input=[u, v], lam=1, width=3, means=rf.means(u, 3),
                after_one=[U[1], V[1]], anti_sequence=A)


def determinant(rows):
    # Fraction-free elimination with pivoting. Rows are local copies.
    sign, prev = 1, 1
    for i in range(len(rows)-1):
        k = next(k for k in range(i, len(rows)) if rows[k][i])
        if i != k:
            sign = -sign
            rows[i], rows[k] = rows[k], rows[i]
        pivot = rows[i][i]
        for j in range(i+1, len(rows)):
            u = rows[j][i]
            for k in range(i+1, len(rows)):
                value = pivot*rows[j][k]-u*rows[i][k]
                rows[j][k], r = divmod(value, prev)
                assert r == 0
            rows[j][i] = 0
        prev = pivot
    return sign*rows[-1][-1]


def differential(s, d):
    matrix = []
    b = 2*d-1
    for k in range(1, s):
        # p0 = -sum_{j!=0} p_j. Rearrange observed differences into index order.
        col = [-1]+[int(k == j) for j in range(1, s)]
        row = [col[i-1]-b*x for i, x in enumerate(col)]
        matrix.append([x-row[0] for x in row[1:]])
        # The graph's first linear correction at lambda=1.
        p = col*2
        e = [(-1)**i for i in range(2*s)]
        V1 = tuple(-4*x*y for x, y in zip(e, p))
        assert rig.P(V1, Q(1, 2)) == tuple(2*x*y for x, y in zip(e, rig.D(p)))
        assert sum(rig.prod(V1, e)) == 0 and sum(V1) == 0
        assert all(V1[j+s] == -V1[j] for j in range(s))
    det = determinant(matrix)
    assert det == s*sum(b**i for i in range(s))
    return det


def formal(s):
    # Labels i correspond to X**i modulo Phi_(2s); scale products by 4.
    n = 2*s
    phi = rig.cyclotomic(n)
    roots = [rig.divide([0]*i+[1]+[0]*(n-i), phi)[1] for i in range(n)]
    assert len(set(roots)) == n

    def vec(*args):
        return tuple(map(sum, zip(*(roots[i % n] for i in args))))

    single = {vec(0, 0, j, j) for j in range(1, n, 2)}
    zero = tuple(0 for _ in roots[0])
    assert len(single) == s and zero in single
    products = set()
    for i, j in product(range(2, n, 2), range(1, n, 2)):
        a = vec(0, i, j, i+j)
        if j == s:
            assert a == zero
        else:
            assert a not in products and a not in single
            products.add(a)
    assert len(products) == (s-1)**2
    return len(products)


def main():
    tests = [(3, 4, Q(1), 7), (3, 3, Q(3, 4), 7), (3, 6, Q(3, 5), 7),
             (5, 1, Q(1), 8), (7, 1, Q(1), 8)]
    reports = [census(*args) for args in tests]
    assert all(r["prefixes"][-1] == r["terminal_refinement"] for r in reports)
    cases = examples()
    widths = tuple(range(3, 32, 2))
    powers = tuple(range(1, 22, 2))
    symbolic = dict(widths=widths, odd_powers=powers,
                    nonzero_products=sum(formal(s) for s in widths),
                    determinants=len(widths)*len(powers),
                    largest=max(differential(s, d) for s, d in product(widths, powers)))
    print(json.dumps(dict(rigidity_sha256=digest, scale_sha256=rig.digest,
                          kernel_sha256=rf.DIGEST, reports=reports,
                          example=cases, work=rf.work, formal=symbolic),
                     default=str, sort_keys=True, indent=2))


if __name__ == "__main__":
    main()
