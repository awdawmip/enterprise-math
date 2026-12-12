"""Deterministic replay. Run with Python >= 3.10, without -O."""
from collections import Counter
from hashlib import sha1
from itertools import combinations, combinations_with_replacement, product
from math import comb, prod
from pathlib import Path
import json
import sys

from transport import circuits, dot, groups, histogram, margins, orient, stats, worst
from midpoint import midpoint

if not __debug__:
    raise RuntimeError("Run without -O")
HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[3]
SRC = ROOT / "src"
BASE = "b36e2a322699140654c306860a41bc0155fe938f"
PINS = {
    "brc_weighted.py": "3f205696709e847909958a153f8fe10d3f6b70f0",
    "brc_logarithm.py": "4732e5fc381ce613d240c4381ccbef03c27a69c7",
    "exact_arithmetic.py": "35ea95b0916494b83a92386e3e313928362dd79e",
}
for name, digest in PINS.items():
    raw = (SRC / "enterprise_math" / name).read_bytes()
    assert sha1(b"blob " + str(len(raw)).encode() + b"\0" + raw).hexdigest() == digest
sys.path.insert(0, str(SRC))
from enterprise_math.brc_weighted import CWM_ONE, CWM_ZERO, cwm_propagate, cwm_recoalesce


def complete(n, m):
    return list(product(range(n), range(n, n+m)))


def costs(n, m, edges):
    return [
        [1]*len(edges),
        [i*(j-n) for i, j in edges],
        [(2**i)*(j-n)**2 for i, j in edges],
        [int(i > 0)*(j-n) for i, j in edges],
        [((i+3)*(j+5)+i*i*j*7) % 11 - 5 for i, j in edges],
        [2**k*(-1)**k for k in range(len(edges))],
    ]


def test_graph(n, m, edges, widths, count):
    """Check suprema and each explicitly oriented binary restriction."""
    size = n+m
    profiles = costs(n, m, edges)
    cycles = list(circuits(size, edges))
    moves = [z for z, small in cycles if small]
    ones = (1,)*len(edges)
    binary = groups(size, edges, ones)
    expected = [worst(size, edges, w) for w in profiles]
    count["graphs"] += 1
    count["simple_cycles"] += len(cycles)
    count["chordless_cycles"] += len(moves)
    for w, bound in zip(profiles, expected):
        K = max((abs(dot(w, z)) for z in moves), default=0)
        assert K == bound["max_gap"]
        count["absolute_extremum"] += 1
        if K < max((abs(dot(w, z)) for z, _ in cycles), default=0):
            count["strict_against_all_cycles"] += 1
    binary_gcd = {}
    for margin, tables in binary.items():
        binary_gcd[margin] = [stats(dot(w, b) for b in tables)[1] for w in profiles]
    for up in widths:
        count["width_choices"] += 1
        for margin, tables in groups(size, edges, up).items():
            count["fibers"] += 1
            count["tables"] += len(tables)
            actual = []
            for w, bound in zip(profiles, expected):
                _, g, G, ratio = stats(dot(w, b) for b in tables)
                assert G <= bound["max_gap"] and ratio <= bound["max_ratio"]
                count["spectrum_comparisons"] += 1
                count["holey"] += int(ratio > 1)
                actual.append(g)
            if len(tables) == 1:
                continue
            old = set(tables)
            for b in tables:
                for z in moves:  # One sign. The opposite is the same unordered pair.
                    if tuple(x+d for x, d in zip(b, z)) not in old:
                        continue
                    a, cases = orient(size, edges, up, b, z)
                    count["chosen_arc"] += cases[0]
                    count["alternate_arc"] += cases[1]
                    count["bridge_arc"] += cases[2]
                    key = margins(size, edges, a)
                    assert binary_gcd[key] == actual
                    count["oriented_rectangles_or_longer"] += 1
                    delta = [x-y for x, y in zip(b, a)]
                    for other in binary[key]:
                        restored = tuple(x+y for x, y in zip(delta, other))
                        assert restored in old
                        count["lifted_tables"] += 1


def reduction():
    count = Counter()
    for n, m, maximum in [(2, 2, 3), (2, 3, 2), (3, 3, 1)]:
        all_cells = complete(n, m)
        for flags in product(range(2), repeat=n*m):
            edges = [e for e, present in zip(all_cells, flags) if present]
            widths = product(range(1, maximum+1), repeat=len(edges))
            test_graph(n, m, edges, widths, count)
    # Extra mixed bidirectional cases on a denser block and on a longer cycle.
    test_graph(3, 3, complete(3, 3), [(2,)*9, (2, 1, 2)*3], count)
    test_graph(4, 4, [(i, 4+(i+t) % 4) for i in range(4) for t in (0, 1)] + [(0, 6)],
               [(2,)*9, (1, 2, 1)*3], count)
    return count


def ap(values):
    x = sorted(set(values))
    return len(x) <= 2 or (len(x) == 3 and x[1]-x[0] == x[2]-x[1])


def criterion(a, b):
    return min(len(set(a)), len(set(b))) <= 1 or (
        min(len(set(a)), len(set(b))) == 2 and ap(a) and ap(b))


def complete_classification():
    result = []
    for n, m, up in [(2, 3, (1,)*6), (3, 3, (1,)*9), (3, 4, (1,)*12),
                     (3, 3, (1, 2, 1, 1, 2, 2, 1, 2, 1))]:
        edges = complete(n, m)
        fibers = groups(n+m, edges, up)
        multi = [f for f in fibers.values() if len(f) > 1]
        count = Counter()
        for left in combinations_with_replacement(range(4), n):
            for right in combinations_with_replacement(range(4), m):
                w = [left[i]*right[j-n] for i, j in edges]
                good = True
                for f in multi:
                    support, g, gap, ratio = stats(dot(w, b) for b in f)
                    if ratio > 1:
                        count["holey"] += 1
                        good = False
                    count["fibers_compared"] += 1
                assert good == criterion(left, right)
                count["profile_pairs"] += 1
                count["universal_for_widths"] += int(good)
        result.append(dict(count, shape=[n, m], widths=up, margins=len(fibers)))
    return result


def theta(lengths):
    """Orient graph edges row to column and retain path travel signs."""
    rows = {0}
    if not lengths[0] % 2:
        rows.add(1)
    n = 2
    edges = []
    paths = []
    for size in lengths:
        assert size >= 1 and (size-lengths[0]) % 2 == 0
        vertices = [0]+list(range(n, n+size-1))+[1]
        n += size-1
        rows.update(vertices[::2])
        path = []
        for step, (i, j) in enumerate(zip(vertices, vertices[1:])):
            path.append((len(edges), (-1)**step))
            edges.append((i, j) if step % 2 == 0 else (j, i))
        paths.append(path)
    assert len(edges) == len(set(edges))
    assert all(i in rows and j not in rows for i, j in edges)
    return n, edges, paths


def theta_classification():
    out = []
    for lengths in [(1, 3, 3), (1, 3, 3, 5), (2, 2, 2), (2, 2, 2, 2),
                    (3, 3, 3), (2, 4, 4)]:
        n, edges, paths = theta(lengths)
        count = Counter()
        for widths in [(1,)*len(edges), tuple(2 if i < 2 else 1 for i in range(len(edges)))]:
            fibers = groups(n, edges, widths)
            multi = [f for f in fibers.values() if len(f) > 1]
            # Every t is rank one: only source row 0 has profile 1.
            for t in product(range(4), repeat=len(paths)):
                w = [0]*len(edges)
                for weight, path in zip(t, paths):
                    w[path[0][0]] = weight
                visible = {abs(t[i]-t[j]) for i, j in combinations(range(len(paths)), 2)
                           if (1 not in lengths or 1 in (lengths[i], lengths[j])) and t[i] != t[j]}
                steps = set()
                good = True
                for f in multi:
                    a, g, gap, ratio = stats(dot(w, b) for b in f)
                    if g:
                        steps.add(g)
                    good &= ratio <= 1
                    count["fibers_compared"] += 1
                assert good == ap(t)
                if good:
                    assert steps == visible
                    count["universal_for_widths"] += 1
                count["profile_width_pairs"] += 1
        out.append(dict(count, lengths=lengths))
    return out

def path_example(a, q, end):
    """Force a shortest return of prescribed length by backward chords."""
    p = len(a)
    rows = (1, 0)+a
    cols = (2, 0, 1)+q
    n, m = len(rows), len(cols)
    assert len(q) == p-1+int(end < 2)
    # H,L,T,Z = 0,1,n,n+1. Endpoints H,L,T,Z indexed by 0,1,2,3.
    target = [0, 1, n, n+1][end]
    path = [n+2]
    for j in range(p):
        path.append(2+j)
        if j < len(q):
            path.append(n+3+j)
    path.append(target)
    order = {v: i for i, v in enumerate(path[:-1])}
    forward = set(zip(path, path[1:])) | {(0, n), (1, n+1)}
    b = []
    for i, j in complete(n, m):
        if (i, j) in forward:
            b.append(0)
        elif (j, i) in forward:
            b.append(1)
        elif i < 2 and j < n+2:
            b.append(1)
        elif i < 2:  # Q row -> external column
            b.append(0)
        elif j < n+2:  # Q column -> external row
            b.append(1)
        else:
            b.append(int(order[j] > order[i]))
    return rows, cols, tuple(b), len(path)-1


def bridges():
    counts = Counter()
    lengths = Counter()
    for p in range(1, 5):
        for end in range(4):
            for a in product(range(2), repeat=p):
                for q in product(range(3), repeat=p-1+int(end < 2)):
                    row, col, table, expected = path_example(a, q, end)
                    n, m = len(row), len(col)
                    other = tuple(1-t if k//m >= 2 or k % m >= 2 else t
                                  for k, t in enumerate(table))
                    for b in (table, other):
                        _, kind, length = midpoint(row, col, (1,)*len(b), b, 0, 1, n, n+1, n+2)
                        assert length == expected
                        counts[kind] += 1
                        lengths[length] += 1
    # Direct bridge in both orientations, and capacities allowing both.
    for x, y in product(range(3), repeat=2):
        if (x, y) in [(0, 0), (2, 2)]:
            continue
        b = (0, 2, x, 2, 0, y)
        _, kind, length = midpoint((1, 0), (2, 0, 1), (2,)*6, b, 0, 1, 2, 3, 4)
        assert kind == "direct"
        counts[kind] += 1
        lengths[length] += 1
    return {"construction": counts, "shortest_lengths": lengths}


def labeled():
    # Two rectangles sharing the edge (0,3). There is one mandatory unit
    # at (0,3), with its actual slot identity left free.
    n = 6
    edges = [(0, 3), (0, 4), (0, 5), (1, 3), (1, 4), (2, 3), (2, 5)]
    one = [1, 2, 2]
    two = [2, 3, 0]
    cost = [one[i]*two[j-3] for i, j in edges]
    low, up = (1, 0, 0, 0, 0, 0, 0), (3, 2, 2, 1, 2, 2, 2)
    target = (2, 1, 1, 2, 1, 1)
    h = histogram(n, edges, low, up, target, cost)
    # Independent enumeration of every subset of named slots.
    slots = [(e, r) for e, u in enumerate(up) for r in range(u)]
    matrices = {}
    carriers = Counter()
    chains = {}
    for selected in combinations(slots, sum(target[:3])):
        use = Counter(e for e, _ in selected)
        b = tuple(use[e] for e in range(len(edges)))
        if any(r < v for r, v in zip(b, low)) or margins(n, edges, b) != target:
            continue
        actual = set()
        state = CWM_ZERO
        for e, k in selected:
            i, j = edges[e]
            for p in range(one[i]):
                for r in range(two[j-3]):
                    label = ((i, p), (i, j, k), (j, r))
                    assert label not in actual
                    actual.add(label)
                    branch = cwm_propagate(cwm_propagate(CWM_ONE, CWM_ONE), CWM_ONE)
                    state = cwm_recoalesce(state, branch)
        value = len(actual)
        assert value == dot(cost, b) == state.count == state.total
        assert state.dominant == int(bool(value))
        carriers[value] += 1
        matrices[b] = value
        chains.setdefault(value, set()).add(frozenset(actual))
    tables = Counter(matrices.values())
    assert h == {k: (tables[k], carriers[k]) for k in tables}
    assert stats(tables) == ([9, 10, 12], 1, 2, 2)
    assert any(len(chains[k]) < carriers[k] for k in chains)
    # A carrier may have no composable chain.
    assert histogram(2, [(0, 1)], [0], [2], [1, 1], [0]) == {0: (1, 2)}
    assert histogram(2, [(0, 1)], [0], [2], [1, 2], [0]) == {}
    return {"counts": h, "distinct_chain_sets": {k: len(v) for k, v in chains.items()},
            "unit_branch_occurrences": sum(k*v for k, v in carriers.items()),
            "worst_for_graph": worst(n, edges, cost)}


def joint_blocks():
    # A theta bundle (1,3,3) and a complete 2x3 block share vertex 0.
    # Only that row has positive profile, equal to 1.
    n, edges, paths = theta((1, 3, 3))
    edges += list(product((0, n), (n+1, n+2, n+3)))
    n += 4
    chordless = [z for z, flag in circuits(n, edges) if flag]
    assert len(chordless) == 5
    count = Counter()
    for up in [(1,)*len(edges), (2,)+(1,)*(len(edges)-2)+(2,)]:
        multi = [f for f in groups(n, edges, up).values() if len(f) > 1]
        for t in [(0, 0, 0), (1, 0, 2), (0, 1, 2), (1, 0, 3), (0, 2, 4)]:
            for q in [(0, 0, 0), (0, 1, 1), (0, 1, 2), (0, 2, 2), (0, 3, 3), (0, 2, 4)]:
                costs = [0]*len(edges)
                for a, path in zip(t, paths):
                    costs[path[0][0]] = a
                costs[-6:-3] = q
                steps = {abs(dot(costs, z)) for z in chordless} - {0}
                base = min(steps, default=0)
                prediction = ap(t) and ap(q) and steps <= {base, 2*base}
                actual = True
                for f in multi:
                    _, _, _, ratio = stats(dot(costs, b) for b in f)
                    actual &= ratio <= 1
                    count["fibers_compared"] += 1
                assert prediction == actual
                count["predicted"] += 1
                count["gapless_for_widths"] += int(actual)
    return count


def dp_checks():
    n, m = 2, 3
    edges = complete(n, m)
    count = Counter()
    for i, w in enumerate(costs(n, m, edges)):
        for widths in [(1,)*6, (2, 0, 2, 1, 2, 1), (2,)*6]:
            low = tuple((i+2*j) % 3 for j in range(len(edges)))
            up = tuple(a+b for a, b in zip(low, widths))
            for tables in groups(n+m, edges, widths).values():
                matrices = Counter()
                slots = Counter()
                for x in tables:
                    b = tuple(a+y for a, y in zip(low, x))
                    d = dot(w, b)
                    matrices[d] += 1
                    slots[d] += prod(comb(u, r) for u, r in zip(up, b))
                t = margins(n+m, edges, b)
                h = histogram(n+m, edges, low, up, t, w)
                assert h == {d: (k, slots[d]) for d, k in matrices.items()}
                count["histograms"] += 1
                count["tables"] += len(tables)
    return count


def examples():
    left = (1, 0, 0, 1)
    right = (1, 0, 2, 0)
    full = complete(4, 4)
    small = [(0, 4), (0, 5), (1, 5), (1, 4), (0, 6), (2, 6), (2, 7), (3, 7), (3, 4)]
    sparse = []
    for shift in (0, 1):
        cost = [(left[i]+shift)*(right[j-4]+shift) for i, j in small]
        values = histogram(8, small, (0,)*9, (1,)*9, (1,)*8, cost)
        sparse.append(sorted(values))
    assert sparse == [[0, 1, 3], [9, 10, 12]]
    w = [left[i]*right[j-4] for i, j in full]
    bound = worst(8, full, w)
    assert bound["max_gap"] == 2 and bound["max_ratio"] == 1
    wt = [int(i >= 2 and j >= 6) for i, j in full]
    all_costs = [abs(dot(wt, z)) for z, _ in circuits(8, full)]
    K = worst(8, full, wt)["max_gap"]
    assert max(all_costs) == 2 and K == 1
    return {"all_cycles": max(all_costs), "chordless_only": K,
            "complete_max_ratio": bound["max_ratio"], "deletion": sparse}


def main():
    return {"pin": BASE, "binary_restrictions": reduction(),
            "complete_blocks": complete_classification(), "theta_blocks": theta_classification(),
            "joint_blocks": joint_blocks(), "bridge_checks": bridges(),
            "histogram_checks": dp_checks(), "slot_histogram": labeled(),
            "examples": examples()}


if __name__ == "__main__":
    print(json.dumps(main(), indent=2, sort_keys=True))
