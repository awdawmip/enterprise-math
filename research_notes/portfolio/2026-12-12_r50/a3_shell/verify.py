"""R50 A3 shell. Standard library only. Exact arithmetic, no network or local inputs."""
from collections import Counter
from functools import lru_cache
from itertools import combinations, permutations, product
from math import comb
from random import Random
import json

if not __debug__:
    raise RuntimeError("Run without -O so all checks are active.")

G = tuple(permutations(range(4)))
e = G[0]
h = (1, 0, 2, 3)
s = (0, 2, 1, 3)
H = (e, h)


def mul(a, b):
    return tuple(a[i] for i in b)


sign = {a: (-1)**sum(a[i] > a[j] for i, j in combinations(range(4), 2)) for a in G}
inv = {a: tuple(a.index(i) for i in range(4)) for a in G}


@lru_cache(None)
def rotate(a, x):
    return tuple(sign[a]*x[i] for i in inv[a])


@lru_cache(None)
def shell(r):
    return tuple((a, b, c, -a-b-c) for a, b, c in product(range(-r, r+1), repeat=3)
                 if max(abs(a), abs(b), abs(c), abs(a+b+c)) == r)


def group(*generators):
    K = {e}
    while True:
        L = K | {mul(a, b) for a in K for b in generators}
        if K == L:
            return frozenset(K)
        K = L


order = {a: len(group(a)) for a in G}


def target(r):
    return r, -r, 0, 0


def pointer(a, r):
    return rotate(inv[a], target(r))


@lru_cache(None)
def legal(p):
    r = max(map(abs, p))
    return tuple(a for a in G if rotate(a, p) == target(r))


def singleton(x):
    return frozenset((x,))


# Each layer is a point set. The complement of the color layers is implicit.
def marks(points):
    return tuple((singleton(x),) for x in points)


def image(a, layers):
    return tuple(frozenset(rotate(a, x) for x in layer) for layer in layers)


def move(f, a, M):
    return tuple(image(a, layers) if (1 << i) & M else layers
                 for i, layers in enumerate(f))


def routes(f, i, j, a, b, M, P):
    # Apply full upper action before restriction, restrict before lower action.
    high = move(f[:j], b, P)[:i]
    low = move(f[:i], a, M)
    return low, high


def witnesses(pair):
    low, high = pair
    return tuple(u for u, z in enumerate(H) if low == move(high, z, -1))


def mask(n, d):
    return ((1 << d)-1) << (n-d)


def regression():
    out = []
    for a in (s, e):
        pts = (target(1), pointer(a, 2), pointer(a, 3))
        low, high = routes(marks(pts), 2, 3, a, a, mask(2, 2), mask(3, 2))
        w = witnesses((low, high))
        assert mul(a, inv[a]) == e
        assert low == marks(((target(1) if a == e else (-1, 0, 1, 0)), target(2)))
        assert high == marks((target(1), target(2)))
        assert w == ((0, 1) if a == e else ())
        out.append(dict(input=pts, low=[next(iter(v[0])) for v in low],
                        high=[next(iter(v[0])) for v in high], allowed_bits=w))
    return out


def binary_tests(low, high):
    # Test singleton subsets, then an explicit separating two-point subset if needed.
    whole = {0, 1}
    seen = {}
    for a, b in zip(low, high):
        ok = {i for i, v in enumerate((b, rotate(h, b))) if v == a}
        if not ok:
            return False
        if len(ok) == 1:
            seen[next(iter(ok))] = a, b
        whole &= ok
        if not whole:
            x, y = seen[0]
            u, v = seen[1]
            assert len({y, rotate(h, y), v, rotate(h, v)}) == 4
            assert {x, u} != {y, v} and {x, u} != {rotate(h, y), rotate(h, v)}
            return False
    return True


def squares():
    counts = Counter()
    for n in range(1, 5):
        for d in range(1, n+1):
            # The origin is fixed by every map. Retain all positive-radius points.
            allpts = tuple(tuple(singleton(x) for x in shell(r)) for r in range(1, n+2))
            M, P = mask(n, d), mask(n+1, d)
            lows = {a: routes(allpts, n, n+1, a, e, M, P)[0] for a in G}
            highs = {b: routes(allpts, n, n+1, e, b, M, P)[1] for b in G}
            descends = {}
            for k, bitset in ((n, M), (n+1, P)):
                for a in G:
                    hg = move(move(allpts[:k], a, bitset), h, -1)
                    gh = move(move(allpts[:k], h, -1), a, bitset)
                    assert (hg == gh) == (mul(a, h) == mul(h, a))
                    descends[k, a] = hg == gh
            for a, b in product(G, repeat=2):
                low = [next(iter(S)) for layer in lows[a] for S in layer]
                high = [next(iter(S)) for layer in highs[b] for S in layer]
                assert len(low) == len(high) == sum(16*r*r+2 for r in range(1, n+1))
                labels = [e]*(n-d) + [a] + [mul(a, inv[b])]*(d-1)
                assert low == [rotate(z, x) for z, layer in zip(labels, highs[b])
                               for S in layer for x in S]
                raw, orbit = low == high, binary_tests(low, high)
                assert raw == (set(labels) == {e})
                assert orbit == (len(set(labels)) == 1 and labels[0] in H)
                counts.update(cases=1, raw=int(raw), output_orbit=int(orbit),
                              both_descend=int(descends[n, a] and descends[n+1, b]))
    assert counts["cases"] == 5760
    return counts


def chain_type(seq, masks):
    first = next((i for i, p in enumerate(seq) if p != target(i+1)), len(seq))
    if first == len(seq):
        return True
    return all(legal(seq[i]) == legal(seq[first]) and
               masks[i] == mask(i+1, i-first+1) for i in range(first, len(seq)))


def chains():
    @lru_cache(None)
    def pair_possible(seq, M, P):
        i = len(seq)-1
        f = marks(seq)
        return any(witnesses(routes(f, i, i+1, a, b, M, P))
                   for a, b in product(legal(seq[-2]), legal(seq[-1])))

    out = []
    for k in range(1, 5):
        allseq = [sorted({pointer(a, r) for a in G}) for r in range(1, k+1)]
        assert all(len(choices) == 12 for choices in allseq)
        supports = list(product(*(range(1 << i, 2 << i) for i in range(k))))
        checked = possible = 0
        for seq in product(*allseq):
            for masks in supports:
                ok = all(pair_possible(seq[:i+2], masks[i], masks[i+1])
                         for i in range(k-1))
                assert ok == chain_type(seq, masks)
                checked += 1
                if ok:
                    possible += 1
                    reps = [legal(p)[0] for p in seq]
                    for i in range(k-1):
                        for t in range(i+1):
                            z = [reps[b] if masks[b] & (1 << t) else e for b in (i, i+1)]
                            assert z[0] == z[1]
        out.append(dict(scales=k, tested=checked, possible=possible))
        pair_possible.cache_clear()
    for d in range(1, 13):
        n0 = d+2
        seq = [(0, r, -r, 0) if r < n0 else pointer(s, r) for r in range(1, n0+d+1)]
        for k in range(n0, n0+d):
            ok = pair_possible(tuple(seq[:k+1]), mask(k, d), mask(k+1, d))
            assert ok == (k < n0+d-1)
    return out


def stabilizer(layer):
    return frozenset(a for a in G if image(a, layer) == layer)


def canonical(a):
    return e if a in H else (a if sign[a] == -1 else mul(h, a))


def possible_bits(a, b, K):
    return tuple(w for w, z in enumerate(H) if mul(inv[b], mul(z, a)) in K)


def affine(v, rows):
    """Number of solutions and all index vectors for small independent tests."""
    pivots = {}
    for A, y in rows:
        assert A.bit_count() <= 2
        while A:
            k = A.bit_length()-1
            if k not in pivots:
                pivots[k] = A, y
                break
            B, z = pivots[k]
            A, y = A ^ B, y ^ z
        if not A and y:
            return set()
    sols = {x for x in range(1 << v)
            if all((x & A).bit_count() % 2 == y for A, y in pivots.values())}
    assert len(sols) == 1 << (v-len(pivots))
    return sols


def graph_check(f, reps, supports, edges, retained):
    """Zero-based scale indices. Compare the two projected systems to direct paths."""
    v = len(f)
    K = [stabilizer(layer) for layer in f]
    all_local = True
    constraints = {False: [], True: []}
    direct = {False: set(range(1 << v)), True: set(range(1 << v))}
    for i, j in edges:
        a, b, M, P = reps[i], reps[j], supports[i], supports[j]
        assert i < j and M & (1 << i) and P & (1 << j)
        table = {}
        for x, y in product(range(2), repeat=2):
            pair = routes(f, i+1, j+1, mul(H[x], a), mul(H[y], b), M, P)
            table[x, y] = witnesses(pair)
            if not x and not y:
                low, high = pair
        for raw in (False, True):
            direct[raw] = {z for z in direct[raw] if
                           (0 in table[(z >> i) & 1, (z >> j) & 1] if raw else
                            table[(z >> i) & 1, (z >> j) & 1])}
        rows = []
        for r in range(i+1):
            m, p = (M >> r) & 1, (P >> r) & 1
            bits = possible_bits(a if m else e, b if p else e, K[r])
            assert bits == witnesses(((low[r],), (high[r],)))
            if not bits:
                all_local = False
            elif len(bits) == 1:
                rows.append(((m << i) | (p << j), bits[0]))
        constraints[True].extend(rows)
        if rows:
            C, t = rows[0]
            constraints[False].extend((A ^ C, b0 ^ t) for A, b0 in rows[1:])
    for raw in (False, True):
        result = affine(v, constraints[raw]) if all_local else set()
        assert result == direct[raw]
    if retained:
        z = sum((a != canonical(a)) << i for i, a in enumerate(reps))
        assert (z in direct[True]) == all_local == bool(direct[False])
    return all_local, direct


def graphs():
    rng = Random(3342516)
    report = Counter()
    for case in range(600):
        n = 2 + case % 4
        uniform = rng.choice(G)
        reps = [rng.choice(G) if case % 3 == 0 else
                rng.choice((e, h, uniform, mul(h, uniform))) for _ in range(n)]
        supports = [rng.randrange(1 << i, 2 << i) for i in range(n)]
        if case % 6 == 1:
            reps = [rng.choice((uniform, mul(h, uniform))) for _ in range(n)]
            supports = [(2 << i)-1 for i in range(n)]
        edges = [pair for pair in combinations(range(n), 2) if rng.randrange(3)]
        if not edges:
            edges = [(0, n-1)]
        retained = case % 5 != 0
        f = []
        for i, a in enumerate(reps):
            p = pointer(a, i+1)
            layers = (singleton(p),) if retained or rng.randrange(3) else ()
            if rng.randrange(2):
                layers += (frozenset(rng.sample(shell(i+1), rng.randrange(1, 5))),)
            f.append(layers)
        local, outcomes = graph_check(tuple(f), reps, supports, edges, retained)
        report.update(cases=1, all_pointers_required=int(retained),
                      all_local=int(local), raw_exists=int(bool(outcomes[True])),
                      orbit_exists=int(bool(outcomes[False])))
    # Exhaust all possible K <= Stab(pointer) at one shell, all legal edge types.
    pointer_K = {frozenset((e,))} | {group(mul(inv[a], mul(h, a))) for a in G}
    for a, b, upper_active in product(G, G, range(2)):
        # Necessary and sufficient condition at the outer pointer alone.
        if rotate(b if upper_active else e, pointer(a, 1)) != target(1):
            continue
        for K, m, p in product(pointer_K, range(2), range(2)):
            local = possible_bits(a if m else e, b if p else e, K)
            A, B = canonical(a) if m else e, canonical(b) if p else e
            assert bool(local) == (mul(inv[B], A) in K)
            report.update(canonical_local=1)
    return report


def examples():
    g = mul(h, s)
    p = [(0, 1, -1, 0), pointer(g, 2), pointer(g, 3)]
    layers = list(marks(p))
    # Distinct singleton colors in upper coordinates. All other sites are blank.
    bad = sum(all(rotate(h, z) == z for z in triple)
              for triple in permutations(shell(2), 3))
    total = len(shell(2))*65*64
    assert total == 274560 and bad == 0
    layers[1] += tuple(map(singleton, shell(2)[:3]))
    results = {}

    def check(name, f, lower_depth, expected, with_pointers):
        n = len(f)-1
        reps = [legal(next(iter(layer[0])))[0] if len(layer[0]) == 1 else e
                for layer in f[:n-1]] + [g, g]
        supports = [1 << i for i in range(n-1)]+[mask(n, lower_depth), mask(n+1, 2)]
        local, direct = graph_check(tuple(f), reps, supports, [(n-1, n)], with_pointers)
        x = [z >> (n-1) for z in direct[False] if z % (1 << (n-1)) == 0]
        assert local and 0 not in x and len(x) == expected
        low, high = routes(f, n, n+1, g, g, *supports[-2:])
        results[name] = dict(local=[witnesses(((a,), (b,))) for a, b in zip(low, high)],
                             passing_masks=sorted(x))

    check("four_colors", layers, 2, 2, True)
    p = [(1, 0, -1, 0), (0, 2, -2, 0), pointer(g, 3), pointer(g, 4)]
    layers = list(marks(p))
    check("only_pointers", layers, 2, 2, True)
    layers[2] += (singleton(rotate(inv[g], (0, 3, -3, 0))),)
    check("extra_marker", layers, 2, 1, True)
    v = (2, -2, 1, -1)
    layers = list(marks([(0, 1, -1, 0), target(2), pointer(g, 3), pointer(g, 4)]))
    layers[1] = (frozenset(rotate(a, v) for a in group(g)),)
    assert stabilizer(layers[1]) == group(g)
    check("drop_pointer_2", layers, 3, 0, False)
    results["four_colorings"] = total
    return results


def subgroups():
    groups = {group()}
    todo = list(groups)
    while todo:
        K = todo.pop()
        for a in G:
            if a not in K:
                L = group(*K, a)
                if L not in groups:
                    groups.add(L)
                    todo.append(L)
    assert len(groups) == 30
    return sorted(groups, key=lambda K: (-len(K), sorted(K)))


def collision(groups):
    profiles = {}
    for K in groups:
        key = tuple(bool(possible_bits(a, b, K)) for a, b in product(G, repeat=2))
        profiles.setdefault(key, []).append(K)
    Alt = frozenset(a for a in G if sign[a] > 0)
    assert len(profiles) == 29
    assert [set(v) for v in profiles.values() if len(v) > 1] == [{Alt, frozenset(G)}]
    for r in range(2, 7):
        full = frozenset(rotate(a, target(r)) for a in G)
        half = frozenset(rotate(a, (r, -r, 1, -1)) for a in Alt)
        assert len(full) == len(half) == 12
        assert stabilizer((full,)) == frozenset(G)
        assert stabilizer((half,)) == Alt
        marker = ((singleton((0, 1, -1, 0)),),)
        for C in (full, half):
            low = marker + ((frozenset(rotate(h, z) for z in C),),)
            high = marker + ((C,),)
            assert bool(witnesses((low, high))) == (C == full)
    return dict(groups=len(groups), profiles=len(profiles), collision_orders=[12, 24])


@lru_cache(None)
def orbits(r, K):
    pts = set(shell(r))
    parts = []
    while pts:
        x = next(iter(pts))
        O = {rotate(a, x) for a in K}
        parts.append(tuple(sorted(O)))
        pts -= O
    return tuple(sorted(parts))


def blocks(r, a):
    b = mul(h, a)
    g = a if order[a] <= order[b] else b
    d, other = sorted((order[a], order[b]))
    L = group(a, h)
    T = Counter()
    for O in orbits(r, L):
        fixed = sum(rotate(g, z) == z for z in O) if d > 1 else 0
        assert (len(O)-fixed) % d == 0
        T[fixed, (len(O)-fixed)//d] += 1
    eps = int(r % 3 == 0)
    size, exceptions = {
        (1, 2): (2, {(0, 1): 2}),
        (2, 2): (4, {(2, 0): 1, (0, 1): 2}),
        (2, 3): (6, {(1, 1): 2, (0, 1): eps}),
        (2, 4): (8, {(2, 1): 1, (0, 1): 1, (0, 2): 1}),
        (3, 4): (24, {(0, 2): 1, (0, 4): 1, (2, 2): eps}),
    }[d, other]
    assert len(L) == size
    T.pop((0, size//d), 0)
    assert dict(T) == {k: v for k, v in exceptions.items() if v}


def multinomial(counts):
    value = 1
    n = 0
    for m in counts:
        n += m
        value *= comb(n, m)
    return value


@lru_cache(None)
def compositions(n, c):
    if c == 1:
        return ((n,),)
    return tuple((a,)+rest for a in range(n+1) for rest in compositions(n-a, c-1))


def orbit_poly(r, K, c):
    if len(K) == 1:
        return Counter({m: multinomial(m) for m in compositions(len(shell(r)), c)})
    current = Counter({(0,)*c: 1})
    for O in orbits(r, K):
        new = Counter()
        for m, v in current.items():
            for i in range(c):
                new[m[:i]+(m[i]+len(O),)+m[i+1:]] += v
        current = new
    return current


@lru_cache(None)
def formula(r, d, m):
    if d == 1:
        return multinomial(m)
    f = 2 if d != 3 or r % 3 == 0 else 0
    value = 0
    for j in compositions(f, len(m)):
        rem = [a-b for a, b in zip(m, j)]
        if min(rem) >= 0 and all(a % d == 0 for a in rem):
            value += multinomial(j)*multinomial([a//d for a in rem])
    assert bool(value) == (sum(a % d for a in m) <= f)
    return value


def brute_binary(groups, exact):
    # Every S1 binary coloring, indexed by an 18-bit mask. Split into two 9-bit words.
    points = shell(1)
    assert len(points) == 18
    tables = []
    for a in G:
        perm = [points.index(rotate(a, x)) for x in points]
        tables.append([[sum(1 << perm[shift+i] for i in range(9) if x & (1 << i))
                        for x in range(512)] for shift in (0, 9)])
    direct = Counter()
    for x in range(1 << len(points)):
        lo, hi = x & 511, x >> 9
        K = frozenset(a for a, (A, B) in zip(G, tables) if A[lo] | B[hi] == x)
        direct[K, (x.bit_count(), 18-x.bit_count())] += 1
    assert sum(direct.values()) == 262144
    assert all(direct[K, m] == exact[K][m] for K in groups for m in compositions(18, 2))
    return sum(direct.values())


def occupancy(groups):
    report = Counter()
    for r in range(1, 7):
        N = len(shell(r))
        assert N == 16*r*r+2
        for a in G:
            blocks(r, a)
            report.update(block_tables=1)
        for c in range(2, 5 if r == 1 else 4 if r <= 3 else 3):
            allm = compositions(N, c)
            F = {K: orbit_poly(r, K, c) for K in groups}
            exact = {}
            for K in groups:
                T = F[K].copy()
                for L, U in exact.items():
                    if K < L:
                        T.subtract(U)
                assert min(T.values()) >= 0
                exact[K] = +T
            assert sum(sum(T.values()) for T in exact.values()) == c**N
            if r == 1 and c == 2:
                report.update(binary_direct=brute_binary(groups, exact))
            report.update(inversion_layers=1)
            for a in G:
                A = F[group(a)]
                B = F[group(mul(h, a))]
                J = F[group(h, a)]
                for m in allm:
                    assert A[m] == formula(r, order[a], m)
                    assert 0 <= J[m] <= min(A[m], B[m])
                    if max(m) < N:
                        assert N*J[m] <= 3*(A[m]+B[m])
                        report.update(overlap_inequalities=1)
                    report.update(individual_counts=1)
            w = (0, 1, 3, 2)
            m = (2, N-2)+(0,)*(c-2)
            assert F[group(w)][m] == F[group(mul(h, w))][m] == N//2
            assert F[group(h, w)][m] == 3
            report.update(sharp_cases=1)
    return report


def main():
    groups = subgroups()
    out = dict(regression=regression(), squares=squares(), chains=chains(), graphs=graphs(),
               examples=examples(), subgroups=collision(groups), occupancy=occupancy(groups))
    print(json.dumps(out, indent=2, sort_keys=True))


if __name__ == "__main__":
    main()
