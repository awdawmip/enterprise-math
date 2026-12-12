#!/usr/bin/env python3
"""Exact Q30 collision on n=20. The two ternary indices are read modulo 3."""
from hashlib import sha256
import json
from pathlib import Path
from runpy import run_path

ROOT = Path(__file__).resolve().parents[4]
SOURCE = "87fb95d4d1d7cce27a8745a3a62ca604acd7e3aa"
PACKET = ("research_checks/P000_PHILOSOPHY_FIRST_RETURN_PROFILE_ITERATED_"
          "REFINEMENT_FRONTIER_CHECK_20260831.py")
PIN = {PACKET: "e0c6ce8d79fa4e725c89d0f7132c67d01ed48d47933a53c8f1aea45c3213fb14"}


def check(ok, reason):
    if not ok:
        raise ValueError(reason)


def graph(sign, extra=0):
    """Each terminal-to-terminal path has 1 + extra edges."""
    n = 20 + 3*extra
    edges = []
    for side, shift in enumerate((1, sign)):
        hub = 7*side
        for i in range(3):
            spoke = hub+1+i
            port = hub+4+i
            middle = 14+3*side+i
            other_port = hub+4+(i+shift) % 3
            edges.extend(((hub, spoke), (spoke, port), (spoke, middle), (middle, other_port)))
    for i in range(3):
        path = [4+i] + list(range(20+extra*i, 20+extra*(i+1))) + [11+i]
        edges.extend(zip(path, path[1:]))
    edges = sorted(tuple(sorted(edge)) for edge in edges)
    check(len(set(edges)) == len(edges) == n+7, "simple graph edge count")
    return n, edges


def graph6(adj):
    n = len(adj)
    check(n <= 62, "short graph6")
    bits = "".join(str(adj[v] >> u & 1) for v in range(n) for u in range(v))
    bits += "0" * (-len(bits) % 6)
    return chr(63+n) + "".join(chr(63+int(bits[j:j+6], 2)) for j in range(0, len(bits), 6))


def check_pair(frozen, extra):
    records, graphs, packets = [], [], []
    for sign in (1, -1):
        n, edges = graph(sign, extra)
        adj = frozen["adj_from_edges"](n, edges)
        check(frozen["connected"](adj), "connectivity")
        check(sorted(row.bit_count() for row in adj) == [2]*(n-14) + [3]*14, "degrees")
        root, colors, packet, stable = frozen["stable_packet"](adj)
        graphs.append(adj)
        packets.append(packet)
        record = dict(sign=sign, graph6=graph6(adj), stabilization=stable)
        if not extra:
            record.update(adjacency=[[v for v in range(n) if row >> v & 1] for row in adj],
                          final_colors=colors,
                          root_profiles_3_through_n=root)
        records.append(record)
    check(packets[0] == packets[1], "exact packet equality")
    # Retain only the degree constraint. With the fixed vertex order, this
    # backtracks directly on adjacency and nonadjacency of corresponding pairs.
    zero = (0,)*n
    check(not frozen["isomorphic"](*graphs, zero, zero, zero, zero), "nonisomorphism")
    initial, layers, final = packets[0]
    return dict(n=n, representatives=records, equal_packet=True, isomorphic=False,
                initial_legend=initial if not extra else len(initial),
                refinements=layers if not extra else len(layers), sorted_final=final)


if __name__ == "__main__":
    check(sha256((ROOT / PACKET).read_bytes()).hexdigest() == PIN[PACKET], "observer drift")
    observer = run_path(str(ROOT / PACKET))
    result = dict(source_revision=SOURCE, observer=PACKET, observer_sha256=PIN[PACKET],
                  witness=check_pair(observer, 0))
    print(json.dumps(result, indent=2))
