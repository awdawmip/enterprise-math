"""Check every raw packet and enumerate the optimal panels of the six-state example."""
from collections import Counter, defaultdict
from itertools import combinations, product
import json
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "sixteen"))
from challenge16 import Experiment, literal, produce, verify, require


N = 6
A_ROW = [0, 18, 17, 17, 3, 15]
B_ROW = [5, 2, 7, 0, 3, 16]
ACTIONS = [None] + list(product(range(N), (-1, 0, 1)))
RULES = {k: ACTIONS[a] for k, a in zip(product("ab", range(N)), A_ROW + B_ROW) if a}
EXP = Experiment("aab", N, RULES, "a", 0)
MASKS = range(1 << N)
IDS = range(len(ACTIONS))
CODES = [x for x in IDS if x % 3 != 1]
FIRST = 14
FOLLOW = {0: 1, 3: 16, 6: 32, 7: 4, 11: 2, 15: 2}
GROUPS = (
    [(0, 2), (0, 3), (0, 14), (6, 12)],
    [(3, 14), (2, 14)],
    [(2, 3), (8, 15), (11, 15), (15, 17)],
    [*combinations((5, 9, 18), 2), *combinations((8, 11, 17), 2)],
)


def label(x, m):
    u, v = EXP.profiles[x]
    return 8 * bool(u[0]) + 4 * bool(v[0]) + 2 * bool(u[2] & m) + bool(v[1] & m)


def packets():
    result = {}
    for m in MASKS:
        p = {}
        for x in IDS:
            model = EXP.model(x, m)
            raw = produce(model)
            other, events = literal(model)
            require(raw == other and EXP.read(raw) == EXP.signature(x, m))
            verified = verify(model, raw)
            require(all(verified.outputs(k) == v for k, v in events.items()))
            p[x] = raw
        for x, y in combinations(CODES, 2):
            require((p[x] == p[y]) == (label(x, m) == label(y, m)))
        require(len(set(p.values())) == N + len({p[x] for x in CODES}))
        result[m] = p
    return result


def inspect():
    raw = packets()
    require([x for x in A_ROW if x % 3 == 1] == [])
    require([x for x in B_ROW if x and x % 3 == 0] == [3])
    successful = []
    for m in MASKS:
        parts = defaultdict(list)
        for x in IDS:
            parts[raw[m][x]].append(x)
        if all(any(len({raw[h][x] for x in block}) == len(block) for h in MASKS)
               for block in parts.values() if len(block) > 1):
            successful.append(m)
    require(successful == [FIRST])
    labels = defaultdict(list)
    for x in CODES:
        labels[label(x, FIRST)].append(x)
    require({g for g in labels if len(labels[g]) > 1} == set(FOLLOW))
    for g, mask in FOLLOW.items():
        require(len({raw[mask][x] for x in labels[g]}) == len(labels[g]))
    unmarked = [i for i, y in enumerate(A_ROW) if raw[FIRST][3*i + 2] != raw[FIRST][y]]
    require(unmarked == [1, 2, 3])

    pairs = [p for p in combinations(CODES, 2) if label(p[0], 0) == label(p[1], 0)]
    require(sorted(p for group in GROUPS for p in group) == pairs)
    sep = {(x, y): {m for m in MASKS if raw[m][x] != raw[m][y]} for x, y in pairs}
    for g in GROUPS:
        require(all(sep[p] & sep[q] for p, q in combinations(g, 2)))
    for g, m in zip(GROUPS, (3, 16, 34)):
        require(all(m in sep[p] for p in g))
    independent = [(0, 2), (3, 14), (15, 17), (8, 11)]
    require(all(not (sep[p] & sep[q]) for p, q in combinations(independent, 2)))

    hard = list(combinations((8, 11, 17), 2))
    mandatory = independent[:3]
    for m in MASKS:
        w = 2 * sum(m in sep[p] for p in mandatory) + sum(m in sep[p] for p in hard)
        require(w <= 2)
    weights2 = {3: 2, 16: 2, 34: 2, 4: 1, 10: 1, 14: 1}
    require(all(sum(w for m, w in weights2.items() if m in sep[p]) >= 2 for p in pairs))
    require(sum(weights2.values()) == 9)

    def fail(panel):
        return [p for p in pairs if sep[p].isdisjoint(panel)]

    merges = {}
    for i, j in combinations(range(N), 2):
        panel = [2**i + 2**j] + [2**k for k in range(N) if k not in (i, j)]
        left = fail(panel)
        require(left)
        merges[f"{i},{j}"] = left
    require(not fail([3, 6, 8, 16, 32]))
    require(not fail([1, 4, 14, 16, 34]))
    # The three mandatory families and the queries splitting any
    # hard pair are disjoint. The latter family must supply two queries.
    domains = [sorted(sep[p]) for p in mandatory]
    others = sorted(set().union(*(sep[p] for p in hard)))
    require(others == [4, 6, 8, 10, 12, 14])
    require(sum(map(len, domains)) + len(others) == len(set().union(*domains, others)))
    counts, with_first = Counter(), Counter()
    for triple in product(*domains):
        for duo in combinations(others, 2):
            panel = triple + duo
            if fail(panel):
                continue
            mass = sum(m.bit_count() for m in panel)
            counts[mass] += 1
            if FIRST in panel:
                with_first[mass] += 1
    require((sum(counts.values()), min(counts), counts[7]) == (12096, 7, 11))
    require((sum(with_first.values()), min(with_first)) == (3712, 8))
    profiles = {}
    for x in CODES:
        u, v = EXP.profiles[x]
        profiles[x] = [label(x, 0) // 4, u[2], v[1]]
    return dict(a=A_ROW, b=B_ROW, packets=len(MASKS) * len(IDS), profiles=profiles,
                successful=successful, blocks=labels, follow=FOLLOW, unmarked=unmarked,
                merged_failures=merges, clique=independent, fractional_numerator=9,
                fractional_denominator=2, optimal_by_mass=counts, containing_first_by_mass=with_first)


if __name__ == "__main__":
    print(json.dumps(inspect(), indent=2, sort_keys=True))
