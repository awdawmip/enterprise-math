"""Canonical assignments and the forced-probe screen for twelve active blocks."""
from itertools import combinations


TRIPLES = (2, 3, 6, 7, 10, 11)
DIRECT = (1, 2, 4, 5, 6, 8, 9, 10)


def cases():
    options = {
        1: (2, 8, 10), 4: (2, 8, 10), 5: (2, 8, 10),
        8: (4, 6), 9: (4, 6), 10: (5, 7), 11: (5, 7),
        2: (1, 3, 9, 11), 3: (1, 3, 9, 11),
        6: (1, 3, 9, 11), 7: (1, 3, 9, 11),
    }
    for triple in TRIPLES:
        for t11 in range(3 + (triple == 11)):
            h = [
                0, 1, 1 + (triple == 2), 0, 1, 1, 1 + (triple == 6), 0,
                1, 1, 1 + (triple == 10), t11,
            ]
            a = [
                1, 1, 1, 0, 1, 1, 1, h[10] + t11 - 1,
                1, 1, 1, 2 + (triple == 11) - t11,
            ]
            h[7] = 2 + (triple == 7) - a[7]
            h[3] = 12 - sum(h)
            a[3] = 2 + (triple == 3) - h[3]
            if h[7] < 0 or h[3] < 1 or a[3] < 0:
                continue
            if sum(a) != 12 or sum(h) != 12:
                raise ValueError("bad totals")
            H = [3] + [i for i in range(1, 12) for _ in range(h[i] - (i == 3))]
            A = [0]
            remaining = a.copy()
            remaining[0] = 0

            def visit(i):
                if i == 12:
                    yield triple, H, A.copy()
                    return
                for g in options[H[i]]:
                    if not remaining[g] or (H[i] == H[i - 1] and A[-1] > g):
                        continue
                    remaining[g] -= 1
                    A.append(g)
                    yield from visit(i + 1)
                    A.pop()
                    remaining[g] += 1

            yield from visit(1)


def screen(triple, H, A):
    markers = {0: 0}
    for g in DIRECT:
        if g != triple:
            markers[g] = A.index(g)

    def labels(codes):
        return {i for i in range(1, 12) if H[i] in codes}

    forest_miss = labels((1, 2, 3, 5, 7, 10, 11))
    outside = labels((1, 2, 3))
    public_miss = labels((3, 6, 7, 9, 11))
    absent = {}
    for g, x in markers.items():
        if not g:
            continue
        j = H.index(g)
        if g in (1, 4, 5):
            M = public_miss | {0}
        elif g in (8, 9):
            M = forest_miss | {0}
        elif g == 10:
            M = outside | {0}
        else:
            M = set()
        if g in (4, 6):
            I = forest_miss | {x}
        elif g == 5:
            I = outside | {x}
        elif g in (2, 8, 10):
            I = public_miss.copy()
        else:
            I = set()
        if A[j] in markers and H[x] == A[j]:
            I.add(x)
        absent[g] = M, I

    def solves(g, query):
        if not g:
            return True
        M, I = absent[g]
        return query <= M or query <= I or query - {markers[g]} <= (M & I)

    for subset in combinations(markers, 3):
        query = {markers[g] for g in subset}
        if all(solves(g, query) for g in subset):
            return "triple_probe"

    edges = []
    if triple != 11 and H.count(11) == 2:
        edges.append((0, 11))
        for g, x in markers.items():
            if g and H[x] < 4:
                M, _ = absent[g]
                if {x, 0} <= M and labels((11,)) <= M:
                    return "two_bases"

    for u, v in combinations(markers, 2):
        query = {markers[u], markers[v]}
        if solves(u, query) and solves(v, query):
            edges.append((u, v))
    if any(set(e).isdisjoint(f) for e, f in combinations(edges, 2)):
        return "two_edges"
    return "cnf"
