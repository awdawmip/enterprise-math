"""Exact fixed-state C7 decider for a connected finite weighted frontier.

Input to solve(N, adj, weights, root): adj[i] is a set on range(len(adj)).
No network libraries, ambient ball cutoff or heuristic isomorphism tests.
"""
from itertools import product
from sys import getrecursionlimit, setrecursionlimit

from lattice import O, extreme_step, fcc, hcp, height, symmetries


def placements(N, adj):
    """One orbit representative under translation and the explicit subgroup."""
    left = set(range(len(adj)))
    rank = [(len(a), sum(len(adj[j] & a) for j in a), i)
            for i, a in enumerate(adj)]
    order = []
    while left:
        i = max(left, key=lambda u: (len(adj[u]-left), rank[u]))
        if order and adj[i] <= left:
            raise ValueError("F must be connected")
        left.remove(i)
        order.append(i)
    pre = [tuple(j for j in range(i) if order[j] in adj[u])
           for i, u in enumerate(order)]
    non = [tuple(j for j in range(i) if order[j] not in adj[u])
           for i, u in enumerate(order)]

    def visit(pts, group):
        i = len(pts)
        if i == len(order):
            placement = [None] * i
            for j, v in enumerate(order):
                placement[v] = pts[j]
            yield tuple(placement)
            return
        choices = N(pts[pre[i][0]])
        for j in pre[i][1:]:
            choices = choices & N(pts[j])
        for x in sorted(choices):
            if x in pts or any(x in N(pts[j]) for j in non[i]):
                continue
            if len(group) > 1:
                if any(f(x) < x for f in group):
                    continue
                sub = tuple(f for f in group if f(x) == x)
            else:
                sub = group
            yield from visit(pts+(x,), sub)

    yield from visit((O,), tuple(symmetries(N)))


def grid(N, p):
    a, b, c = p
    return p if N is hcp else ((a+b-c)//2, (a+c-b)//2, (b+c-a)//2)


def native(N, p):
    i, j, k = p
    return p if N is hcp else (i+j, i+k, j+k)


def profile(N, pts, weights, root):
    """Return the realized new sites, or None for an impossible placement."""
    y = max(range(len(pts)), key=lambda i: height(N, pts[i]))
    if weights[y] != 1 and weights[y] < 6:
        return None
    F = set(pts)
    coords = tuple(zip(*(grid(N, v) for v in F)))
    spans = [range(min(col)-2, max(col)+3) for col in coords]
    box = {native(N, q) for q in product(*spans)}
    ambient = box - F
    corner = native(N, tuple(s.start for s in spans))
    p = corner if weights[y] >= 6 else tuple(
        a-b for a, b in zip(pts[y], extreme_step(N)))
    if p not in ambient:
        return None
    P = {p}
    fringe = [p]
    while fringe:
        v = fringe.pop()
        new = (N(v) & ambient) - P
        fringe.extend(new)
        P.update(new)
    if (corner in P) != (weights[y] >= 6):
        return None
    if any(len(N(v) & P) != w for v, w in zip(pts, weights)):
        return None
    return tuple(sorted(N(pts[root]) - F - P))


def marked(N, pts, Z, weights, root):
    """Two colored graphs: marked extension for profile orbits, raw successor."""
    old = len(pts)
    Q = pts + Z
    adj = [set(j for j, y in enumerate(Q) if y in N(x)) for x in Q]
    marks = [(0, i == root, w) for i, w in enumerate(weights)]
    marks += [(1, False, 1)] * len(Z)
    keep = [i for i in range(len(Q)) if i != root]
    result = [set(j for j, v in enumerate(keep) if v in adj[i]) for i in keep]
    colors = [weights[i] + int(i in adj[root]) if i < old else 1
              for i in keep]
    return (adj, marks), (result, colors)


def equivalent(a, b):
    G, weights = a
    H, other = b
    if len(G) != len(H):
        return False

    def keys(graph, colors):
        return [(colors[i], tuple(sorted(colors[j] for j in group)))
                for i, group in enumerate(graph)]

    A = keys(G, weights)
    B = keys(H, other)
    if sorted(A) != sorted(B):
        return False

    def walk(choices):
        if not choices:
            return True
        i = min(choices, key=lambda v: len(choices[v]))
        for j in choices[i]:
            smaller = {v: tuple(u for u in allowed if u != j and
                                ((v in G[i]) == (u in H[j])))
                       for v, allowed in choices.items() if v != i}
            if all(smaller.values()) and walk(smaller):
                return True
        return False

    return walk({i: tuple(j for j in range(len(H)) if a == B[j])
                 for i, a in enumerate(A)})


def solve(N, adj, weights, root):
    """Record a representative placement for every distinct completion orbit."""
    n = len(adj)
    assert len(weights) == n and 0 <= root < n
    assert all(1 <= w <= 12 for w in weights)
    assert all(0 <= j < n and i != j and i in adj[j]
               for i, row in enumerate(adj) for j in row)
    setrecursionlimit(max(getrecursionlimit(), 3*n + 200))
    valid = examined = 0
    orbits, outcomes, witnesses = [], [], []
    for pts in placements(N, adj):
        examined += 1
        Z = profile(N, pts, weights, root)
        if Z is None:
            continue
        valid += 1
        assert len(Z) == 12 - weights[root] - len(adj[root])
        ext, successor = marked(N, pts, Z, weights, root)
        if any(equivalent(ext, old) for old in orbits):
            continue
        orbits.append(ext)
        for j, old in enumerate(outcomes):
            if equivalent(successor, old):
                break
        else:
            j = len(outcomes)
            outcomes.append(successor)
        witnesses.append(dict(frontier=pts, new=Z, outcome=j))
    return dict(placements=examined, valid=valid, orbits=len(orbits),
                outcomes=len(outcomes), witnesses=witnesses)


def examples(N):
    V = tuple(sorted(N(O)))
    e = extreme_step(N)
    root = V.index(e)
    shell = [set(j for j, v in enumerate(V) if v in N(u)) for u in V]
    examples = {}
    for w in [1, 2, 7]:
        ans = solve(N, shell, [w]*12, root)
        assert ans['outcomes'] == int(w != 2)
        ans.pop('witnesses')
        examples[f'link_weight_{w}'] = ans
    chain = V + tuple(tuple(t*i for i in e) for t in (2, 3))
    adj = [set(j for j, v in enumerate(chain) if v in N(u)) for u in chain]
    weights = [12 - len(row) - int(i < 12) for i, row in enumerate(adj)]
    ans = solve(N, adj, weights, root)
    assert ans['outcomes'] == ans['orbits'] == 1 and ans['valid'] > 1
    ans.pop('witnesses')
    examples['chain'] = ans
    return examples


def chain_of_cavities(N):
    """The four finite neighborhoods needed for arbitrary length."""
    from lattice import connected, shell
    e = extreme_step(N)

    def point(i):
        return tuple(i*v for v in e)

    lengths = []
    for n in range(1, 5):
        centers = {point(4*i) for i in range(n)}
        parts = [{point(4*i)} | N(point(4*i)) |
                 ({point(4*i+2)} if i < n-1 else set()) for i in range(n)]
        omega = set().union(*parts)
        layers = [shell(N, P)-omega for P in parts]
        C = shell(N, omega)
        assert all(connected(N, layer) for layer in layers)
        assert all(len(a & b) == 4 for a, b in zip(layers, layers[1:]))
        assert connected(N, C) and connected(N, omega)
        assert {v for v in omega if not N(v) & C} == centers
        lengths.append(dict(centers=n, occupied=len(C), omega=len(omega)))
    return lengths
