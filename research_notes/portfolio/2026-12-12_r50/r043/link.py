"""Classify every root-link completion after forgetting Z--Z edges."""
from collections import Counter, defaultdict
from itertools import combinations

from lattice import O, connected, fcc, hcp, shell, symmetries


def bits(mask):
    return tuple(i for i in range(12) if mask >> i & 1)


def moved(mask, p):
    return sum(1 << p[i] for i in bits(mask))


def patterns(ad):
    """All I nonempty and all nonempty Z with I and Z separated."""
    for I in range(1, 4096):
        bad = I
        for i in bits(I):
            bad |= ad[i]
        allowed = 4095 ^ bad
        Z = allowed
        while Z:
            yield 4095 ^ I ^ Z, Z
            Z = (Z - 1) & allowed


def stripped(t, ad):
    A, Z = t
    active = bits(A | Z)
    keep = {i: ad[i] & (A if Z >> i & 1 else A | Z) for i in active}
    colors = {i: (Z >> i & 1, (keep[i] & A).bit_count(),
                  (keep[i] & Z).bit_count()) for i in active}
    return tuple(sorted(colors.values())), colors, keep


def isos(a, b):
    """All color-preserving bijections respecting edges and nonedges."""
    sig, C, E = a
    check, D, F = b
    if sig != check:
        return

    def walk(f, candidates):
        if not candidates:
            yield f
            return
        i = min(candidates, key=lambda u: len(candidates[u]))
        for j in candidates[i]:
            left = {u: tuple(v for v in domain if v != j and
                             (E[i] >> u & 1) == (F[j] >> v & 1))
                    for u, domain in candidates.items() if u != i}
            if all(left.values()):
                yield from walk(f | {i: j}, left)

    yield from walk({}, {i: tuple(j for j in D if C[i] == D[j]) for i in C})


def cavity(N, V, t):
    A, Z = t
    X = {V[i] for i in bits(Z)}
    Y = {V[i] for i in bits(A)}
    I = N(O) - X - Y
    omega = {O} | X | Y | shell(N, X)
    C = shell(N, omega)
    F = {y for y in omega if N(y) & C}
    assert connected(N, C) and connected(N, omega)
    assert N(O) & C == I and N(O) & F == Y and omega-F == X
    L = sum(len(N(z) & (F-{O})) for z in X)
    J = L + sum(len(N(z) & X) for z in X)//2
    assert (L, J) == (57, 67)
    return dict(A=A, Z=Z, occupied=len(C), omega=len(omega), frontier=len(F))


def exceptional(N, V, t, maps, autos, ad):
    """Count extensions and sharpen the bit trigger by distance-two masks."""
    A, Z = t
    assert N is hcp and A in (154, 158) and (4095 ^ A ^ Z) == 1
    assert len(maps) == 2
    swap = tuple(8 if i == 6 else 6 if i == 8 else i for i in range(12))
    for f in maps:
        assert any(moved(A, p) == A and moved(Z, p) == Z and
                   all(f[i] == p[swap[i]] for i in f) for p in autos)
    both = A | Z
    farther = shell(N, N(O)) - {O}
    counts = Counter(sum(1 << i for i in bits(both) if V[i] in N(y))
                     for y in farther)
    asymmetric = {mask: n for mask, n in counts.items()
                  if moved(mask, swap) != mask}
    singletons = {mask: n for mask, n in asymmetric.items()
                  if moved(mask, swap) in counts}
    assert singletons == {1 << 6: 2, 1 << 8: 2}
    forbidden = set(asymmetric) - set(singletons)
    cost = sum(counts[m] * (m & Z).bit_count() for m in forbidden)
    e2 = sum((ad[i] & Z).bit_count() for i in bits(Z))
    return dict(A=A, Z=Z, bad=len(maps), forbidden=sorted(forbidden),
                surviving_asymmetric=sorted(singletons),
                bit_trigger_L_bound=11*Z.bit_count()-e2-cost)


def check(N):
    V = sorted(N(O))
    ad = [sum(1 << j for j, b in enumerate(V) if b in N(a)) for a in V]
    assert all(n.bit_count() == 4 for n in ad)
    autos = [tuple(V.index(f(x)) for x in V) for f in symmetries(N)]
    assert len(set(autos)) == (48 if N is fcc else 12)
    seen, reps = set(), []
    by_z = Counter()
    for A, Z in patterns(ad):
        t = (A, Z)
        by_z[Z.bit_count()] += 1
        if t not in seen:
            reps.append(t)
            seen.update((moved(A, p), moved(Z, p)) for p in autos)
    assert len(seen) == sum(by_z.values())
    buckets = defaultdict(list)
    checks = maps = bad_count = 0
    exceptions, peaks = [], []
    max_bounds = defaultdict(lambda: [0, 0])
    for t in reps:
        A, Z = t
        z = Z.bit_count()
        e2 = sum((ad[i] & Z).bit_count() for i in bits(Z))
        bounds = 11*z - e2, 11*z - e2//2
        max_bounds[z] = [max(x, y) for x, y in zip(max_bounds[z], bounds)]
        if bounds == (57, 67):
            peaks.append(cavity(N, V, t))
        s = stripped(t, ad)
        buckets[s[0]].append((t, s))
        for other, u in buckets[s[0]]:
            checks += 1
            bad = []
            for f in isos(s, u):
                maps += 1
                if any((ad[i] >> j & 1) != (ad[f[i]] >> f[j] & 1)
                       for i, j in combinations(bits(Z), 2)):
                    bad.append(f)
                    bad_count += 1
            if bad:
                assert t == other
                exceptions.append(exceptional(N, V, t, bad, autos, ad))
    assert set(by_z) == set(range(1, 8))
    assert all(L <= 57 and J <= 67 for L, J in max_bounds.values()) and peaks
    assert bad_count == (0 if N is fcc else 4)
    return dict(patterns=sum(by_z.values()), by_z=dict(by_z),
                orbit_representatives=len(reps), signature_buckets=len(buckets),
                pairs=checks, maps=maps, bad=bad_count,
                exceptions=exceptions, maxima_L_J=dict(max_bounds),
                maximizing_cavities=peaks)
