"""Enumerate typed register maps on 3 observed and 3 hidden labels."""
from collections import Counter, defaultdict
from itertools import permutations, product
import json


def power(f, k):
    g = tuple(range(len(f)))
    for _ in range(k):
        g = tuple(f[i] for i in g)
    return g


def relabel(f, p):
    g = [0] * len(p)
    for i in range(len(f)):
        g[p[i]] = p[f[i]]
    return tuple(g)


def state(f, bits):
    return sum(((bits >> (j-1)) & 1) << (i-1) for i, j in enumerate(f) if i and j)


V = tuple(permutations(range(1, 4)))
H = tuple(permutations(range(4, 7)))
G = tuple((0,) + v + h for v in V for h in H)


def law(f, oriented=False):
    options = [f] if oriented else [f, power(f, 5)]
    return min(relabel(a, p) for a in options for p in G)


def valid(f):
    return power(f, 7) == f


def maps(g):
    assert g[0] == 0 and len(g) == 4 and valid(g)
    for hidden in product(range(7), repeat=3):
        f = g + hidden
        if valid(f):
            yield f


def visible():
    for tail in product(range(4), repeat=3):
        g = (0,) + tail
        if valid(g):
            yield g


def code(g):
    return "".join(str(i) for i in g[1:])


def onslice(g):
    return min(relabel(a, (0,) + v) for a in (g, power(g, 5)) for v in V)


def profile(f):
    q = power(f, 6)
    left = {i for i in range(4, 7) if q[i] == i}
    lengths = []
    while left:
        z = min(left)
        i = z
        length = 0
        while i in left:
            left.remove(i)
            i = f[i]
            length += 1
        assert i == z and 6 % length == 0
        lengths.append(str(length))
    return "".join(sorted(lengths)) or "-"


def preliminary():
    rows = {}
    for g in visible():
        if onslice(g) != g:
            continue
        counts = Counter()
        images = defaultdict(set)
        classes = set()
        for f in maps(g):
            kind = profile(f)
            counts[kind] += 1
            images[kind].add(code(law(f)))
            classes.add(code(law(f, True)))
        rows[code(g)] = [sum(counts.values()), len(classes), sum(map(len, images.values())),
                         {k: [n, len(images[k])] for k, n in sorted(counts.items())}]
    return rows


def compare(f, b):
    """A fibrewise conjugator, with no constraint on individual hidden bits."""
    assert f[:4] == b[:4] and profile(f) == profile(b)
    # Match the periodic hidden coordinate permutations.
    a6, b6 = power(f, 6), power(b, 6)
    for w in H:
        p = (0, 1, 2, 3) + w
        if all(p[b[i]] == f[p[i]] and a6[p[i]] == p[i]
               for i in range(4, 7) if b6[i] == i):
            break
    else:
        raise AssertionError("unmatched periodic part")
    phi = {}
    for x in range(64):
        if state(a6, x) == x:
            phi[x] = state(b6, state(p, x))
    assert len(set(phi.values())) == len(phi)
    periodic = len(phi)
    left, right = defaultdict(list), defaultdict(list)
    for x in range(64):
        if x not in phi:
            left[(x & 7, phi[state(f, x)])].append(x)
        if state(b6, x) != x:
            right[(x & 7, state(b, x))].append(x)
    assert left.keys() == right.keys()
    for k, xs in left.items():
        assert len(xs) == len(right[k])
        phi.update(zip(xs, right[k]))
    assert sorted(phi.values()) == list(range(64)) and phi[0] == 0
    assert all(phi[state(f, x)] == state(b, phi[x]) and phi[x] & 7 == x & 7 for x in range(64))
    return periodic


def fixed_signature(f):
    # Count fixed points of positive powers *on the zero slice*.
    return tuple(sum(state(power(f, k), x) == x for x in range(0, 64, 8)) for k in (1, 2, 3, 6))


def exhaustive():
    reps, sig = {}, {}
    oriented, both = set(), set()
    cells = defaultdict(set)
    allmaps, checks = 0, 0
    chiral = set()
    for g in visible():
        for f in maps(g):
            a = law(f, True)
            b = law(power(f, 5), True)
            if a != b:
                chiral.add(code(a))
            oriented.add(a)
            both.add(min(a, b))
            h = profile(f)
            key = (g, h)
            models = (onslice(g), h)
            cells[models].add(code(min(a, b)))
            reps.setdefault(key, f)
            assert sig.setdefault(h, fixed_signature(f)) == fixed_signature(f)
            size = compare(f, reps[key])
            assert size == 2**(sum(power(f, 6)[i] == i for i in range(1, 7)))
            allmaps += 1
            checks += 64
    assert len(set(sig.values())) == len(sig)
    assert (allmaps, len(oriented), len(both), len(cells)) == (3901, 256, 255, 77)
    best = max(map(len, cells.values()))
    return dict(visible=len(list(visible())), labelled=allmaps, oriented=len(oriented),
                up_to_inversion=len(both), chiral=sorted(chiral), signatures=sig,
                base_models=len(reps), conjugators=allmaps, state_checks=checks,
                coarse_classes=len(cells),
                largest={code(g)+"/"+h: sorted(v) for (g,h),v in cells.items() if len(v)==best})


def colour(g, i, j):
    """Single-output query design. A bit mask tests membership in a set."""
    t = sum(power(g,6)[i0] == i0 for i0 in (1,2,3))
    periodic = [l for l in (1,2,3) if power(g,6)[l] == l]
    if t != 1 or i != 4:
        return (periodic + [4,5,6]).index(j)+1 if j else 0
    return 0 if j == 0 else 1 if j in periodic else 2 if j == 4 else 3


def fixed(g):
    t = sum(power(g,6)[i] == i for i in (1,2,3))
    words = {}
    for f in maps(g):
        result = tuple(colour(g,i,power(f,3 if t==1 and i==4 else 1)[i]) for i in (4,5,6))
        assert words.setdefault(result,law(f)) == law(f)
    return len(words)


def same_game(g, h):
    """Equality of labelled classification problems upon relabelling target symbols."""
    c1 = [j for j in (1,2,3) if power(g,6)[j]==j]
    c2 = [j for j in (1,2,3) if power(h,6)[j]==j]
    if len(c1) != len(c2):
        return False
    ff = list(maps(g))
    for v in permutations(c2):
        sigma = {0:0,4:4,5:5,6:6,**dict(zip(c1,v))}
        target = [h+tuple(sigma[i] for i in f[4:]) for f in ff]
        if set(target) != set(maps(h)):
            continue
        def classes(items):
            d = {}
            return [d.setdefault(law(x),len(d)) for x in items]
        if classes(target) == classes(ff):
            return True
    return False


def equivalences():
    groups = {}
    for g in visible():
        if g != onslice(g):
            continue
        key = next((b for b in groups if same_game(g,b)),g)
        groups.setdefault(key,[]).append(code(g))
    return {code(g):names for g,names in groups.items()}


def run():
    return dict(census=exhaustive(),by_slice=preliminary(),games=equivalences(),
                fixed_transcripts={code(g):fixed(g) for g in visible() if g==onslice(g)})


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("enable assertions")
    print(json.dumps(run(),sort_keys=True,indent=2))
