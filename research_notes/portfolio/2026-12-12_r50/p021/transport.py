"""Exact finite transportation supports, width-one reduction, and labeled-slot DP.

The matrices here have abstract integer entries. Edges are (row, column) with
disjoint vertex names. Signed arc costs are differences of endpoint counts.
"""
from collections import defaultdict
from itertools import product
from math import comb, gcd


def margins(n, edges, table):
    out = [0]*n
    for (i, j), a in zip(edges, table, strict=True):
        out[i] += a
        out[j] += a
    return tuple(out)


def groups(n, edges, widths):
    out = defaultdict(list)
    for b in product(*(range(t+1) for t in widths)):
        out[margins(n, edges, b)].append(b)
    return dict(out)


def dot(a, b):
    return sum(x*y for x, y in zip(a, b, strict=True))


def stats(values):
    support = sorted(set(values))
    gaps = [b-a for a, b in zip(support, support[1:])]
    g = gcd(*gaps)
    G = max(gaps, default=0)
    return support, g, G, G//g if g else 0


def worst(n, edges, weights):
    """Exact suprema over all positive finite widths AND all feasible margins."""
    assert len(edges) == len(weights) == len(set(edges))
    assert not {u for u, _ in edges} & {v for _, v in edges}
    absolute = relative = 0
    for key, fiber in groups(n, edges, [1]*len(edges)).items():
        a, g, gap, ratio = stats(dot(weights, b) for b in fiber)
        if gap >= absolute:
            abs_witness = (key, a)
            absolute = gap
        if ratio >= relative:
            rel_witness = (key, a, g)
            relative = ratio
    return {"max_gap": absolute, "max_ratio": relative, "all_gapless": relative <= 1,
            "gap_at": abs_witness, "ratio_at": rel_witness}


def circuits(n, edges):
    """One sign per simple cycle. Yield its vector and the chordless indicator."""
    graph = [[] for _ in range(n)]
    for t, (i, j) in enumerate(edges):
        graph[i].append((j, t, 1))
        graph[j].append((i, t, -1))
    z = [0]*len(edges)

    def walk(path):
        for v, t, sign in graph[path[-1]]:
            if v == path[0] and len(path) >= 4 and path[1] < path[-1]:
                z[t] = sign
                internal = sum(i in path and j in path for i, j in edges)
                yield tuple(z), internal == len(path)
                z[t] = 0
            elif v > path[0] and v not in path:
                z[t] = sign
                yield from walk(path + (v,))
                z[t] = 0

    for start in range(n):
        yield from walk((start,))


def reachable(adj, i, j):
    seen = {i}
    q = [i]
    for u in q:
        for v in adj[u]:
            if v not in seen:
                q.append(v)
                seen.add(v)
    return j in seen


def orient(n, edges, widths, b, z):
    """Keep the directed move z, return its binary anchor and deletion counts."""
    adj = [set() for _ in range(n)]
    for (i, j), u, x, d in zip(edges, widths, b, z, strict=True):
        assert 0 <= x <= u and 0 <= x+d <= u
        if x < u:
            adj[i].add(j)
        if x > 0:
            adj[j].add(i)
    forced = alternate = bridge = 0
    for chosen in (True, False):
        for (i, j), d in zip(edges, z, strict=True):
            if bool(d) != chosen or j not in adj[i] or i not in adj[j]:
                continue
            adj[i].remove(j)
            adj[j].remove(i)
            if chosen:
                # Reinstate the chosen direction. There is an alternative
                # path for the discarded reverse arc along the rest of z.
                if d < 0:
                    i, j = j, i
                assert reachable(adj, j, i)
                adj[i].add(j)
                forced += 1
            elif reachable(adj, i, j):
                adj[j].add(i)
                alternate += 1
            elif reachable(adj, j, i):
                adj[i].add(j)
                alternate += 1
            else:
                adj[i].add(j)
                bridge += 1
    assert all((j in adj[i]) != (i in adj[j]) for i, j in edges)
    binary = tuple(int(i in adj[j]) for i, j in edges)
    assert all(x+d in (0, 1) for x, d in zip(binary, z, strict=True))
    return binary, (forced, alternate, bridge)


def histogram(n, edges, low, up, target, weights):
    """Map cost to (matrix count, optional labeled-slot carrier count).

    target includes both row and column sums. Retaining the full margin tuple
    simplifies the code. At every cut only its boundary coordinates vary.
    """
    assert len(edges) == len(low) == len(up) == len(weights)
    assert len(target) == n and all(0 <= a <= b for a, b in zip(low, up))
    left = list(margins(n, edges, low))
    right = list(margins(n, edges, up))
    if any(not a <= x <= b for a, b, x in zip(left, right, target)):
        return {}
    states = {(tuple(target), 0): (1, 1)}
    for (i, j), a, b, w in zip(edges, low, up, weights):
        for v in (i, j):
            left[v] -= a
            right[v] -= b
        after = {}
        for (rest, degree), (num, slots) in states.items():
            lo = max(a, rest[i]-right[i], rest[j]-right[j])
            hi = min(b, rest[i]-left[i], rest[j]-left[j])
            for r in range(lo, hi+1):
                remain = list(rest)
                remain[i] -= r
                remain[j] -= r
                key = (tuple(remain), degree+w*r)
                m, h = after.get(key, (0, 0))
                after[key] = (m+num, h+slots*comb(b, r))
        states = after
    assert all(not any(rest) for rest, _ in states)
    return {degree: counts for (_, degree), counts in states.items()}
