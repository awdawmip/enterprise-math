"""Exact cap-three replay: Python 3.10+, standard library and the earlier price bound."""

from fractions import Fraction as Q
from functools import lru_cache
from hashlib import sha256
from importlib.util import module_from_spec, spec_from_file_location
from itertools import combinations, product
from math import gcd, ceil, floor
from pathlib import Path
import json


if not __debug__:
    raise RuntimeError("assertions required")
SOURCE = Path(__file__).resolve().parent.parent / "winding" / "frontier.py"
HASH = sha256(SOURCE.read_bytes()).hexdigest()
assert HASH == "f2deec2bd30f6aea379128b6c1399499c600a18958905c7ff7dea5d758b557ec"
spec = spec_from_file_location("frontier", SOURCE)
old = module_from_spec(spec)
spec.loader.exec_module(old)


def mul(v, w):
    b, a = v
    c, d = w
    return b*c-a*d, a*c+b*d


def signed(v, k):
    b, a = v
    if k < 0:
        a = -a
    ans = (1, 0)
    for _ in range(abs(k)):
        ans = mul(ans, (b, a))
    return ans


def pair(x, y, m, k):
    assert 1 <= abs(m) <= 3 and 1 <= abs(k) <= 3
    assert x != y
    for b, a in (x, y):
        assert 0 < a < b and gcd(a, b) == 1
    u, v = mul(signed(x, m), signed(y, k))
    assert u == v > 0
    return x, y, m, k


def budget(p):
    b, c = p[0][0], p[1][0]
    return max(b, c), b.bit_length() + c.bit_length(), b*c


def formula(root, kind):
    b, a = root
    assert b > 0 and 3*a*a < b*b and a > 0 and gcd(a, b) == 1
    g = 1 + (a*b % 2)
    w = b*b - 4*b*a + a*a
    y = ((b-a)*(b*b+4*b*a+a*a)//(g*g), (b+a)*abs(w)//(g*g))
    r = b*b - 2*b*a - a*a
    x = ((b*b+2*b*a-a*a)//g, abs(r)//g)
    assert b < x[0] < y[0]
    s = 1 if w > 0 else -1
    if kind == 1:
        return pair(root, y, 3, s)
    assert kind == 2
    return pair(x, y, 3 if r > 0 else -3, -2*s)


def direct(root):
    """Independent Gaussian reduction, checking the octant labels."""
    def ray(k):
        b, a = mul((1, 1), signed(root, -k))
        assert b > abs(a) > 0
        q = gcd(b, a)
        assert old.floor_label(*root, k) == int(a < 0)
        return (b//q, abs(a)//q), (1 if a > 0 else -1)

    x, s = ray(2)
    y, t = ray(3)
    return pair(root, y, 3, t), pair(x, y, 3*s, -2*t)


def start():
    return [pair((2, 1), (3, 1), 1, 1), pair((2, 1), (7, 1), 2, -1),
            pair((3, 1), (7, 1), 2, 1), formula((3, 1), 2), formula((4, 1), 1)]


def next_rows(b, a):
    c, e, p = (3*b-a, b-a), (5*b-a, b+a), (4*b-a, b)
    return [formula(c, 1), formula(e, 1), formula(c, 2), formula(p, 1)]


def fits(p, caps):
    return all(c is None or u <= c for u, c in zip(budget(p), caps))


def choose(height=None, bits=None, maximum_product=None):
    caps = height, bits, maximum_product
    if all(x is None for x in caps):
        raise ValueError("need a finite upper bound")
    best = None
    for p in start():
        if fits(p, caps):
            best = p
    b, a = 4, 1
    while True:
        rows = next_rows(b, a)
        if not fits(rows[0], caps):
            return best
        for p in rows:
            if fits(p, caps):
                best = p
        b, a = 4*b-a, b


@lru_cache(None)
def price(p):
    l, r = old.price(*p[0])
    a, b = old.price(*p[1])
    return l+a, r+b


def constants():
    def lo(b, a=1):
        return Q(old.logbounds(b, a)[0], old.Q)

    def hi(b, a=1):
        return Q(old.logbounds(b, a)[1], old.Q)

    assert Q(130, 33)/lo(11, 3)**2 < Q(24, 10)
    assert Q(1, 7) - Q(1, 3*7**3) > Q(14, 100)
    assert lo(100, 14) < hi(100, 14) < 2
    assert lo(19) > Q(29, 10)
    rho_lo, rho_hi = Q(2679, 10000), Q(268, 1000)
    assert (2-rho_hi)**2 < 3 < (2-rho_lo)**2
    assert (rho_hi-Q(1, 4))/(1+rho_hi/4) < Q(17, 1000)
    assert (Q(3, 11)-rho_lo)/(1+3*rho_lo/11) < Q(45, 10000)
    u = Q(17, 1000)
    assert rho_hi * (1+2*u/Q(17, 10)) < Q(28, 100) * (1-u*u/2)
    assert rho_hi / (1-Q(45, 10000)) < Q(28, 100) * (1-u*u/2)
    assert 2 - 3*Q(27, 100) - 18*Q(27, 100)**2 + 13*Q(1, 4)**3 > 0
    assert 3*u / (1-9*u*u/2) < Q(1, 19)
    c, t = lo(25, 7), hi(1000, 51)
    assert c / (t*(t+c)) > Q(56, 10)*u
    gap = 1/hi(2415, 1000)
    assert 1415**2 > 2*1000**2 and 1/lo(7) + 1/lo(11, 2) < gap
    assert price(start()[1])[1] < 2*gap*old.Q
    assert price(start()[2])[1] < price(formula((3, 1), 1))[0]
    assert price(start()[3])[1] < price(formula((5, 1), 1))[0]
    rows = start()
    b, a = 4, 1
    for _ in range(16):
        d = 2*b-a, b-2*a
        assert price(formula(d, 1))[0] > price(rows[-1])[1]
        more = next_rows(b, a)
        assert price(formula(d, 2))[0] > price(more[0])[1]
        rows.extend(more)
        b, a = 4*b-a, b
    for p, q in zip(rows, rows[1:]):
        assert price(p)[0] > price(q)[1]
    return {"price_grid": old.Q, "chain_checked": len(rows), "prefix": rows[:9]}


def universe(H):
    # No affordable II(C1) means the largest denominator is at most 38,
    # even with a simultaneous product constraint. At larger budgets all
    # cap-two costs exceed the cap-three baseline.
    atoms = [(b, a) for b in range(2, 39) for a in range(1, b) if gcd(b, a) == 1]
    powers = {(u, k): signed(u, k) for u in atoms for k in (-2, -1, 1, 2)}
    low = []
    for x, y in combinations(atoms, 2):
        for i, j in product((-2, -1, 1, 2), repeat=2):
            u, v = mul(powers[x, i], powers[y, j])
            if u == v > 0:
                low.append(pair(x, y, i, j))

    candidates = low[:]
    roots_used = 0
    b = 2
    while b**3 < 4*H:
        for a in range(1, b):
            if gcd(a, b) != 1 or 3*a*a >= b*b:
                continue
            root = b, a
            first, second = direct(root)
            assert first == formula(root, 1) and second == formula(root, 2)
            roots_used += 1
            if budget(first)[0] <= H:
                candidates.extend((first, second))
        b += 1
    assert len({tuple(sorted(p[:2])) for p in candidates}) == len(candidates)
    # A strict improvement at the candidate's own tight caps remains
    # affordable at every larger budget. Verify three resource conventions.
    reports = []
    base = start()
    b0, a0 = 4, 1
    while True:
        step = next_rows(b0, a0)
        if budget(step[0])[0] > H:
            break
        base.extend(step)
        b0, a0 = 4*b0-a0, b0
    triples = [(budget(x), x) for x in base]
    for active in ((0, 1, 2), (0, 1), (0, 2)):
        winners = set()
        for p in candidates:
            c = budget(p)
            best = next(q for u, q in reversed(triples) if all(u[i] <= c[i] for i in active))
            if p == best:
                winners.add(p)
            else:
                assert price(p)[0] > price(best)[1], (p, best)
        reports.append({"caps": active, "ever_optimal": [i for i, v in enumerate(base) if v in winners]})
    return {"H": H, "small_atoms": len(atoms), "small_pairs": len(low),
            "max_b": b-1, "roots_replayed": roots_used, "pairs_under_cap_3": len(candidates)-len(low),
            "base_with_possible_extra_rows": [budget(p) for p in base],
            "census": reports,
            "pairs_sha256": sha256(json.dumps(candidates).encode()).hexdigest()}


def powers(n):
    # Return integers u,v with u+v*sqrt(3)=(2+sqrt(3))**n.
    u, v = 1, 0
    for _ in range(n):
        u, v = 2*u+3*v, u+2*v
    return u, v


def ge(u, v, k):
    return u >= k or 3*v*v >= (k-u)**2


def floor_gap(actual, u, v, d):
    # floor(log2(actual)) minus floor(log2((u+sqrt(3)*v)/d)/2).
    p = actual.bit_length() - 1
    for n in range(max(0, p-2), p+3):
        if ge(u, v, d << (2*n)) and not ge(u, v, d << (2*n+2)):
            return p-n
    raise AssertionError(actual)


def recurrence(N):
    b, a = 4, 1
    u, v = 2, 1
    density_count = 0
    misses = []
    previous = 0
    for n in range(1, N+1):
        c, p, d = (b-a, b-3*a), (b, a), (2*b-a, b-2*a)
        e = 2*c[0]-c[1], c[0]-2*c[1]
        for (r, s), expected in zip((p, c, d, e), (1, -2, -3, 6)):
            assert r*r-4*r*s+s*s == expected
            if s > 0:
                assert direct((r, s)) == (formula((r, s), 1), formula((r, s), 2))
        assert b*c[1]-a*c[0] == 1
        if n > 1:
            cap_e = budget(formula(e, 1))[1]
            cap_p = budget(formula(p, 1))[1]
            cap_ii = budget(formula(c, 2))[1]
            assert cap_e >= cap_p-1
            density_count += int(cap_e < min(cap_p, cap_ii))
        for ell, root, even in ((2*n, c, 1), (2*n+1, p, 0)):
            current = formula(root, 1)
            assert previous < budget(current)[1]
            previous = budget(current)[1]
            u, v = 2*u+3*v, u+2*v
            # Lambda**ell is now u+v*sqrt(3).
            x, y = 2*u+3*v, u+2*v
            g1 = floor_gap(root[0], x << even, y << even, 12)
            q, r = u*(u*u+9*v*v), 3*v*(u*u+v*v)
            g2 = floor_gap(current[1][0], q << (7-even), r << (7-even), 12**3)
            if g1 or g2:
                misses.append([ell, g1, g2])
        b, a = 4*b-a, b
    return {"n_max": N, "ell_max": 2*N+1, "B_last": previous,
            "intermediate_wins": density_count, "exact_floor_discrepancies": misses}


def intervals():
    u, v = powers(1000)
    assert ge(u, v, 2**1899) and not ge(u, v, 2**1900)
    assert 2**1584 < 3**1000 < 2**1585
    sequence = [(2, 6), (3, 6), (3, 7), (4, 7), (4, 8), (4, 9), (5, 9)]
    records = []
    for A in (Q(1899, 1000), Q(19, 10)):
        cuts = [Q(0), A/2-Q(5, 6), Q(1, 3), (A-1)/2,
                (3-A)/2, Q(2, 3), A/2-Q(1, 6), Q(1)]
        c, alpha = (7-3*A)/2, (1+A)/2
        pieces = []
        for (l, r), (L, N) in zip(zip(cuts, cuts[1:]), sequence):
            assert l < r
            assert L == 2+floor(3*l+c) == 2+ceil(3*r+c)-1
            assert N == 5+floor(l+alpha)+floor(3*l) == 3+ceil(r+alpha)+ceil(3*r)
            pieces.extend((j-4*r, j-4*l) for j in range(L, N))
        assert len(pieces) == 27
        assert min(x for x, _ in pieces) == Q(14, 3)-2*A
        assert max(y for _, y in pieces) == Q(16, 3)
        records.append(pieces)
        for G in (Q(1584, 1000), Q(1585, 1000)):
            g, d = G/2, (1+3*A-3*G)/2
            assert 0 < g-(A-1)/2 < 1 and 0 < d < 1
            assert 0 < 1-g < d/3 < Q(1, 3) < (3-A)/2 < (1+d)/3 < Q(2, 3) < (2+d)/3 < 1
            assert 1-g+(A-1)/2-2*(1-d)/3 == Q(1, 6)+3*(A-G)/2
    assert len({min(range(27), key=lambda i: p[i][0]) for p in records}) == 1
    assert len({max(range(27), key=lambda i: p[i][1]) for p in records}) == 1

    def touch(p, i, j):
        return max(p[i][0], p[j][0]) <= min(p[i][1], p[j][1])

    reached = {0}
    edges = []
    for _ in range(26):
        i, j = next((i, j) for i in sorted(reached) for j in range(27)
                    if j not in reached and all(touch(p, i, j) for p in records))
        reached.add(j)
        edges.append([i, j])
    assert len(reached) == 27
    return {"floors": sequence, "intervals": len(reached), "joint_overlap_tree": edges}


def main():
    selected = [
        choose(height=2), choose(maximum_product=14), choose(bits=5),
        choose(height=1000), choose(height=140374, bits=25), choose(bits=25), choose(bits=39)
    ]
    assert selected[0] is None and selected[1:3] == start()[1:3]
    assert selected[3] == formula((11, 3), 2)
    assert selected[4] == formula((71, 19), 1)
    assert selected[5] == formula((56, 15), 1)
    assert selected[6] == formula((989, 265), 1)
    result = {"winding_frontier": HASH, "examples": selected, "constants": constants(),
              "finite": universe(10**6), "layers": recurrence(512), "affine": intervals()}
    print(json.dumps(result, sort_keys=True, indent=2))


if __name__ == "__main__":
    main()
