"""Independent direct adjacency, shadow, prefix and coordinate checks."""
import json
from collections import Counter
from itertools import combinations_with_replacement
from math import comb

from coordinates import rank, select
from spine import H, Q, V, pointwise, tail


def N(m, k):
    return comb(m+k-1, m-1)


def vectors(path, m):
    return [tuple(u.count(i+1) for i in range(m)) for u in path]


def transfer(v, i, j):
    out = list(v)
    out[i] -= 1
    out[j] += 1
    return tuple(out)


def widths(path, m, k, key, stats):
    """Enumerate every graph edge once. Also check all lower dimensions."""
    assert len(path) == N(m, k)
    assert len(set(path)) == len(path)
    assert all(len(x) == k and 1 <= x[0] and x[-1] <= m and
               list(x) == sorted(x) for x in path)
    rows = vectors(path, m)
    assert all(sum(abs(a-b) for a, b in zip(v, w)) == 2
               for v, w in zip(rows, rows[1:]))
    positions = {v: r for r, v in enumerate(rows)}
    widths_by_dimension = [0]*(m+1)
    edges = 0
    for r, v in enumerate(rows):
        assert r < N(path[r][-1], k)
        for i, count in enumerate(v):
            if not count:
                continue
            for j in range(i+1, m):
                t = positions[transfer(v, i, j)]
                d = max(path[r][-1], path[t][-1])
                widths_by_dimension[d] = max(widths_by_dimension[d], abs(r-t))
                edges += 1
    for i in range(2, m+1):
        widths_by_dimension[i] = max(widths_by_dimension[i-1],
                                     widths_by_dimension[i])
    assert edges == comb(m, 2)*N(m, k-1)
    stats[key+"_orders"] += 1
    stats[key+"_vertices"] += len(path)
    stats[key+"_edges"] += edges
    return widths_by_dimension


def check_coordinates(stats):
    for m in range(1, 9):
        for kind, path in (["H", H], ["Q", Q], ["V", V]):
            if kind != "H" and m < 3:
                continue
            previous = {}
            for d in range(9):
                if kind == "V" and d == 0:
                    continue
                words = path(m, d)
                assert set(words) == set(combinations_with_replacement(range(1, m+1), d))
                assert len(words) == N(m, d)
                rows = vectors(words, m)
                for r, v in enumerate(rows):
                    assert rank(kind, v) == r and select(kind, m, d, r) == v
                    stats["rank_select_pairs"] += 1
                    if r:
                        assert sum(abs(x-y) for x, y in zip(v, rows[r-1])) == 2
                    if kind == "V":
                        continue
                    for i, c in enumerate(v):
                        if c:
                            u = list(v)
                            u[i] -= 1
                            old = previous[tuple(u)]
                            assert old <= r
                            if kind == "H" and i == m-1 and m >= 2:
                                assert old < r
                            stats["shadow_pairs"] += 1
                previous = {v: r for r, v in enumerate(rows)}
    for m, d in [(3, 10**20), (7, 10**18+3), (17, 10**12)]:
        total = N(m, d)
        for kind in "HQV":
            for r in [0, 1, d, d+1, total//3, total//2, total-d-1, total-1]:
                v = select(kind, m, d, r)
                assert all(x >= 0 for x in v) and sum(v) == d and len(v) == m
                assert rank(kind, v) == r
                stats["large_rank_select"] += 1


def main():
    if not __debug__:
        raise RuntimeError("Run with assertions enabled")
    stats = Counter()
    check_coordinates(stats)
    points, schedules = {}, {}
    for k in range(1, 9):
        W = widths(H(9, k), 9, k, "uniform", stats)
        assert W[2] == 1
        for m in range(3, 10):
            assert W[m] == N(m-1, k)+k-1
        if k >= 2:
            measures = []
            for m in range(4, 10):
                P = widths(pointwise(m, k), m, k, "point", stats)
                assert P[m] == N(m-1, k)
                assert P[m-1] == N(m-1, k)-1
                measures.append(P[m])
            points[k] = measures
    for k in range(3, 9):
        m = k+3
        schedules[k] = {}
        for joint in [False, True]:
            key = "joint" if joint else "early"
            b = k if joint and k == 4 else k+1
            W = widths(tail(m, k, uniform=joint), m, k, key, stats)
            slack = [W[i]-N(i-1, k) for i in range(2, m+1)]
            assert W[b] == N(b-1, k) + (k-1 if joint else 0)
            assert all(W[i] == N(i-1, k)+1 for i in range(b+1, m+1))
            if joint:
                assert max(slack) == k-1
            schedules[k][key] = slack
    forced = [(2, 2, 3), (1, 2, 3), (1, 1, 3)]
    rest = set(combinations_with_replacement(range(1, 4), 3))
    rest = {w for w in rest if 3 in w and w not in forced}
    assert rest == {(1, 3, 3), (2, 3, 3), (3, 3, 3)}
    print(json.dumps(dict(point_widths_m4_to_m9=points,
                          slack_m2_to_k_plus_3=schedules, checks=dict(stats)),
                     indent=2, sort_keys=True))


if __name__ == "__main__":
    main()
