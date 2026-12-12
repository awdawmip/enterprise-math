#!/usr/bin/env python3
"""All lengths, bounded branch count. See kernels.md for the finite reduction."""
import argparse
from collections import Counter, defaultdict
from functools import cache
from hashlib import sha256
from itertools import combinations, permutations, product
import json
from math import comb, factorial, gcd, prod

from replay import (
    CWM_ONE, CWM_ZERO, PIN, SOURCE, brc_evaluate_division, check, cwm_dict,
    cwm_edge, cwm_recoalesce, division,
)


def unit_steps(r):
    """One positive branch per undirected cycle, indexed by its edge set."""
    state = CWM_ZERO
    ans = []
    for j in range((1 << (1 + r//2))-1):
        nxt = cwm_recoalesce(state, CWM_ONE)
        check(state.count == j and nxt.count == nxt.total == j+1 and nxt.dominant == 1,
              "branch transition")
        ans.append(nxt.count)
        state = nxt
    return ans


def all_cycles(g, r):
    """Edge indices distinguish parallel edges. Include loops and digons."""
    incidence = [[] for _ in range(r)]
    for e, (i, j) in enumerate(g):
        incidence[i].append((j, e))
        incidence[j].append((i, e))
    support = set()

    def extend(start, v, seen, mask):
        for w, e in incidence[v]:
            bit = 1 << e
            if mask & bit:
                continue
            if w == start:
                support.add(mask | bit)
            elif w > start and not (seen >> w & 1):
                extend(start, w, seen | (1 << w), mask | bit)

    for start in range(r):
        extend(start, start, 1 << start, 0)
    return [tuple(e for e in range(len(g)) if mask >> e & 1) for mask in sorted(support)]


def statistics(g, r, step):
    branch, edge = [0]*r, [0]*len(g)
    for cycle in all_cycles(g, r):
        support = set()
        for e in cycle:
            edge[e] = step[edge[e]]
            support.update(g[e])
        for v in support:
            branch[v] = step[branch[v]]
    return tuple((branch[i], (i, i) in g) for i in range(r)), tuple(edge)


def maps(g, color, h, target):
    """All vertex bijections preserving the vertex names and adjacency multiplicities."""
    r = len(color)
    a = [[0]*r for _ in color]
    b = [[0]*r for _ in color]
    for matrix, edges in ((a, g), (b, h)):
        for i, j in edges:
            matrix[i][j] += 1
            matrix[j][i] += 1
    cand = [[j for j in range(r) if color[i] == target[j] and a[i][i] == b[j][j]]
            for i in range(r)]
    order = sorted(range(r), key=lambda i: len(cand[i]))
    p = [-1]*r

    def extend(k):
        if k == r:
            yield tuple(p)
            return
        v = order[k]
        for w in cand[v]:
            if w in p:
                continue
            if any(a[i][v] != b[p[i]][w] for i in order[:k]):
                continue
            p[v] = w
            yield from extend(k+1)
            p[v] = -1

    return extend(0)


def expansions(r, smaller):
    if r == 2:
        yield ((0, 0), (0, 1), (1, 1))
        yield ((0, 1), (0, 1), (0, 1))
        return
    a, b = r-2, r-1
    for h, _, _ in smaller:
        seen = set()

        def emit(old, new):
            g = tuple(sorted(old + new))
            if g not in seen:
                seen.add(g)
                yield g

        has_loop = any(u == v for u, v in h)
        for e, (u, v) in enumerate(h):
            old = h[:e] + h[e+1:]
            yield from emit(old, ((u, a), (v, a), (a, b), (b, b)))
            if not any(i == j for i, j in old):
                yield from emit(old, ((u, a), (a, b), (a, b), (v, b)))
            if has_loop:
                continue
            for f in range(e+1, len(h)):
                x, y = h[f]
                old = h[:e] + h[e+1:f] + h[f+1:]
                if len(set(old)) == len(old):
                    yield from emit(old, ((u, a), (v, a), (x, b), (y, b), (a, b)))


def generate(r, smaller, step):
    """The independent pairing mass below also checks completeness."""
    seen = defaultdict(list)
    kernels = []
    raw = 0
    for g in expansions(r, smaller):
        raw += 1
        c, edge = statistics(g, r, step)
        key = tuple(sorted(c)), tuple(sorted(edge))
        if any(next(maps(g, c, h, d), None) for h, d in seen[key]):
            continue
        seen[key].append((g, c))
        kernels.append((g, c, edge))
    return raw, kernels


def all_pairings(r):
    return prod(range(1, 3*r, 2))


@cache
def connected_pairings(r):
    return all_pairings(r) - sum(
        comb(r-1, k-1) * connected_pairings(k) * all_pairings(r-k)
        for k in range(2, r, 2)
    )


def coverage(r, kernels):
    mass = CWM_ZERO
    symmetry = Counter()
    colors = Counter()
    actions = []
    raw = sha256()
    numerator = factorial(r) * 6**r
    for g, c, edge in kernels:
        check(Counter(x for pair in g for x in pair) == {v: 3 for v in range(r)}, "degrees")
        reached = {0}
        for _ in range(r):
            for u, v in g:
                if u in reached or v in reached:
                    reached.update((u, v))
        check(len(reached) == r and all(u <= v for u, v in g), "kernel graph")
        aut = tuple(maps(g, c, g, c))
        actions.append(aut)
        loops = sum(i == j for i, j in g)
        divisor = len(aut) * 2**loops * prod(factorial(k) for k in Counter(g).values())
        trace = brc_evaluate_division(division(numerator, divisor))
        check(trace.remainder == 0 and trace.reconstruct() == numerator
              and trace.collapsed_numerator == numerator, "pairing orbit")
        mass = cwm_recoalesce(mass, cwm_edge(trace.quotient))
        symmetry[divisor] += 1
        colors[loops] += 1
        raw.update((json.dumps((g, c, edge, divisor), separators=(",", ":")) + "\n").encode())
    check(mass.count == len(kernels) and mass.total == connected_pairings(r), "coverage")
    return actions, dict(vertex_stub_cwm=cwm_dict(mass), paired_target=connected_pairings(r),
                         orbit_denominator_frequencies=sorted(symmetry.items()),
                         kernels_by_loop_count=sorted(colors.items()),
                         ordered_kernel_digest=raw.hexdigest())


def compress(values, canonical=False):
    if canonical:
        rank = {x: i for i, x in enumerate(sorted(set(values)))}
    else:
        rank = {}
    return tuple(rank.setdefault(x, len(rank)) for x in values)


def stable(colors, neighbors, canonical=False):
    old = compress(colors, canonical)
    while True:
        data = [(x, tuple(sorted(old[j] for j in row))) for x, row in zip(old, neighbors)]
        nxt = compress(data, canonical)
        if nxt == old:
            return old
        old = nxt


def equitable(g, colors):
    """Enumerate all non-discrete equitable partitions refining the known flags."""
    r = len(colors)
    nb = [[] for _ in colors]
    for i, j in g:
        nb[i].append(j)
        nb[j].append(i)
    coarse = stable(colors, nb)
    possible = [(i, j) for i, j in combinations(range(r), 2) if coarse[i] == coarse[j]]
    if not possible:
        return
    seen = set()

    def join(p, pairs):
        tmp = list(p)
        for i, j in pairs:
            if coarse[i] != coarse[j]:
                return
            x, y = tmp[i], tmp[j]
            if x != y:
                tmp = [x if c == y else c for c in tmp]
        nxt = compress(tmp)
        if nxt not in seen:
            yield from visit(nxt)

    def visit(p):
        seen.add(p)
        roots = tuple(p.index(k) for k in range(max(p)+1))
        rows = tuple(tuple(sorted(p[j] for j in row)) for row in nb)
        for i in range(r):
            j = roots[p[i]]
            if rows[i] != rows[j]:
                # Every coarser equitable target admits one of these six bijections.
                for opposite in permutations(nb[j]):
                    yield from join(p, zip(nb[i], opposite))
                return
        if len(roots) < r:
            data = tuple((p.count(k), colors[v]) for k, v in enumerate(roots))
            yield p, data, tuple(rows[v] for v in roots)
        for i, j in possible:
            if p[i] != p[j]:
                yield from join(p, [(i, j)])

    yield from visit(tuple(range(r)))


def normalized(p, data, nb):
    """Retain all minimizers, including permutations not lifted by kernel automorphisms."""
    groups = defaultdict(list)
    for i, x in enumerate(stable(data, nb, canonical=True)):
        groups[x].append(i)
    best, names = None, []
    for blocks in product(*(permutations(groups[x]) for x in sorted(groups))):
        order = sum(blocks, ())
        rename = {j: i for i, j in enumerate(order)}
        key = tuple((data[i], tuple(sorted(rename[j] for j in nb[i]))) for i in order)
        if best is None or key < best:
            best, names = key, []
        if key == best:
            names.append(tuple(rename[x] for x in p))
    return best, names


def factors(g, block):
    degree = Counter(v for e in block for v in g[e])
    d = gcd(*degree.values())
    edges = tuple(block)

    def matching(options, left):
        if not left:
            yield ()
            return
        first = min(left)
        for e in options:
            u, v = g[e]
            if u != v and first in (u, v) and u in left and v in left:
                for rest in matching(options, left-{u, v}):
                    yield (e,) + rest

    yield (edges,)
    if d == 1:
        return
    check(d in (2, 3) and set(degree.values()) == {d}, "regular split")
    for m in matching(edges, set(degree)):
        rest = tuple(e for e in edges if e not in m)
        if d == 2:
            yield m, rest
        else:
            yield rest, m
            for second in matching(rest, set(degree)):
                third = tuple(e for e in rest if e not in second)
                yield m, second, third


def assignments(g, p):
    groups = defaultdict(list)
    for e, (u, v) in enumerate(g):
        groups[tuple(sorted((p[u], p[v])))].append(e)
    for choice in product(*(factors(g, groups[k]) for k in sorted(groups))):
        sizes = tuple(tuple(map(len, block)) for block in choice)
        ids = tuple(group for block in choice for group in block)
        yield sizes, ids


def direct_labels(g, labels, a, h, other, b, sizes):
    """A label with inconsistent interior cycle counts must have length one."""
    direct = set()
    pos = 0
    for block in sizes:
        first = pos
        for size in block:
            left, right = a[pos], b[pos]
            check(len(left) == len(right) == size, "token size")
            flags = {labels[e] for e in left} | {other[e] for e in right}
            if len(flags) > 1:
                if any(i in direct for i in range(first, pos)):
                    return None
                for edges, part in ((g, left), (h, right)):
                    if any(edges[e][0] == edges[e][1] for e in part):
                        return None
                    if len({edges[e] for e in part}) != len(part):
                        return None
                direct.add(pos)
            pos += 1
    check(pos == len(a) == len(b), "all tokens")
    return direct


def merge_direct(groups, direct):
    if not direct:
        return groups
    kept = tuple(row for i, row in enumerate(groups) if i not in direct)
    merged = tuple(e for i in sorted(direct) for e in groups[i])
    return kept + (merged,)


def named(g, groups, lengths, p):
    """A multiset of endpoint pairs and lengths. Vertex names have already been used."""
    return tuple(sorted((min(p[g[e][0]], p[g[e][1]]), max(p[g[e][0]], p[g[e][1]]), x)
                        for part, x in zip(groups, lengths) for e in part))


def canonical(g, groups, colors, actions):
    """Deduplicate decorated representatives, preserving the aligned class names."""
    def image(p):
        names = [0]*len(p)
        for i, j in enumerate(p):
            names[j] = colors[i]
        return tuple(names), named(g, groups, range(len(groups)), p)
    return min(image(p) for p in actions)


def forms(groups, cycles):
    return tuple(tuple(sum(e in cycle for e in row) for row in groups) for cycle in cycles)


def powers(values, degree):
    return sum(sum((j+1)*x for j, x in enumerate(row))**degree for row in values)


def unit_rows(m):
    return tuple(tuple(int(i == j) for j in range(m)) for i in range(m))


def difference(u, v):
    return tuple(x-y for x, y in zip(u, v))


def totals(rows):
    return tuple(map(sum, zip(*rows)))


def project(basis, v):
    return tuple(sum(x*y for x, y in zip(v, column)) for column in zip(*basis))


def eliminate(basis, f):
    """Restrict to f.x=0 and multiply all remaining forms by a common positive integer."""
    j = next(i for i, x in enumerate(f) if x)
    if f[j] < 0:
        f = tuple(-x for x in f)
    return tuple(tuple(f[j]*y - row[j]*x for x, y in zip(f, row)) for row in basis)


def quadratic_quotient(left, right, i, j):
    """Try exact division of a second-moment difference by x_i - x_j."""
    n = len(left[0])
    h = [0]*n
    h[i], h[j] = 1, -1
    cols = list(zip(*left)), list(zip(*right))

    def bilinear(k, l):
        a, b = cols
        return (sum(x*y for x, y in zip(a[k], a[l]))
                - sum(x*y for x, y in zip(b[k], b[l])))

    q = [2*bilinear(i, k) for k in range(n)]
    q[i] = bilinear(i, i)
    q[j] = -bilinear(j, j)
    if not any(q):
        return None
    for k in range(n):
        for l in range(k, n):
            if 2*bilinear(k, l) != h[k]*q[l] + h[l]*q[k]:
                return None
    return tuple(q)


def symbolic(g, h, ca, cb, a, b, actions, report):
    """Necessary equalities only. A surviving unresolved branch is a hard failure."""
    r, m = len(ca), len(a)
    check(len(cb) == r and len(b) == m, "diagram size")
    left_cycles, right_cycles = all_cycles(g, r), all_cycles(h, r)
    if len(left_cycles) != len(right_cycles):
        report["different_cycle_totals"] += 1
        return True
    left, right = forms(a, left_cycles), forms(b, right_cycles)
    identity = range(r)

    def iso(lengths):
        ref = named(g, a, lengths, identity)
        return any(ref == named(h, b, lengths, p) for p in actions)

    if iso(range(m)):
        report["forced_direct_isomorphism"] += 1
        return True

    # For each pair, identifying just these variables gives a length-preserving
    # isomorphism for all remaining variables. Hence x_i-x_j divides every
    # homogeneous difference of global cycle-length power sums.
    factors = []
    for i, j in combinations(range(m), 2):
        ids = list(range(m))
        ids[i] = j
        if iso(ids):
            factors.append((i, j))
    degree = len(factors)
    if degree and powers(left, degree) != powers(right, degree):
        report[f"power_{degree}"] += 1
        return True

    equations = [(left, right)]
    ref = {}
    for graph, cycles, rows, colors in ((g, left_cycles, left, ca), (h, right_cycles, right, cb)):
        for v, color in enumerate(colors):
            support = [row for cycle, row in zip(cycles, rows) if any(v in graph[e] for e in cycle)]
            if color in ref:
                equations.append((ref[color], support))
            else:
                ref[color] = support

    residual = []
    linear = set()
    for first, second in equations:
        u, v = Counter(first), Counter(second)
        x, y = list((u-v).elements()), list((v-u).elements())
        if len(x) != len(y):
            report["different_root_totals"] += 1
            return True
        if x:
            residual.append((x, y))
            moment = difference(totals(x), totals(y))
            if any(moment):
                linear.add(moment)
            for i, j in factors:
                q = quadratic_quotient(x, y, i, j)
                if q:
                    linear.add(q)
                    report["quadratic_relations"] += 1
    ordered = sorted(linear)

    @cache
    def visit(basis):
        report["subspaces"] += 1
        if any(max(row) <= 0 for row in basis):
            report["positivity"] += 1
            return True
        if iso(basis):
            report["projected_isomorphism"] += 1
            return True
        for row in ordered:
            f = project(basis, row)
            if not any(f):
                continue
            if min(f)*max(f) >= 0:
                report["one_sided_equation"] += 1
                return True
            return visit(eliminate(basis, f))

        memo = {}

        def image(v):
            if v not in memo:
                memo[v] = project(basis, v)
            return memo[v]

        candidates = []
        for x, y in residual:
            u, v = Counter(map(image, x)), Counter(map(image, y))
            if u != v:
                l, t = u-v, v-u
                candidates.append((len(l)*len(t), l, t))
        if not candidates:
            return False

        # A single uncancelled form must meet some opposing one. Choose a
        # small branch set, then exhaust it. Other equations remain active.
        candidates.sort(key=lambda t: t[0])
        chosen = None
        for _, u, v in candidates[:3]:
            for l, t in ((u, v), (v, u)):
                for form in l:
                    opts = set()
                    for other in t:
                        f = difference(form, other)
                        if min(f) < 0 < max(f):
                            opts.add(f)
                        if chosen is not None and len(opts) >= len(chosen):
                            break
                    if chosen is None or len(opts) < len(chosen):
                        chosen = opts
                        if not opts:
                            report["unmatchable_form"] += 1
                            return True
                        if len(opts) == 1:
                            return visit(eliminate(basis, next(iter(opts))))
        return all(visit(eliminate(basis, f)) for f in sorted(chosen))

    return visit(unit_rows(m))


def two_halves(g, groups):
    """Recognize precisely the template of collision.md by symbolic labels."""
    if len(g) != 21 or len(set(g)) != 21 or any(i == j for i, j in g):
        return None
    squares = {e for cycle in all_cycles(g, 14) if len(cycle) == 4 for e in cycle}
    cut = sorted(set(range(21))-squares)
    if len(cut) != 3 or len({v for e in cut for v in g[e]}) != 6:
        return None
    labels = {g[e]: k for k, part in enumerate(groups) for e in part}
    links = {labels[g[e]] for e in cut}
    if len(links) != 1:
        return None
    nb = [set() for _ in range(14)]
    for e in squares:
        i, j = g[e]
        nb[i].add(j)
        nb[j].add(i)
    side = {0}
    for _ in range(14):
        side = side.union(*(nb[v] for v in side))
    if len(side) != 7 or any((u in side) == (v in side) for u, v in (g[e] for e in cut)):
        return None

    def edge_id(i, j):
        return labels[min(i, j), max(i, j)]

    data, rotations = [], []
    for vertices in (side, set(range(14))-side):
        ports = [next(v for v in g[e] if v in vertices) for e in cut]
        regular = vertices - set(ports)
        hubs = [v for v in regular if not (nb[v] & set(ports))]
        if len(hubs) != 1:
            return None
        hub = hubs[0]
        spokes = regular - {hub}
        if nb[hub] != spokes:
            return None
        center = {edge_id(hub, u) for u in spokes}
        if len(center) != 1:
            return None
        palette = set()
        rotation = {}
        for u in spokes:
            terminals = nb[u] - {hub}
            if len(terminals) != 2 or not terminals.issubset(ports):
                return None
            (x, i), (y, j) = sorted((edge_id(u, v), ports.index(v)) for v in terminals)
            if x == y:
                return None
            palette.add((x, y))
            rotation[i] = j
        if len(palette) != 1 or len(rotation) != 3 or len(set(rotation.values())) != 3:
            return None
        data.append((next(iter(center)), *next(iter(palette))))
        rotations.append(tuple(rotation[i] for i in range(3)))
    return (next(iter(links)), *data), rotations[0] == rotations[1]


def exceptional(g, a, b):
    left, right = two_halves(g, a), two_halves(g, b)
    if not left or not right:
        return False
    return left[0] == right[0] and left[1] != right[1]


def prove(r, kernels, actions):
    quotients = defaultdict(list)
    stats, report = Counter(), Counter()
    for i, (g, colors, _) in enumerate(kernels):
        for p, data, nb in equitable(g, colors):
            stats["non_discrete_partitions"] += 1
            key, alignments = normalized(p, data, nb)
            for c in alignments:
                stats["alignments"] += 1
                if not any(i == j and any(all(c[v] == d[perm[v]] for v in range(r))
                                          for perm in actions[i])
                           for j, d in quotients[key]):
                    quotients[key].append((i, c))
    stats["unweighted_quotients"] = len(quotients)
    stats["multiple_lifts"] = sum(len(records) > 1 for records in quotients.values())

    for key, records in quotients.items():
        cases = defaultdict(list)
        for i, c in records:
            g = kernels[i][0]
            for sizes, a in assignments(g, c):
                cases[sizes].append((i, c, a))
        stats["size_profiles"] += len(cases)
        for sizes, rows in cases.items():
            stats["assignments"] += len(rows)
            if len(rows) == 1:
                continue
            distinct = {}
            for i, c, a in rows:
                item = (i, canonical(kernels[i][0], a, c, actions[i]))
                distinct.setdefault(item, (i, c, a))
            for (i, ca, a), (j, cb, b) in combinations(distinct.values(), 2):
                stats["candidate_pairs"] += 1
                g, _, edge = kernels[i]
                h, _, other = kernels[j]
                direct = direct_labels(g, edge, a, h, other, b, sizes)
                if direct is None:
                    stats["inconsistent_interior_flags"] += 1
                    continue
                x, y = merge_direct(a, direct), merge_direct(b, direct)
                group = actions[i] if i == j else ()
                if r == 14 and i == j and exceptional(g, x, y):
                    stats["two_halves_pairs"] += 1
                    continue
                if not symbolic(g, h, ca, cb, x, y, group, report):
                    raise ValueError(f"unresolved: r={r}, {key}, {g}, {h}, {ca}, {cb}, {x}, {y}")
                stats["verified_pairs"] += 1
    check(stats["candidate_pairs"] ==
          stats["inconsistent_interior_flags"] + stats["verified_pairs"] + stats["two_halves_pairs"],
          "pair exhaustion")
    return dict(partitions=dict(sorted(stats.items())), reductions=dict(sorted(report.items())),
                unresolved_pairs=0)


def run(limit):
    result = []
    kernels = []
    for r in range(2, limit+1, 2):
        step = unit_steps(r)
        raw, kernels = generate(r, kernels, step)
        actions, mass = coverage(r, kernels)
        proof = prove(r, kernels, actions)
        result.append(dict(r=r, generated=raw, kernels=len(kernels), **mass, **proof))
    return dict(
        exact_source_revision=SOURCE, source_sha256=PIN,
        entrypoint=f"python3 -B kernels.py --max-r {limit}",
        input_carrier="connected cubic multigraphs with loops and labelled abstract half-edges",
        branch_identity_and_provenance="cycle edge sets and positive stub-pairing orbits per kernel",
        observer_and_future_operation_scope="Q30 stable branch cells, path lengths and available interior counts, root-cycle and global length multisets",
        operation_semantics="CWM unit union, exact BRC orbit division and disjoint positive union. Integers in the symbolic proof are formal coefficients.",
        output_and_residual_certificate="all pairing masses and divisions exact. two_halves_pairs satisfy the explicit characterization in collision.md. No unresolved named length assignments.",
        max_branch_vertices=limit, degree_two_vertices="unbounded", sectors=result,
    )


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--max-r", type=int, choices=range(2, 15, 2), default=14)
    print(json.dumps(run(parser.parse_args().max_r), indent=2))
