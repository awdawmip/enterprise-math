"""Expand small parameter sets. Compare full stable packets and kernel automorphisms."""
from itertools import combinations_with_replacement
import json
from runpy import run_path

from count import collisions
from scan import K
from replay import PACKET, ROOT


def lengths(sides, d, reverse=False):
    labels = {}
    for s, (a, b, c) in enumerate(sides):
        if s and reverse:
            b, c = c, b
        h = 7*s
        for i in range(3):
            p = h+1+i
            labels[h, p] = a
            labels[p, h+4+i] = b
            labels[p, h+4+(i+1) % 3] = c
    for i in range(3):
        labels[4+i, 11+i] = d
    return labels


def expand(labels):
    m = 14
    edges = []
    for (i, j), length in labels.items():
        chain = [i] + list(range(m, m+length-1)) + [j]
        edges.extend(zip(chain, chain[1:]))
        m += length-1
    return m, edges


def act(labels, perm):
    return {tuple(sorted((perm[i], perm[j]))): v for (i, j), v in labels.items()}


def abelian(group):
    return all(p[q[i]] == q[p[i]] for p in group for q in group for i in range(14))


def run():
    observer = run_path(str(ROOT / PACKET))
    g = tuple(lengths(((1, 1, 2),)*2, 1))
    group = tuple(K.maps(g, (0,)*14, g, (0,)*14))
    assert len(group) == 12
    results = []
    for j in range(5):
        sides = [(u+1, v+1, v+w+2)
                 for u in range(j+1) for v in range(j//2+1) for w in range(j+1)
                 if u+2*v+w <= j]
        packets = set()
        matching = 0
        for x, y in combinations_with_replacement(sides, 2):
            d = 9+j-sum(x)-sum(y)
            if d < 1:
                continue
            equal = x == y
            matching += equal
            first = lengths((x, y), d)
            second = lengths((x, y), d, True)
            assert not any(act(first, p) == second for p in group)
            values = []
            for reverse, labels in enumerate((first, second)):
                aut = [p for p in group if act(labels, p) == labels]
                assert len(aut) == (6 if equal else 3)
                assert abelian(aut) == (not equal or not reverse)
                n, edges = expand(labels)
                assert n == 20+3*j
                adj = observer["adj_from_edges"](n, edges)
                assert observer["connected"](adj)
                assert sorted(row.bit_count() for row in adj) == [2]*(n-14) + [3]*14
                values.append(observer["stable_packet"](adj)[2])
            assert values[0] == values[1] and values[0] not in packets
            packets.add(values[0])
        assert collisions(20+3*j) == (len(packets), matching)
        results.append({"n": 20+3*j, "different_pair_packets": len(packets),
                        "C6_vs_S3": matching, "graphs_compared": 2*len(packets)})
    return {"kernel_vertex_group_order": len(group), "families": results}


if __name__ == "__main__":
    print(json.dumps(run(), indent=2))
