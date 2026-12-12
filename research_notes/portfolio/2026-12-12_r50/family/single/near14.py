"""A 14-state machine with exactly 13 mutually exclusive natural requirements."""
from collections import defaultdict
from functools import lru_cache
from itertools import combinations, product
import json
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "sixteen"))
from challenge16 import Experiment, literal, produce, require, verify


N = 14
A = [0, 24, 38, 6, 18, 15, 30, 42, 33, 27, 36, 41, 5, 29]
B = [10, 20, 2, 19, 7, 8, 3, 11, 38, 0, 13, 13, 31, 7]
FIRST = 12288
ACTIONS = [None] + list(product(range(N), (-1, 0, 1)))
CODES = [i for i in range(3*N+1) if i % 3 != 1]
PAIRS = [(3*i+2, A[i]) for i in range(N)]


def main():
    rules = {key: ACTIONS[v] for key, v in zip(product("ab", range(N)), A + B) if v}
    exp = Experiment("aab", N, rules, "a", 0)
    require(all(a % 3 != 1 for a in A))
    require([b for b in B if b and b % 3 == 0] == [3])

    def label(a, mask):
        u, v = exp.profiles[a]
        return 8 * bool(u[0]) + 4 * bool(v[0]) + 2 * bool(u[2] & mask) + bool(v[1] & mask)

    def blocks(first):
        by_label = defaultdict(list)
        for code in CODES:
            by_label[label(code, first)].append(code)
        return by_label

    @lru_cache(None)
    def best(ids):
        if len(ids) > 4:
            return None
        if len(ids) < 2:
            return 0
        return min((f for f in range(1 << N) if len({label(a, f) for a in ids}) == len(ids)),
                   key=int.bit_count, default=None)

    successful = {}
    for f in range(1 << N):
        bs = blocks(f)
        if all(best(tuple(ids)) is not None for ids in bs.values()):
            successful[f] = {g: best(tuple(ids)) for g, ids in bs.items() if len(ids) > 1}
    require(list(successful) == [FIRST])
    follow = successful[FIRST]
    require(len(follow) == 12 and follow[12] == 2304)
    limits = [0, 713, 4811, 67, 111, 4831, 513, 16255, 1151, 1407, 2175, 10111, 715, 1919]
    for i, (a, b) in enumerate(PAIRS):
        for f in range(1 << N):
            splits = bool(f & (1 << i)) and not f & limits[i]
            require(splits == (label(a, f) != label(b, f)))
    edges = [(i, j) for i, j in combinations(range(N), 2)
             if not limits[i] & (1 << j) and not limits[j] & (1 << i)]
    require(edges == [(4, 12), (8, 12), (10, 12), (11, 12), (12, 13)])
    block = blocks(FIRST)[12]
    require(block == [3, 26, 33])
    valid = [f for f in range(1 << N) if len({label(a, f) for a in block}) == 3]
    require(valid == [f for f in range(1 << N) if f & 2304 == 2304 and f | 15232 == 15232])
    profiles = {a: [exp.profiles[a][0][2], exp.profiles[a][1][1]] for a in block}
    require(profiles == {3: [75, 75], 26: [3455, 1407], 33: [3199, 1151]})
    singleton = [1 << i for i in range(N)]
    merges = [(1 << i) | (1 << j) for i, j in edges]
    masks = sorted(set(singleton + merges + list(follow.values()) + [FIRST]))
    packets = {}
    for a, f in product(range(len(ACTIONS)), masks):
        model = exp.model(a, f)
        packet = produce(model)
        other, events = literal(model)
        require(other == packet and exp.read(packet) == exp.signature(a, f))
        checked = verify(model, packet)
        require(all(checked.outputs(k) == v for k, v in events.items()))
        packets[a, f] = packet

    def split(ids, fs):
        return len(ids) == len({tuple(packets[a, f] for f in fs) for a in ids})

    all_ids = range(len(ACTIONS))
    for f in masks:
        codes = blocks(f)
        require(len({packets[a, f] for a in all_ids}) == N + len(codes))
        for ids in codes.values():
            require(len({packets[a, f] for a in ids}) == 1)
    for g, ids in blocks(FIRST).items():
        if len(ids) > 1:
            require(split(ids, [follow[g]]))
    panel = [FIRST] + list(follow.values())
    require(len(panel) == 13 and split(all_ids, panel))
    for merge in merges:
        require(split(all_ids, [merge] + [f for f in singleton if not f & merge]))

    # A singleton-only tree. Each pair gives a name and branches that require
    # another question, indexed by the four-bit answer at this node.
    tree = (9, {0: (0, {}), 12: (8, {12: (2, {}), 15: (11, {})}),
                3: (12, {2: (1, {}), 3: (2, {})}), 6: (2, {4: (3, {}), 7: (4, {})}),
                9: (0, {11: (5, {})}), 11: (1, {10: (6, {}), 11: (7, {})}),
                15: (11, {13: (13, {})}), 14: (10, {})})

    def depth(ids, node):
        name, branches = node
        sub = defaultdict(list)
        for a in ids:
            sub[label(a, 1 << name)].append(a)
        require(set(branches) == {g for g, s in sub.items() if len(s) > 1})
        return 1 + max((depth(sub[g], b) for g, b in branches.items()), default=0)

    require(depth(CODES, tree) == 3)
    result = dict(unique_first=FIRST, follow=follow, blocks=blocks(FIRST), legal_for_12=valid,
                  profiles_for_12=profiles, blockers=limits, compatible_natural_pairs=edges,
                  singleton_tree=tree, checked_packets=len(packets), masks=1 << N)
    print(json.dumps(result, sort_keys=True, indent=2))


if __name__ == "__main__":
    main()
