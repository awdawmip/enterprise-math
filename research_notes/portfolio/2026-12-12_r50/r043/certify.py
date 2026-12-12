#!/usr/bin/env python3
"""Run the C7 certificates. Use python3 -B certify.py > replay.json."""
import json
from collections import Counter
from itertools import combinations

import link
from lattice import (O, check_coordinates, fcc, hcp, shell, shift,
                     symmetries)
from reduce import chain_of_cavities, examples, placements


def perimeter_nine(N):
    """Upper bounds on e(S), |S|=9, by maximum degree d."""
    L = N(O)
    W = shell(N, L) - {O}
    out = {}
    for d in range(9):
        best = 0
        for option in combinations(L, d):
            T = set(option)
            inside = sum(len(N(v) & T) for v in T)//2
            q = 8-d
            powers = sorted((len(N(y) & T) for y in W), reverse=True)
            contacts = d + inside + sum(powers[:q]) + q*(q-1)//2
            best = max(best, min(contacts, 9*d//2))
        out[d] = best
    assert max(out.values()) == 22
    return out


def canonical(N, group, P):
    """Only identify shapes via actual ambient automorphisms."""
    return min(tuple(sorted(f(q) for q in Q))
               for p in P for Q in [tuple(shift(N, p, v) for v in P)]
               for f in group)


def rigid_shells(N):
    group = tuple(symmetries(N))
    stage = {(O,)}
    rows = []
    for n in range(1, 9):
        following = set()
        edges = Counter()
        widths = []
        for P in sorted(stage):
            Q = set(P)
            e = sum(len(N(v) & Q) for v in P)//2
            edges[e] += 1
            H = tuple(sorted(shell(N, P)))
            widths.append(len(H))
            index = {v: i for i, v in enumerate(H)}
            adj = [set(index[y] for y in N(v) if y in index) for v in H]
            # placements also checks that H is connected.
            count = sum(1 for _ in placements(N, adj))
            if count != 1:
                raise AssertionError((N.__name__, P, count))
            if n < 8:
                for v in H:
                    e2 = e + len(N(v) & Q)
                    if n == 6 and e2 < 10 or n == 7 and e2 < 17:
                        continue
                    following.add(canonical(N, group, P + (v,)))
        rows.append(dict(n=n, templates=len(stage), edges=dict(edges),
                         shell_range=[min(widths), max(widths)]))
        stage = following
    return rows


def main():
    if not __debug__:
        raise RuntimeError("Do not disable Python assertions")
    out = {}
    for N in (fcc, hcp):
        check_coordinates(N)
        out[N.__name__] = dict(link=link.check(N),
                               state_decider=examples(N),
                               chains=chain_of_cavities(N),
                               nine_edge_cap=perimeter_nine(N),
                               rigid=rigid_shells(N))
    print(json.dumps(out, sort_keys=True, indent=2))


if __name__ == "__main__":
    main()
