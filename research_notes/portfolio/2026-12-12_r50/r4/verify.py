"""Exact small checks for EC49. Python 3.10+, standard library, one process."""
from collections import Counter
from itertools import combinations, combinations_with_replacement, permutations, product
import hashlib
import json
from pathlib import Path
from random import Random

stats = Counter()
rng = Random(490050)


def check(condition, why):
    if not condition:
        raise AssertionError(why)


def powers(n):
    return range(1 << n)


def members(S):
    while S:
        a = S & -S
        yield a.bit_length() - 1
        S -= a


def bits(vertices):
    return sum(1 << i for i in set(vertices))


def disjoint(n):
    for A in powers(n):
        B = U = ((1 << n) - 1) ^ A
        while True:
            yield A, B
            if not B:
                break
            B = (B - 1) & U


def slot_graph(n, k, conflicts, candidate):
    p = 2 * k * n + 2 * k
    q = p + 1
    L = 2 * k * n
    R = L + k
    arcs = [(a, k * n + b) for a, b in conflicts]
    for i in range(k):
        arcs.extend([(L + i, p), (q, R + i), (q + 1 + i, q)])
        if not candidate or i != k - 1:
            arcs.append((p, q + 1 + i))
        for x in range(n):
            arcs.extend([(i * n + x, L + i), (R + i, k * n + i * n + x)])
    check(len(set(arcs)) == len(arcs), "parallel unit slots")
    return q + k + 1, arcs


def unit_flow(graph, A, B):
    """Independent residual augmentations on simple, oriented unit networks."""
    n, arcs = graph
    adj = [set() for _ in range(n)]
    for a, b in arcs:
        adj[a].add(b)
    ans = 0
    while True:
        prev = {a: None for a in members(A)}
        queue = list(prev)
        b = None
        for v in queue:
            if B >> v & 1:
                b = v
                break
            for w in adj[v]:
                if w not in prev:
                    prev[w] = v
                    queue.append(w)
        if b is None:
            return ans
        while prev[b] is not None:
            a = prev[b]
            adj[a].remove(b)
            adj[b].add(a)
            b = a
        ans += 1


def conflicts_for(n, k, adj):
    return {(a, b) for a in range(k * n) for b in range(k * n)
            for i, x in [divmod(a, n)] for j, y in [divmod(b, n)]
            if (x != y if i == j else
                ((x - y) * (i - j) <= 0 or not adj[x][y]))}


def check_slots():
    for n in range(1, 6):
        edges = list(combinations(range(n), 2))
        for G in powers(len(edges)):
            adj = [[False] * n for _ in range(n)]
            for i in members(G):
                a, b = edges[i]
                adj[a][b] = adj[b][a] = True
            stats["undirected_graphs"] += 1
            for k in range(2, 5):
                stats["clique_instances"] += 1
                R = conflicts_for(n, k, adj)
                target = {X for X in combinations(range(n), k)
                          if all(adj[a][b] for a, b in combinations(X, 2))}
                lifted = {X for X in product(range(n), repeat=k)
                          if all((a * n + x, b * n + y) not in R
                                 for a, x in enumerate(X) for b, y in enumerate(X))}
                check(target == lifted, ("clique", n, G, k))
                stats["ordered_candidates"] += n ** k
                stats["cliques"] += len(target)
                exhaustive = k * n <= 6
                if not exhaustive and G not in (0, 1, (1 << len(edges)) - 1):
                    continue
                H, K = [slot_graph(n, k, R, t) for t in (False, True)]
                check(len(set(H[1]) ^ set(K[1])) == 1, "hidden arc")
                U = (1 << (n * k)) - 1
                V = U << (n * k)
                tests = (product(powers(n * k), repeat=2) if exhaustive else
                         [(rng.getrandbits(n * k), rng.getrandbits(n * k))
                          for _ in range(16)] +
                         [(bits(i * n + x for i, x in enumerate(X)),) * 2
                          for X in target])
                failures = 0
                for S, T in tests:
                    s = len({a // n for a in members(S)})
                    t = len({b // n for b in members(T)})
                    g = sum((a, b) in R for a in members(S) for b in members(T))
                    pairs = ((S, T << (n * k)),
                             (S | (V ^ (T << (n * k))), (U ^ S) | (T << (n * k))))
                    for A, B in pairs:
                        h, low = unit_flow(H, A, B), unit_flow(K, A, B)
                        check(h == g + min(s, t) and low == g + min(s, t, k - 1),
                              ("raw slot rank", n, k, G, S, T, h, low))
                        check((min(h, k) != min(low, k)) == (s == t == k and g == 0),
                              "clipped slot rank")
                        check(h >= k or h == low, "low promise")
                        stats["raw_slot_query_pairs"] += 1
                    failures += min(h, k) != min(low, k)
                if exhaustive:
                    check(failures == len(target), "parsimonious count")
                    stats["all_mask_slot_instances"] += 1


def reachability(n, edges, blocked=0):
    rows = [0 if blocked >> i & 1 else 1 << i for i in range(n)]
    for u, v in edges:
        if not (blocked >> u & 1 or blocked >> v & 1):
            rows[u] |= 1 << v
    for j in range(n):
        for i in range(n):
            if rows[i] >> j & 1:
                rows[i] |= rows[j]
    return rows


def cut(edges, S):
    return sum(w for (u, v), w in edges.items() if S >> u & 1 and not S >> v & 1)


class Test:
    """Exhaustive certificates on small inputs, independent raw cut benchmark."""

    def __init__(self, n, arcs, terminals, hubs, k):
        self.n, self.terminals, self.hubs, self.k = n, sorted(terminals), sorted(hubs), k
        self.limit = k * (len(hubs) + 1)
        self.sharp_masks = Counter()
        self.raw = Counter()
        for u, v, w in arcs:
            self.raw[u, v] += w
        self.graph = {e: min(w, k) for e, w in self.raw.items()
                      if e[0] != e[1] and w}
        self.low_masks, self.high_masks = [], Counter()
        self.build_blocks()
        self.auxiliary()
        stats["profile_networks"] += 1
        stats["hub_networks"] += bool(hubs)
        stats["nontrivial_scc_networks"] += any(len(B) > 1 for B in self.blocks)

    def build_blocks(self):
        n, hubs = self.n, self.hubs
        reach = reachability(n, self.graph, bits(hubs))
        self.blocks, self.comp = [], {}
        for a in range(n):
            if a in hubs or a in self.comp:
                continue
            B = [v for v in range(n) if reach[a] >> v & 1 and reach[v] >> a & 1]
            self.comp.update({v: len(self.blocks) for v in B})
            self.blocks.append(B)
        self.external = {e: w for e, w in self.graph.items()
                         for u, v in [e] if u in hubs or v in hubs or self.comp[u] != self.comp[v]}
        touched = set(self.terminals) | {x for e in self.external for x in e}
        self.W, self.gamma = [], []
        for block in self.blocks:
            inside = {e: w for e, w in self.graph.items() if e[0] in block and e[1] in block}
            W = sorted(set(block) & touched)
            self.W.append(W)
            gamma = [self.limit] * (1 << len(W))
            for A in powers(len(block)):
                S = bits(block[i] for i in members(A))
                J = bits(i for i, u in enumerate(W) if S >> u & 1)
                gamma[J] = min(gamma[J], cut(inside, S))
            check(gamma[0] == gamma[-1] == 0 and all(gamma[1:-1]), "local SCC")
            self.gamma.append(gamma)
            stats["local_table_entries"] += len(gamma)

    def auxiliary(self):
        adj = {}

        def node(v):
            adj.setdefault(v, [])

        def arc(u, v):
            node(u)
            node(v)
            adj[u].append(v)

        for i, W in enumerate(self.W):
            node(("c", i))
            for v in W:
                arc(("-", v), ("c", i))
                arc(("c", i), ("+", v))
        for v in self.hubs:
            node(("-", v))
            node(("+", v))
        for e in self.external:
            u, v = e
            arc(("+", u), ("e", e))
            arc(("e", e), ("-", v))
        indeg = Counter(w for row in adj.values() for w in row)
        order = [v for v in adj if not indeg[v]]
        for v in order:
            for w in adj[v]:
                indeg[w] -= 1
                if not indeg[w]:
                    order.append(w)
        check(len(order) == len(adj), "auxiliary cycle")
        self.idx = {v: i for i, v in enumerate(order)}
        self.E = [(self.idx[v], self.idx[w]) for v in order for w in adj[v]]
        N = len(order)
        self.p = [[0] * N for _ in range(N)]
        for i in reversed(range(N)):
            self.p[i][i] = 1
            for w in adj[order[i]]:
                for t, x in enumerate(self.p[self.idx[w]]):
                    self.p[i][t] += x
        stats["max_preprocessed_paths"] = max(stats["max_preprocessed_paths"],
                                              max(map(max, self.p), default=0))

    def first_hit(self, removed):
        p = self.p
        F = sorted(self.idx[v] for v in removed)
        N = len(self.idx)
        truth = reachability(N, self.E, bits(F))
        out = []
        for x in range(N):
            first = []
            for i in F:
                first.append(p[x][i] - sum(u * p[j][i] for j, u in zip(F, first)))
            row = [p[x][y] - sum(u * p[j][y] for j, u in zip(F, first)) for y in range(N)]
            check(min(row) >= 0, "first-hit sign")
            out.append(bits(i for i, val in enumerate(row) if val))
        check(out == truth, "first-hit versus closure")
        stats["deleted_reachability_matrices"] += 1
        stats["deleted_reachability_entries"] += N * N
        return out

    def low_certificates(self):
        options = [(("c", i), [(J, w) for J, w in enumerate(g) if 0 < w < self.k])
                   for i, g in enumerate(self.gamma)]
        options.extend((("e", e), [(0, w)]) for e, w in self.external.items() if w < self.k)
        options = [(key, vals) for key, vals in options if vals]

        def recurse(pos, cost, removed):
            if pos == len(options):
                yield cost, removed
                return
            key, choices = options[pos]
            yield from recurse(pos + 1, cost, removed)
            for J, w in choices:
                if cost + w < self.k:
                    yield from recurse(pos + 1, cost + w, {**removed, key: J})

        seen = {}
        pin = self.idx
        for cost, removed in recurse(0, 0, {}):
            key = tuple(removed)
            if key not in seen:
                seen[key] = self.first_hit(key)
            rows = seen[key]
            for mask in powers(len(self.hubs)):
                fixed = {v: mask >> j & 1 for j, v in enumerate(self.hubs)}
                for (kind, i), J in removed.items():
                    if kind == "c":
                        fixed.update({v: J >> j & 1 for j, v in enumerate(self.W[i])})
                zeros = bits(pin[s, u] for u, value in fixed.items() if not value
                             for s in ("+", "-"))
                ones = 0
                for u, value in fixed.items():
                    if value:
                        ones |= rows[pin["+", u]] | rows[pin["-", u]]
                if ones & zeros:
                    continue
                # For split/hub terminals the two copies are already constrained.
                label = {v: pin[("+", v) if v in fixed else ("c", self.comp[v])]
                         for v in self.terminals}
                self.low_masks.append((cost, ones, zeros, label, rows))
                stats["low_certificates"] += 1

    def low(self, A, B):
        ans = self.k
        for cost, ones, zeros, label, rows in self.low_masks:
            if cost >= ans:
                continue
            for v in members(A):
                ones |= rows[label[v]]
            if not ones & (zeros | bits(label[v] for v in members(B))):
                ans = cost
        return ans

    def segment(self, a, b):
        """List slots (resource ID, local datum) along a directed segment."""
        def walk(u):
            if u in self.hubs:
                if u == b:
                    yield ()
                return
            c = self.comp[u]
            W = self.W[c]
            if b in self.blocks[c]:
                yield ((("c", c), (W.index(u), W.index(b))),)
                return
            for e in self.external:
                i, j = e
                if i in W:
                    for rest in walk(j):
                        yield ((("c", c), (W.index(u), W.index(i))), (("e", e), 1)) + rest

        if a not in self.hubs:
            yield from walk(a)
        else:
            for e in self.external:
                if e[0] == a:
                    for rest in walk(e[1]):
                        yield ((("e", e), 1),) + rest

    def chains(self):
        out = []
        for a, b in permutations(self.terminals, 2):
            available = [v for v in self.hubs if v not in (a, b)]
            for r in range(len(available) + 1):
                for middle in permutations(available, r):
                    points = (a,) + middle + (b,)
                    for paths in product(*(self.segment(u, v) for u, v in zip(points, points[1:]))):
                        out.append((a, b, paths))
        return out

    def threshold(self, c, J):
        t = min(len(self.hubs) + 1, J.bit_count(), len(self.W[c]) - J.bit_count())
        return 1 + (self.k - 1) * t if t else 0

    def local(self, resource, traversals, cap=None):
        if resource[0] == "e":
            return len(traversals) <= self.external[resource[1]]
        table = self.gamma[resource[1]]
        for J, cost in enumerate(table):
            excess = sum((J >> u & 1) - (J >> v & 1) for u, v in traversals)
            bound = self.threshold(resource[1], J) if cap == "sharp" else cap
            if excess > (min(bound, cost) if bound is not None else cost):
                return False
        return True

    def mask_check(self, paths, all_letters=False):
        """Freeze every actually possible vector at each start. Other vectors already
        fail a symbol check at that start. In the small binary tests all are tried."""
        maps = list(map(dict, paths))
        m = len(paths)
        found = False
        for anchor in paths:
            size = len(anchor)
            check(len(dict(anchor)) == size and size, "reused resource in DAG segment")
            actual = []
            for resource, datum in anchor:
                actual.append(tuple(0 if resource not in row else
                                    1 if row[resource] == datum else row[resource]
                                    for row in maps))
            for q in range(m):
                starts = [s for s in range(size) if s == 0 or actual[s][q] != actual[s - 1][q]]
                stats["max_pair_runs"] = max(stats["max_pair_runs"], len(starts))
                candidates = {actual[s] for s in starts}
                if all_letters and all(set(v) <= {0, 1} for v in actual):
                    candidates = set(product((0, 1), repeat=m))
                    stats["full_binary_profile_lists"] += 1
                for alpha in candidates:
                    # Look up the first rejection under the hypothetical fixed vector.
                    bad = []
                    for s in starts:
                        fail = None
                        for i in range(s, size):
                            resource, datum = anchor[i]
                            row = [datum if a == 1 else a for a in alpha if a]
                            valid = True
                            if resource[0] == "e":
                                valid = all(a == 1 for a in row)
                            else:
                                valid = all(max(a) < len(self.W[resource[1]]) for a in row)
                            if not valid or not self.local(resource, row):
                                fail = i
                                break
                        bad.append(fail)
                    mask = (1 << len(starts)) - 1
                    for p in range(m):
                        mask &= bits(z for z, (s, t) in enumerate(zip(starts, bad))
                                     if t is not None and
                                     all(actual[i][p] == alpha[p] for i in range(s, t + 1)))
                    found |= bool(mask)
                    stats["mask_folds"] += 1
        return not found

    def try_chains(self, chains, exhaustive_masks=False):
        paths = [p for _, _, chain in chains for p in chain]
        loads = {}
        for path in paths:
            for res, value in path:
                loads.setdefault(res, []).append(value)
        valid = all(self.local(r, row) for r, row in loads.items())
        check(valid == self.mask_check(paths, exhaustive_masks), "compressed clash check")
        if valid and any(not self.local(r, row, self.k) for r, row in loads.items()):
            stats["false_negatives_if_cap_k"] += 1
        stats["positive_chain_multisets"] += 1
        stats["valid_chain_multisets"] += valid
        if valid:
            A = bits(a for a, _, _ in chains)
            B = bits(b for _, b, _ in chains)
            self.high_masks[A, B] = max(self.high_masks[A, B], len(chains))
            if all(self.local(r, row, "sharp") for r, row in loads.items()):
                self.sharp_masks[A, B] = max(self.sharp_masks[A, B], len(chains))
            else:
                stats["chain_rejections_at_sharp_limit"] += 1
        return valid

    def run(self):
        self.low_certificates()
        paths = self.chains()
        stats["skeleton_chains"] += len(paths)
        stats["max_skeleton_chains"] = max(stats["max_skeleton_chains"], len(paths))
        for j in range(1, self.k + 1):
            for chosen in combinations_with_replacement(paths, j):
                if {p[0] for p in chosen}.isdisjoint({p[1] for p in chosen}):
                    self.try_chains(chosen, self.n <= 3 and sum(len(b[2]) for b in chosen) <= 2)
        values = {S: cut(self.raw, S) for S in powers(self.n)}
        for X, Y in disjoint(len(self.terminals)):
            A = bits(self.terminals[i] for i in members(X))
            B = bits(self.terminals[i] for i in members(Y))
            truth = min(self.k, min(c for S, c in values.items()
                                    if A & S == A and not B & S))
            low = self.low(A, B)
            high = max((v for (U, V), v in self.high_masks.items()
                        if U & A == U and V & B == V), default=0)
            sharp = max((v for (U, V), v in self.sharp_masks.items()
                         if U & A == U and V & B == V), default=0)
            check(low == high == sharp == truth,
                  (self.raw, self.hubs, self.terminals, self.k, A, B, truth, low, high, sharp))
            stats["exact_rank_quadruples"] += 1
            stats["proper_partial_queries"] += 0 < (X | Y).bit_count() < len(self.terminals)


def profile_tests():
    pairs = list(permutations(range(3), 2))
    for E in powers(len(pairs)):
        arcs = [(*pairs[i], 1) for i in members(E)]
        for hubs in ([], [0], [1], [2]):
            for k in (1, 2, 3):
                Test(3, arcs, range(3), hubs, k).run()
        stats["all_three_point_digraphs"] += 1
    for E in powers(6):
        pairs = list(combinations(range(4), 2))
        arcs = [(*pairs[i], 1 + (i + E) % 3) for i in members(E)]
        Test(4, arcs, range(4), [], 3).run()
        stats["all_four_point_ordered_dags"] += 1
    for i in range(60):
        n = 4 + i % 3
        arcs = [(u, v, rng.choice([0, 1, 1, 2, 2 ** 41 + 1]))
                for u, v in product(range(n), repeat=2) if rng.randrange(10) < 4]
        if arcs:
            arcs.extend(arcs[:2])
        Test(n, arcs, rng.sample(range(n), 3), rng.sample(range(n), i % 3), 2).run()
        stats["seeded_mixed_digraphs"] += 1
    # Repeated entry into one component through hub 4.
    cycle = [(0, 1, 3), (1, 2, 1), (2, 3, 3), (3, 0, 1), (1, 4, 3), (4, 2, 3)]
    x = Test(5, cycle, [0, 3], [4], 3)
    x.run()
    wrong = 0
    for j in range(1, 4):
        for group in combinations_with_replacement([c for c in x.chains() if c[:2] == (0, 3)], j):
            loads = {}
            for _, _, seq in group:
                for path in seq:
                    for res, d in path:
                        loads.setdefault(res, []).append(d)
            if all(x.local(r, row, x.k) for r, row in loads.items()):
                wrong = max(wrong, j)
    check(x.low(1, 1 << 3) == 3 and wrong == 2, ("short table", wrong))
    stats["reentry_rank_short_table"] = wrong
    stats["reentry_rank_true"] = 3
    # More than one reachable block and internal vertices unobserved.
    ladder = [(a + offset, b + offset, w)
              for offset in (0, 3, 6)
              for a, b, w in [(0, 1, 5), (1, 2, 3), (2, 0, 2), (0, 2, 1)]]
    ladder.extend([(2, 3, 1), (0, 5, 2), (5, 6, 2), (2, 6, 1)])
    Test(9, ladder, [0, 2, 3, 8], [], 3).run()
    # Long overlap test: select two of 2^20 skeletons without listing other paths.
    layers = 20
    arcs = []
    routes = [[], []]
    for i in range(layers):
        u = 3 * i
        for t in range(2):
            arcs.extend([(u, u + 1 + t, 2), (u + 1 + t, u + 3, 2)])
            routes[t].extend([u, u + 1 + t])
    y = Test(layers * 3 + 1, arcs, [0, 3 * layers], [], 3)
    check(y.p[y.idx["c", 0]][y.idx["c", 3 * layers]] == (1 << layers), "diamond paths")
    words = []
    for route in routes:
        route.append(3 * layers)
        word = []
        for i, u in enumerate(route):
            word.append((("c", u), (0, 0)))
            if i + 1 < len(route):
                word.append((("e", (u, route[i + 1])), 1))
        words.append((0, 3 * layers, (tuple(word),)))
    check(y.try_chains(words + words[:1]), "interleaved feasible")
    check(not y.try_chains(words[:1] * 3), "over capacity")
    check(stats["max_pair_runs"] == 2 * layers + 1, "run count")


def sharp_examples():
    """Single tightened entry, with all other local entries left intact."""
    for h, a, b, k in product(range(3), range(1, 4), range(1, 4), range(1, 5)):
        t = min(h + 1, a, b)
        hubs = list(range(2 * t, 2 * t + h))
        n = 2 * t + h
        s, sink = 0, 2 * t - 1
        X = set(range(0, 2 * t, 2))
        arcs = []
        for i in range(t):
            x, y = 2 * i, 2 * i + 1
            arcs.extend([(x, y, k), (y, (x + 2) % (2 * t), 1)])
            if i + 1 < t:
                arcs.extend([(y, hubs[i], k), (hubs[i], x + 2, k)])
        for base, more in ((s, a - t), (sink, b - t)):
            for _ in range(more):
                arcs.extend([(base, n, 1), (n, base, 1)])
                if base == s:
                    X.add(n)
                n += 1
        system = Test(n, arcs, [i for i in range(n) if i not in hubs], hubs, k)
        value = min(cut(system.raw, S) for S in powers(n) if S & 1 and not S >> sink & 1)
        check(value == k, "sharp flow target")
        W = system.W[0]
        J = bits(W.index(v) for v in X)
        threshold = system.threshold(0, J)
        check(threshold == 1 + t * (k - 1) and len(W) == a + b, "threshold")
        chains = [chain for chain in system.chains() if chain[:2] == (s, sink)]
        minimum = None
        for bundle in combinations_with_replacement(chains, k):
            loads = {}
            for _, _, seq in bundle:
                for path in seq:
                    for res, datum in path:
                        loads.setdefault(res, []).append(datum)
            stats["sharp_chain_multisets"] += 1
            if not all(system.local(r, row) for r, row in loads.items()):
                continue
            z = sum((J >> u & 1) - (J >> v & 1) for u, v in loads["c", 0])
            minimum = z if minimum is None else min(minimum, z)
        check(minimum == threshold, (h, a, b, k, minimum, threshold))
        stats["sharp_instances"] += 1


def main():
    check_slots()
    profile_tests()
    sharp_examples()
    print(json.dumps({
        "checker_sha256": hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
        "seed": 490050, "counts": dict(stats),
        "scope": "Small author checks. No native M14 calculation or general Clique execution."
    }, indent=2, sort_keys=True))


if __name__ == "__main__":
    main()
