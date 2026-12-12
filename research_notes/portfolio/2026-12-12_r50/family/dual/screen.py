"""Probe savings implied by the first-response labels themselves."""
from itertools import combinations
from orbits import DIRECT


def screen(n, k, mode, H, A):
    tight = n == k + 1
    sizes = [H.count(g) + A.count(g) + int(g == 0) for g in range(12)]
    binary = [g for g in range(12) if sizes[g] == 2]

    def labels(codes):
        return {i for i, h in enumerate(H) if i and h in codes}

    away_q = {0} if mode != "Q" else set()
    both_exit = {1} if mode == "C" else set()
    forest_miss = labels((1, 2, 3, 5, 7, 10, 11))
    outside = labels((1, 2, 3))
    public_miss = labels((3, 6, 7, 9, 11, 12))
    markers = {0: 0}
    for g in DIRECT:
        if g in binary and g in A:
            markers[g] = A.index(g)

    if tight:
        for g, required in [(1, 2), (4, 8), (5, 10)]:
            if g in markers and H[markers[g]] != required:
                return "source"
        if mode != "Q":
            for g, allowed in [(8, (4,)), (9, (6,)), (10, (4, 5)), (11, (6, 7))]:
                if g in binary and not any(
                    a == g and (h in allowed or (h == 12 and mode == "R"))
                    for h, a in zip(H, A)
                ):
                    return "physical"

    absent = {}
    for g, x in markers.items():
        if not g:
            continue
        j = H.index(g)
        if g in (1, 4, 5):
            M = public_miss | {0}
        elif g in (8, 9):
            M = forest_miss | away_q
        elif g == 10:
            M = outside | away_q
        else:
            M = both_exit | ({0} if g == 6 and mode == "Q" else set())
        if g in (4, 5, 6):
            I = (outside if g == 5 else forest_miss) | ({x} if H[x] != 12 else set())
        elif g in (2, 8, 10):
            if H[x] in (1, 4, 5):
                I = public_miss.copy()
            else:
                I = labels((6, 7, 9, 11)) | both_exit
        else:
            I = both_exit.copy()
        if H[x] == A[j] and A[j] in markers:
            I.add(x)
        absent[g] = M, I

    def solves(g, query):
        if not g:
            return True
        M, I = absent[g]
        return query <= M or query <= I or query - {markers[g]} <= (M & I)

    if not tight:
        for triple in combinations(markers, 3):
            query = {markers[g] for g in triple}
            if all(solves(g, query) for g in triple):
                return "triple_probe"

    edges = []
    if mode != "Q":
        for g in (8, 9, 10, 11):
            if g in binary and H.count(g) == 2:
                edges.append((0, g))
                for w, x in markers.items():
                    if w and H[x] < 4 and ({x, 0} | labels((g,))) <= absent[w][0]:
                        return "two_bases"
    for u, v in combinations(markers, 2):
        query = {markers[u], markers[v]}
        if solves(u, query) and solves(v, query):
            if tight:
                return "pair"
            edges.append((u, v))
    if any(set(e).isdisjoint(f) for e, f in combinations(edges, 2)):
        return "two_edges"
    return "cnf"
