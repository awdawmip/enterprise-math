"""EC49 simple skeleton. Deterministic integer checks; Python 3.10+."""
from collections import Counter
from dataclasses import dataclass
from functools import lru_cache
from hashlib import sha256
from itertools import combinations, combinations_with_replacement, permutations, product
import json
from pathlib import Path
from random import Random

stats = Counter()
seed = 495012
rng = Random(seed)


def require(ok, why):
    if not ok:
        raise AssertionError(why)


def bits(xs):
    return sum(1 << i for i in set(xs))


def members(m):
    while m:
        bit = m & -m
        yield bit.bit_length() - 1
        m ^= bit


def union(xs):
    result = 0
    for x in xs:
        result |= x
    return result


def all_masks(vertices):
    return [bits(vertices[i] for i in members(m)) for m in range(1 << len(vertices))]


def closure(rows):
    R = [r | 1 << i for i, r in enumerate(rows)]
    for i in range(len(R)):
        for j in range(len(R)):
            if R[j] >> i & 1:
                R[j] |= R[i]
    return R


def cut(edges, S):
    return sum(cap for (u, v), cap in edges.items() if S >> u & 1 and not S >> v & 1)


@lru_cache(None)
def compose(R, S):
    """Boolean matrix product stored by row masks, traversal order."""
    return tuple(union(S[j] for j in members(row)) for row in R)


def append_edge(P, R, Q, out):
    """Subtract P [R] Q in the integer monoid algebra."""
    for A, a in P.items():
        if a:
            AR = compose(A, R)
            for B, b in Q.items():
                if b:
                    out[compose(AR, B)] -= a * b


@dataclass(frozen=True)
class Segment:
    path: tuple
    start: int
    end: int


class Graph:
    """The partition may contain arbitrary directed subgraphs, including isolates."""

    def __init__(self, n, arcs, blocks, hubs, terminals, k):
        stats["graphs"] += 1
        self.n = n
        self.k = k
        self.raw = Counter()
        self.hubs = tuple(hubs)
        self.terms = tuple(terminals)
        for u, v, w in arcs:
            self.raw[u, v] += w
        owner = {u: i for i, B in enumerate(blocks) for u in B}
        require(set(owner).isdisjoint(hubs) and len(owner) + len(hubs) == n, "partition")
        self.origin = dict(owner)
        self.target = dict(owner)
        pieces = list(blocks)
        for hub in hubs:
            self.origin[hub] = len(pieces)
            self.target[hub] = len(pieces) + 1
            pieces.extend([[hub], [hub]])
        self.size = len(pieces)
        touched = set(hubs) | set(terminals)
        links = {}
        inside = [Counter() for _ in pieces]
        for (u, v), w in self.raw.items():
            if u == v or not w:
                continue
            C, D = self.origin[u], self.target[v]
            if C == D:
                inside[C][u, v] = min(k, w)
            else:
                links.setdefault((C, D), {})[u, v] = min(k, w)
                touched.update((u, v))
        self.W = [sorted(set(B) & touched) for B in pieces]
        self.b = max([1] + list(map(len, self.W)))
        self.links = {(C, D): {(self.W[C].index(u), self.W[D].index(v)): w
                               for (u, v), w in link.items()} for (C, D), link in links.items()}
        self.adj = [[D for C0, D in self.links if C0 == C] for C in range(self.size)]
        self.g, self.tau, self.relations = [], [], {}
        for C, B in enumerate(pieces):
            W = self.W[C]
            idx = {v: i for i, v in enumerate(B)}
            R = closure([bits(idx[v] for x, v in inside[C] if x == u) for u in B])
            s = len(set(R))
            require(s >= 1, "empty block")
            if s >= 2:
                stats["non_strong_blocks"] += 1
            self.relations[2 * C, 2 * C + 1] = tuple(
                bits(i for i, v in enumerate(W) if R[idx[u]] >> idx[v] & 1)
                for u in W) + (0,) * (self.b - len(W))
            g = [k * (1 + len(hubs))] * (1 << len(W))
            for S in all_masks(B):
                J = bits(i for i, u in enumerate(W) if S >> u & 1)
                g[J] = min(g[J], cut(inside[C], S))
            self.g.append(g)
            caps = []
            for J, value in enumerate(g):
                t = min(1 + len(hubs), J.bit_count(), len(W) - J.bit_count())
                caps.append((k - 1) * t + min(s, t))
                stats["nonconstant_zero_cuts"] += bool(t and not value)
            self.tau.append(caps)
        for (C, D), link in self.links.items():
            self.relations[2 * C + 1, 2 * D] = tuple(
                bits(v for i, v in link if i == u) for u in range(self.b))
            stats["parallel_link_matrices"] += len(link) > 1
        self.build_counts()

    def build_counts(self):
        n = 2 * self.size
        adj = [[v for u, v in self.relations if u == i] for i in range(n)]
        indegree = Counter(v for u, v in self.relations)
        topo = [i for i in range(n) if not indegree[i]]
        for u in topo:
            for v in adj[u]:
                indegree[v] -= 1
                if not indegree[v]:
                    topo.append(v)
        require(len(topo) == n, "not acyclic")
        self.order = {u: i for i, u in enumerate(topo)}
        I = tuple(1 << i for i in range(self.b))
        P = [[Counter() for _ in topo] for _ in topo]
        for x in reversed(topo):
            P[x][x][I] = 1
            for v in adj[x]:
                R = self.relations[x, v]
                for y in topo:
                    for Q, count in P[v][y].items():
                        P[x][y][compose(R, Q)] += count
        self.P = P
        stats["max_routes"] = max(stats["max_routes"], max(sum(v.values()) for a in P for v in a))
        stats["zero_relation_coefficients"] += sum(v[(0,) * self.b] for a in P for v in a)
        stats["multiple_relation_pairs"] += sum(len(v) >= 2 for a in P for v in a)

    def first_hit(self, F):
        """Compare all remaining Boolean relations with explicit port transitive closure."""
        b, n, P = self.b, 2 * self.size, self.P
        F = sorted(F, key=lambda e: (self.order[e[0]], e[1]))
        direct = [0] * (b * n)
        for (x, y), R in self.relations.items():
            if (x, y) not in F:
                for r, row in enumerate(R):
                    direct[x * b + r] |= row << (y * b)
        truth = closure(direct)
        rows = [0] * (b * n)
        for x in range(n):
            H = []
            for u, v in F:
                value = P[x][u].copy()
                for A, (a, z) in zip(H, F):
                    append_edge(A, self.relations[a, z], P[z][u], value)
                require(all(c >= 0 for c in value.values()), "negative first-hit prefix")
                H.append(value)
            for y in range(n):
                value = P[x][y].copy()
                for A, (a, z) in zip(H, F):
                    append_edge(A, self.relations[a, z], P[z][y], value)
                for R, count in value.items():
                    require(count >= 0, "negative remaining coefficient")
                    if count:
                        for r, row in enumerate(R):
                            rows[x * b + r] |= row << (y * b)
        require(rows == truth, ("first hit", F))
        stats["first_hit_systems"] += 1
        stats["first_hit_bool_entries"] += (b * n) ** 2
        return rows

    def pin(self, C, i):
        return (1 << (2 * C * self.b + i)) | (1 << ((2 * C + 1) * self.b + i))

    def terminal_pin(self, v):
        return union(self.pin(C, self.W[C].index(v)) for C in {self.origin[v], self.target[v]})

    def low_table(self):
        """Enumerate all charge patterns of cost < k on a small graph."""
        options = {}
        for C, table in enumerate(self.g):
            feasible = [(w, {C: J}) for J, w in enumerate(table) if 0 < w < self.k]
            if feasible:
                options[2 * C, 2 * C + 1] = feasible
        for (C, D), values in self.links.items():
            feasible = []
            for J, K in product(range(len(self.g[C])), range(len(self.g[D]))):
                w = sum(c for (u, v), c in values.items() if J >> u & 1 and not K >> v & 1)
                if 0 < w < self.k:
                    feasible.append((w, {C: J, D: K}))
            if feasible:
                options[2 * C + 1, 2 * D] = feasible
        rows = []
        for m in range(self.k):
            for F in combinations(options, m):
                reach = self.first_hit(F)
                for choices in product(*(options[f] for f in F)):
                    cost = sum(c for c, _ in choices)
                    if cost >= self.k:
                        continue
                    for hub_bits in range(1 << len(self.hubs)):
                        fixed = {C: hub_bits >> i & 1 for i, hub in enumerate(self.hubs)
                                 for C in (self.origin[hub], self.target[hub])}
                        consistent = True
                        for _, sides in choices:
                            for C, J in sides.items():
                                consistent &= fixed.setdefault(C, J) == J
                        if not consistent:
                            continue
                        one = zero = 0
                        for C, J in fixed.items():
                            for i in range(len(self.W[C])):
                                if J >> i & 1:
                                    one |= self.pin(C, i)
                                else:
                                    zero |= self.pin(C, i)
                        propagated = union(reach[i] for i in members(one))
                        if not propagated & zero:
                            rows.append((cost, propagated, zero, reach))
        stats["consistent_charge_patterns"] += len(rows)
        return rows

    def low(self, table, A, B):
        must = union(self.terminal_pin(u) for u in members(A))
        forbid = union(self.terminal_pin(u) for u in members(B))
        answer = self.k
        for cost, one, zero, reach in table:
            if cost < answer and not (one | union(reach[i] for i in members(must))) & (zero | forbid):
                answer = cost
        return answer

    def segments(self, u, v):
        start, end = self.origin[u], self.target[v]

        def walk(path):
            if path[-1] == end:
                yield Segment(path, self.W[start].index(u), self.W[end].index(v))
            else:
                for w in self.adj[path[-1]]:
                    yield from walk(path + (w,))

        yield from walk((start,))

    def chains(self):
        out = []
        for a, b in permutations(self.terms, 2):
            available = [u for u in self.hubs if u != a and u != b]
            for p in range(len(available) + 1):
                for seq in permutations(available, p):
                    route = (a,) + seq + (b,)
                    for chosen in product(*(self.segments(u, v) for u, v in zip(route, route[1:]))):
                        out.append((a, b, chosen))
        return out

    def local(self, C, letters, sharp):
        for J, capacity in enumerate(self.g[C]):
            if sharp:
                capacity = min(capacity, self.tau[C][J])
            if sum((J >> a & 1) - (J >> b & 1) for a, b in letters) > capacity:
                return False
        return True

    def brute_lift(self, segments):
        """Enumerate real connector choices for a fixed list of skeleton segments."""
        keys = [(p, C, D) for p, seg in enumerate(segments)
                for C, D in zip(seg.path, seg.path[1:])]
        found = False
        for pattern in product(*(self.links[C, D] for p, C, D in keys)):
            stats["connector_assignments"] += 1
            load = Counter(((C, D), uv) for (_, C, D), uv in zip(keys, pattern))
            if any(num > self.links[edge][uv] for (edge, uv), num in load.items()):
                continue
            start = {(p, seg.path[0]): seg.start for p, seg in enumerate(segments)}
            end = {(p, seg.path[-1]): seg.end for p, seg in enumerate(segments)}
            for (p, C, D), (u, v) in zip(keys, pattern):
                end[p, C] = u
                start[p, D] = v
            letters = [[] for _ in self.W]
            for key in start:
                letters[key[1]].append((start[key], end[key]))
            if all(self.local(C, items, False) for C, items in enumerate(letters)):
                found = True
                if all(self.local(C, items, True) for C, items in enumerate(letters)):
                    return True, True
        return found, False

    def transfer(self, path, left, right, sharp):
        """Reachable vectors of exit ports, with no block identity suppressed."""
        stats["interval_transfers"] += 1
        states = {left}
        slots = len(left)
        for i, (C, D) in enumerate(zip(path, path[1:])):
            reached = set()
            for tail in states:
                for head in product(range(len(self.W[D])), repeat=slots):
                    load = Counter(zip(tail, head))
                    if any(self.links[C, D].get(pair, 0) < times for pair, times in load.items()):
                        continue
                    if i + 2 == len(path):
                        if head == right:
                            return True
                    else:
                        for after in product(range(len(self.W[D])), repeat=slots):
                            if self.local(D, list(zip(head, after)), sharp):
                                reached.add(after)
            states = reached
        return False

    def run(self):
        low_table = self.low_table()
        candidates = self.chains()
        masks = [Counter(), Counter()]
        for d in range(1, self.k + 1):
            for choice in combinations_with_replacement(candidates, d):
                A = bits(x for x, _, _ in choice)
                B = bits(y for _, y, _ in choice)
                if A & B:
                    continue
                segments = tuple(s for _, _, part in choice for s in part)
                expected = self.brute_lift(segments)
                test = Intervals(self, segments)
                result = test.feasible()
                require(result == expected, ("segment discrepancy", segments, expected, result))
                stats["matched_segment_multisets"] += 1
                stats["liftable_multisets"] += expected[0]
                stats["liftable_with_short_tables"] += expected[1]
                for i, flag in enumerate(result):
                    if flag:
                        masks[i][A, B] = d
        direct = {S: cut(self.raw, S) for S in range(1 << self.n)}
        for A, B in product(all_masks(self.terms), repeat=2):
            if A & B:
                continue
            truth = min(self.k, min(v for S, v in direct.items() if S & A == A and not S & B))
            low = self.low(low_table, A, B)
            high = [max((n for (a, b), n in M.items() if a & A == a and b & B == b), default=0)
                    for M in masks]
            require(low == high[0] == high[1] == truth, (self.raw, self.W, A, B, truth, low, high))
            stats["four_way_queries"] += 1
        stats["full_query_graphs"] += 1


def ordered_events(P, Q):
    common = []
    for v in P:
        if v in Q:
            if not common or P.index(v) != P.index(common[-1][-1]) + 1 or \
                    Q.index(v) != Q.index(common[-1][-1]) + 1:
                common.append([])
            common[-1].append(v)
    E = {P[0], P[-1]}
    for run in common:
        E.update((run[0], run[-1]))
    return tuple(v for v in P if v in E)


def mask_image(A, B, mask):
    """Move a chosen subset of the A list into positions of B."""
    chosen = {A[i] for i in members(mask)}
    return bits(i for i, x in enumerate(B) if x in chosen)


class Intervals:
    def __init__(self, graph, segments):
        self.g = graph
        self.segs = segments
        self.words = [s.path for s in segments]
        self.slots = range(len(self.words))
        self.pairs = list(product(self.slots, repeat=2))
        self.L = {(p, q): ordered_events(self.words[p], self.words[q]) for p, q in self.pairs}
        self.E = []
        for p, P in enumerate(self.words):
            E = set().union(*(self.L[p, q] for q in self.slots))
            self.E.append([v for v in P if v in E])
        for p, q in self.pairs:
            require(set(self.E[p]).intersection(self.words[q]) <= set(self.E[q]), "event sync")
        stats["event_lists"] += len(self.pairs)
        stats["max_event_list"] = max(stats["max_event_list"], max(map(len, self.L.values())))
        self.events = [(p, C) for p in self.slots for C in self.E[p]]
        self.domains = []
        for p, C in self.events:
            seg = segments[p]
            i = seg.path.index(C)
            incoming = {seg.start} if not i else {v for u, v in graph.links[seg.path[i - 1], C]}
            outgoing = {seg.end} if i + 1 == len(seg.path) else {u for u, v in graph.links[C, seg.path[i + 1]]}
            self.domains.append(sorted(product(incoming, outgoing)))
        self.used = {(a, b): tuple(t for t, T in enumerate(self.words) if (a, b) in zip(T, T[1:]))
                     for P in self.words for a, b in zip(P, P[1:])}
        self.questions = self.successor_checks()

    def successor_checks(self):
        questions = []
        seen = set()
        for p, q in self.pairs:
            P = self.words[p]
            E = self.L[p, q]
            choices = {}
            for r in self.slots:
                F = self.L[p, r]
                choices[r] = [next((P.index(t) for t in F if P.index(t) > P.index(x)), len(P))
                              for x in E]
            for r in self.slots:
                mask = (1 << len(E)) - 1
                for s in self.slots:
                    mask &= bits(i for i, y in enumerate(choices[r])
                                 if y < len(P) and y <= choices[s][i])
                stats["successor_masks"] += 1
                for i in members(mask):
                    x, y = E[i], P[choices[r][i]]
                    require(y == self.E[p][self.E[p].index(x) + 1], "successor")
                    path = P[P.index(x):P.index(y) + 1]
                    F = self.used[path[0], path[1]]
                    require(all(self.used[e] == F for e in zip(path, path[1:])), "partial path")
                    for v in path[1:-1]:
                        require(tuple(t for t, T in enumerate(self.words) if v in T) == F,
                                "unseen inner visit")
                    if (path, F) not in seen:
                        questions.append((p, q, r, i, self.L[p, r].index(y), path, F))
                        seen.add((path, F))
        traversed = Counter(e for path, _ in seen for e in zip(path, path[1:]))
        require(traversed == Counter(self.used.keys()), "partition of used arrows")
        return questions

    def propagate(self, data):
        """Actual mask transfers. Also serves the deliberate contradiction checks."""
        gathered = {}
        for p, q in self.pairs:
            E = self.L[p, q]
            for t in self.slots:
                merged = Counter()
                for r in self.slots:
                    for letter, mask in data[t, r].items():
                        merged[letter] |= mask_image(self.L[t, r], E, mask)
                union_mask = 0
                for letter, mask in merged.items():
                    if union_mask & mask:
                        return None
                    union_mask |= mask
                    for i in members(mask):
                        gathered[p, q, i, t] = letter
                require(union_mask == bits(i for i, v in enumerate(E) if v in self.words[t]),
                        "missing event transport")
        return gathered

    def feasible(self):
        seen = [False, False]
        for assignment in product(*self.domains):
            stats["tried_event_assignments"] += 1
            chosen = dict(zip(self.events, assignment))
            data = {}
            for p, q in self.pairs:
                data[p, q] = Counter()
                for i, x in enumerate(self.L[p, q]):
                    data[p, q][chosen[p, x]] |= 1 << i
            gathered = self.propagate(data)
            require(gathered is not None, "synchronized data rejected")
            table = {}
            for (p, q, i, t), value in gathered.items():
                C = self.L[p, q][i]
                require(value == chosen[t, C], "mask letter altered")
                table.setdefault(C, {})[t] = value
            for sharp in (False, True):
                if seen[sharp] or not all(self.g.local(C, row.values(), sharp) for C, row in table.items()):
                    continue
                for p, q, r, i, j, path, F in self.questions:
                    left = tuple(gathered[p, q, i, t][1] for t in F)
                    right = tuple(gathered[p, r, j, t][0] for t in F)
                    if not self.g.transfer(path, left, right, sharp):
                        break
                else:
                    seen[sharp] = True
            if all(seen):
                break
        return tuple(seen)


def examples():
    # All 4 internal bits and 4 possible links between two blocks.
    edges = [(0, 1), (1, 0), (2, 3), (3, 2)] + list(product((0, 1), (2, 3)))
    for mask in range(256):
        G = Graph(4, [(a, b, 1) for a, b in (edges[i] for i in members(mask))],
                  [[0, 1], [2, 3]], [], range(4), 2)
        G.run()
        stats["two_block_exhaustive"] += 1

    for edges, hubs, blocks in (
            ([(1, 2), (2, 1), (0, 1), (0, 2), (1, 3), (2, 3), (0, 3)], [],
             [[0], [1, 2], [3]]),
            (list(permutations(range(3), 2)), [2], [[0, 1]])):
        n = 3 if hubs else 4
        for mask in range(1 << len(edges)):
            G = Graph(n, [(*edges[i], 1) for i in members(mask)], blocks, hubs, range(n), 2)
            G.run()
            stats["all_three_vertex_hub" if hubs else "all_three_block"] += 1

    for i in range(30):
        blocks = [[0, 1], [2, 3], [4]]
        hubs = [5] if i % 2 else []
        n = 5 + len(hubs)
        arcs = [(a, b, rng.choice((0, 1, 1, 2, 2 ** 32 + 1)))
                for a, b in product(range(n), repeat=2)
                if (a // 2 <= b // 2 or a in hubs or b in hubs) and rng.randrange(10) < 3]
        arcs.extend(arcs[:1])
        G = Graph(n, arcs, blocks, hubs, rng.sample(range(n), 3), 2)
        G.run()
        stats["seeded_networks"] += 1

    # A returning hub. The block has either one or two SCCs.
    for connected in (False, True):
        arcs = [(0, 1, 3), (2, 3, 3), (1, 4, 3), (4, 2, 3)]
        arcs.extend([(1, 2, 1), (3, 0, 1)] if connected else [])
        G = Graph(5, arcs, [list(range(4))], [4], [0, 3], 3)
        G.run()
        require(G.tau[0][5] == (5 if connected else 6), "SCC count pressure")
    # Three-way merge and split with a multiport block and a direct shortcut.
    arcs = [(0, 1, 1), (0, 2, 1), (1, 3, 1), (1, 4, 1), (2, 3, 1), (2, 4, 1),
            (3, 4, 2), (4, 3, 1), (3, 5, 1), (4, 6, 1), (5, 7, 1), (6, 7, 1),
            (1, 7, 1), (0, 7, 1)]
    G = Graph(8, arcs, [[0], [1], [2], [3, 4], [5], [6], [7]], [], [0, 7], 3)
    G.run()
    # Duplicate event masks across lists must agree at a shared position.
    sample = (Segment((0, 1, 3, 4, 6), 0, 0), Segment((0, 2, 3, 5, 6), 0, 0))
    T = Intervals(G, sample + sample[1:])
    data = {(p, q): {(0, 0): (1 << len(T.L[p, q])) - 1} for p, q in T.pairs}
    require(T.propagate(data) is not None, "matching repeated masks")
    changed = 1 << T.L[0, 1].index(3)
    require(3 in T.L[0, 2] and (1, 0) in T.domains[T.events.index((0, 3))],
            "both conflicting letters locally allowed")
    data[0, 1][0, 0] ^= changed
    data[0, 1][1, 0] = changed
    require(T.propagate(data) is None, "repeated mask collision")
    stats["duplicate_mask_conflict_detected"] += 1

    # Diagonal and crossed contact matrices have identical row/column projections.
    for flip in (0, 1):
        G = Graph(4, [(0, 2 + flip, 1), (1, 3 - flip, 1)], [[0, 1], [2, 3]], [], [0, 3], 1)
        r = G.low(G.low_table(), 1 << 0, 1 << 3)
        require(r == flip, "contact marginal alias")
        stats["crossed_rank" if flip else "diagonal_rank"] = r


def long_routes():
    # 2^layers link sequences sharing one simple skeleton route.
    layers = 28
    blocks = [[2 * i, 2 * i + 1] for i in range(layers + 1)]
    for rich in (False, True):
        arcs = [(2 * i + bit, 2 * i + 2 + bit, 1) for i in range(layers) for bit in (0, 1)]
        if rich:
            for u, v in blocks:
                arcs.extend([(u, v, 2), (v, u, 2)])
        sink = 2 * layers + 1
        G = Graph(2 * layers + 2, arcs, blocks, [], [0, sink], 2)
        rows = G.first_hit(())
        source_one = G.terminal_pin(0)
        target_zero = G.terminal_pin(sink)
        require(bool(union(rows[i] for i in members(source_one)) & target_zero) == rich,
                "composed relation along long route")
        rho = list(G.segments(0, sink))
        require(len(rho) == 1, "simple path multiplicity")
        for k in (1, 2):
            R = Intervals(G, rho * k)
            require(R.feasible() == (rich, rich), "long transfer")
            stats["long_transfer_tests"] += 1
        stats["parallel_ordinary_routes"] = 1 << layers
    # Repeated crossings on 12 serial diamonds. No need to enumerate all 4096 routes.
    n = 37
    arcs = []
    route = [[], []]
    for u in range(0, n - 1, 3):
        for p in (0, 1):
            v = u + p + 1
            arcs.extend([(u, v, 2), (v, u + 3, 2)])
            route[p].extend([u, v])
    G = Graph(n, arcs, [[i] for i in range(n)], [], [0, n - 1], 3)
    paths = [Segment(tuple(P + [n - 1]), 0, 0) for P in route]
    for candidate in (paths + paths[:1], paths[:1] * 3):
        A = Intervals(G, candidate).feasible()
        require(A == G.brute_lift(candidate), "ordered diamond masks")
        stats["serial_diamond_tests"] += 1


def sharp_examples():
    # Compute the minimum required J-net value over every internal/external
    # transfer assignment. Only one block and two active terminals.
    for h, a, b, s, k in product(range(3), range(1, 4), range(1, 4), range(1, 5), range(1, 5)):
        t, q = min(h + 1, a, b), min(h + 1, a, b, s)
        W = list(range(a + b))
        block = W + list(range(a + b, a + b + s - q))
        hubs = list(range(len(block), len(block) + h))
        n = len(block) + h
        arcs = []
        for i in range(t):
            arcs.append((2 * i, 2 * i + 1, k))
            # q groups: q-1 singletons, then one long cycle.
            nxt = i if i < q - 1 else (i + 1 if i + 1 < t else q - 1)
            arcs.append((2 * i + 1, 2 * nxt, 1))
            if i + 1 < t:
                arcs.extend([(2 * i + 1, hubs[i], k), (hubs[i], 2 * i + 2, k)])
        for i in range(2 * t, a + b):
            parent = 0 if i < 2 * t + a - t else 2 * t - 1
            arcs.extend([(parent, i, 1), (i, parent, 1)])
        G = Graph(n, arcs, [block], hubs, W, k)
        X = list(range(0, 2 * t, 2)) + list(range(2 * t, a + t))
        J = bits(X)
        goal = (k - 1) * t + q
        require(G.tau[0][J] == goal, "formula")
        sink = 2 * t - 1
        actual = min(cut(G.raw, S) for S in range(1 << n) if S & 1 and not S >> sink & 1)
        require(actual == k, "sharp rank")
        best = None
        for returns in product(range(k + 1), repeat=t - 1):
            z = [0] * len(W)
            z[0] += k
            z[sink] -= k
            for i, value in enumerate(returns):
                z[2 * i + 2] += value
                z[2 * i + 1] -= value
            if all(sum(z[i] for i in members(M)) <= bound for M, bound in enumerate(G.g[0])):
                demand = sum(z[i] for i in X)
                best = demand if best is None else min(best, demand)
            stats["external_flow_vectors"] += 1
        require(best == goal, (h, a, b, s, k, best, goal))
        stats["sharp_tests"] += 1


def main():
    examples()
    long_routes()
    sharp_examples()
    print(json.dumps({
        "sha256": sha256(Path(__file__).read_bytes()).hexdigest(),
        "seed": seed, "counts": dict(stats),
        "scope": "Integer author tests. No native execution, no full Clique generation."
    }, sort_keys=True, indent=2))


if __name__ == "__main__":
    main()
