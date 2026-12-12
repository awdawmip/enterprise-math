"""A 15-state table whose unique adaptive first probe is absent from all optimal fixed panels."""
from collections import defaultdict
from functools import lru_cache
from itertools import combinations, permutations, product
import json

from fourteen import FourteenBlocks
from challenge16 import Experiment, literal, produce, require, verify
from control16 import test


N = 15
A = [0, 17, 6, 24, 27, 33, 9, 42, 15, 12, 18, 45, 3, 39, 23]
B = [25, 20, 3, 40, 19, 34, 0, 35, 4, 10, 7, 29, 43, 37, 28]
FIRST = 16416
G = [1, 0, 4, 0, 64, 512, 256, 1024, 8, 16, 2048, 2, 4096, 8192, 128, 2056]
ACTIONS = [None] + list(product(range(N), (-1, 0, 1)))
CODES = [a for a in range(3*N+1) if a % 3 != 1]
# Each row gives a name, two action codes, and the forbidden-name mask.
REQUIREMENTS = [
    (0, 0, 2, 0), (1, 5, 17, 32765), (2, 6, 8, 67), (3, 11, 24, 12757),
    (4, 14, 27, 1383), (6, 9, 20, 5), (7, 23, 42, 12629), (8, 15, 26, 85),
    (9, 12, 29, 29149), (10, 18, 32, 31741), (11, 30, 36, 29661),
    (12, 3, 38, 341), (13, 39, 41, 4437),
]
SINGLE_TREE = (3, {0: (0, {1: (2, {})}), 4: (4, {4: (6, {}), 7: (8, {})}),
                   5: (10, {}), 7: (9, {}), 8: (1, {9: (4, {})}), 10: (1, {9: (5, {})}),
                   11: (9, {11: (11, {})}), 12: (7, {12: (12, {}), 15: (14, {}), 13: (13, {})}),
                   13: (11, {})})


def joint_probe(triple, binary, row):
    # Try all distinct post-probe two-bit outputs on the triple, then choose
    # a field and a direction that separates the other two rows.
    for answers in permutations(range(4), len(triple)):
        avoid, need = 0, []
        for a, bits in zip(triple, answers):
            for field, bit in zip(row[a], (2, 1)):
                if bits & bit:
                    need.append(field)
                else:
                    avoid |= field
        for x, y in permutations(binary):
            for lower, upper in zip(row[x], row[y]):
                probe = ((1 << N) - 1) ^ (avoid | lower)
                if probe & upper and all(probe & mask for mask in need):
                    return probe
    return None


def main():
    rules = {key: ACTIONS[v] for key, v in zip(product("ab", range(N)), A + B) if v}
    exp = Experiment("aab", N, rules, "a", 0)
    require(all(a % 3 != 1 for a in A))
    require([b for b in B if b and b % 3 == 0] == [3])

    def label(a, f):
        u, v = exp.profiles[a]
        return 8 * bool(u[0]) + 4 * bool(v[0]) + 2 * bool(u[2] & f) + bool(v[1] & f)

    def blocks(f, ids=CODES):
        parts = defaultdict(list)
        for a in ids:
            parts[label(a, f)].append(a)
        return dict(parts)

    @lru_cache(None)
    def one(ids):
        if len(ids) > 4:
            return False
        return any(len(blocks(f, ids)) == len(ids) for f in range(1 << N))

    base = blocks(FIRST)
    require(set(base) == set(range(16)) - {1, 3})
    pairs = {g: v for g, v in base.items() if len(v) == 2}
    trios = {g: v for g, v in base.items() if len(v) == 3}
    require(len(pairs) == 11)
    require(trios == {8: [11, 21, 24], 10: [30, 33, 36], 15: [35, 44, 45]})
    helpers = {g: [set() for _ in range(3)] for g in trios}
    common = []
    candidates, success = [], []
    for f in range(1 << N):
        ans = {a: label(a, f) for a in CODES}
        uncut = []
        for i, a, b, forbidden in REQUIREMENTS:
            actual = ans[a] != ans[b]
            require(actual == (bool(f & (1 << i)) and not f & forbidden))
            if not actual:
                uncut.append(ans[a])
        require(len(uncut) >= 12)
        if len(uncut) == len(set(uncut)):
            candidates.append(f)
        if all(one(tuple(ids)) for ids in blocks(f).values()):
            success.append(f)
        solved = [g for g, (a, b) in pairs.items() if ans[a] != ans[b]]
        require(len(solved) <= 1)
        for g, ids in trios.items():
            resolved = len({ans[a] for a in ids}) == 3
            if g == 15:
                require(resolved == (not f & 29141 and bool(f & 2048) and bool(f & 520)))
            if resolved and solved:
                common.append((g, solved[0], f))
            for j, (a, b) in enumerate(combinations(ids, 2)):
                if ans[a] != ans[b]:
                    helpers[g][j].update(solved)
    require(candidates == [16416, 17408, 17440] and success == [FIRST])
    require(all(blocks(f)[11] == [5, 17, 33] for f in candidates[1:]))
    require(not helpers[8][1] and not helpers[10][1])
    require(helpers[15] == [{5}, {5}, {5}])
    require(all((g, h) == (15, 5) for g, h, f in common))
    require((15, 5, 2560) in common)
    require(all(len({label(a, G[g]) for a in ids}) == 3 for g, ids in trios.items()))
    require(all(label(a, G[g]) == label(b, G[g]) for g in trios for a, b in pairs.values()))

    fields = {a: [exp.profiles[a][0][2], exp.profiles[a][1][1]] for a in CODES}
    predicted = []
    for g, triple in trios.items():
        for h, binary in pairs.items():
            f = joint_probe(triple, binary, fields)
            if f is not None:
                require(len(blocks(f, triple)) == 3 and len(blocks(f, binary)) == 2)
                predicted.append((g, h))
    require(set(predicted) == {(g, h) for g, h, f in common})
    require(len(common) == 8)
    unmarked = [i for i in range(N) if label(A[i], FIRST) != label(3*i+2, FIRST)]
    require(unmarked == [5, 14])

    def distinguish(panel):
        return len({tuple(label(a, f) for f in panel) for a in CODES}) == len(CODES)

    def partition(groups):
        used = set().union(*groups)
        return [sum(1 << i for i in group) for group in groups] + [
            1 << i for i in range(N) if i not in used]

    sparse = []
    for triple in combinations(range(N), 3):
        if distinguish(partition([triple])):
            sparse.append([triple])
    for a, b, c, d in combinations(range(N), 4):
        for groups in ([(a, b), (c, d)], [(a, c), (b, d)], [(a, d), (b, c)]):
            if distinguish(partition(groups)):
                sparse.append(groups)
    require(sparse == [[(3, 5, 14)]] + [[(3, 14), (5, j)] for j in (7, 8, 9, 11, 12, 13)])
    complement = [FIRST] + [1 << i for i in range(N) if i not in (5, 14)]
    require(distinguish(complement))
    panel_after_help = [FIRST, 2560] + [G[g] for g in sorted(base) if g not in (5, 15)]
    require(len(panel_after_help) == 14 and distinguish(panel_after_help))

    masks = set(G + [FIRST, 2560] + [1 << i for i in range(N)])
    for groups in sparse:
        masks.update(partition(groups))
    packets = {}
    for a, f in product(range(len(ACTIONS)), sorted(masks)):
        model = exp.model(a, f)
        packet = produce(model)
        other, events = literal(model)
        require(packet == other and exp.read(packet) == exp.signature(a, f))
        checked = verify(model, packet)
        require(all(checked.outputs(k) == v for k, v in events.items()))
        packets[a, f] = packet
    all_ids = range(len(ACTIONS))

    def split(ids, fs):
        return len(ids) == len({tuple(packets[a, f] for f in fs) for a in ids})

    for f in masks:
        by_label = blocks(f)
        require(len({packets[a, f] for a in all_ids}) == N + len(by_label))
        for ids in by_label.values():
            require(len({packets[a, f] for a in ids}) == 1)
    for g, ids in base.items():
        require(split(ids, [G[g]]))
    require(split(base[5], [2560]) and split(base[15], [2560]))
    require(all(split(all_ids, partition(groups)) for groups in sparse))
    require(split(all_ids, complement) and split(all_ids, panel_after_help))

    def depth(ids, node):
        name, branches = node
        sub = blocks(1 << name, ids)
        require(set(branches) == {g for g, s in sub.items() if len(s) > 1})
        return 1 + max((depth(sub[g], child) for g, child in branches.items()), default=0)

    require(depth(CODES, SINGLE_TREE) == 3)
    model = test(A, B, FIRST, G, FourteenBlocks("all"), omit=(21, 33))
    result = dict(blocks=base, probes=G, requirements=REQUIREMENTS,
                  first_candidates=candidates, successful_firsts=success,
                  helpers_by_pair={g: list(map(sorted, v)) for g, v in helpers.items()},
                  joint_triple_and_binary=common, unmarked=unmarked, sparse_optima=sparse,
                  panels_checked=4550, singleton_tree=SINGLE_TREE,
                  initial_conditions=model, masks=1 << N, checked_packets=len(packets))
    print(json.dumps(result, indent=2, sort_keys=True))


if __name__ == "__main__":
    main()
