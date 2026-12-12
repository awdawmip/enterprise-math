"""Two useful binary probes and one common probe save a question on two triples."""
from collections import defaultdict
from itertools import product, combinations
import json

from sample13 import Experiment, literal, produce, require, verify, incompatible, test, NoDoubleZero

A = [0, 21, 18, 36, 33, 9, 12, 35, 3, 27, 30, 20, 32]
B = [7, 13, 22, 5, 4, 23, 3, 14, 35, 25, 0, 37, 31]
FIRST = 6144
G = [1, 0, 0, 0, 4098, 66, 260, 8, 24, 800, 64, 640, 5376, 1536, 1032, 2056]
PAIRS = [(11, 36), (38, 39), (32, 38), (9, 17), (30, 32), (27, 29),
         (3, 26), (23, 35), (8, 18), (12, 20), (5, 21), (0, 2)]
PROTECTED = {4: (5, 21), 6: (8, 18), 8: (14, 33)}


class Weaker(NoDoubleZero):
    def cross_triples(self):
        pass


def main():
    control = test(A, B, FIRST, G, Weaker("13-12"), omit=(15, 24, 6))
    panel = [FIRST, 3, 32, 18] + [G[g] for g in (6, 7, 10, 11, 12, 13, 14, 15)]
    acts = [None] + list(product(range(13), (-1, 0, 1)))
    rules = {key: acts[v] for key, v in zip(product("ab", range(13)), A + B) if v}
    exp = Experiment("aab", 13, rules, "a", 0)
    require(all(not x or x % 3 != 1 for x in A))
    require([x for x in B if x and x % 3 == 0] == [3])
    masks = sorted(set(G + panel))
    packets = {}
    for a, f in product(range(len(acts)), masks):
        model = exp.model(a, f)
        packet = produce(model)
        other, events = literal(model)
        require(other == packet and exp.read(packet) == exp.signature(a, f))
        checked = verify(model, packet)
        require(all(checked.outputs(key) == answer for key, answer in events.items()))
        packets[a, f] = packet

    def split(ids, fs):
        return len(ids) == len({tuple(packets[a, f] for f in fs) for a in ids})

    blocks = defaultdict(list)
    for a, act in enumerate(acts):
        if act is not None and act[1] == -1:
            continue
        u, v = exp.profiles[a]
        g = 8 * bool(u[0]) + 4 * bool(v[0]) + 2 * bool(u[2] & FIRST) + bool(v[1] & FIRST)
        blocks[g].append(a)
    require(set(blocks) == {0} | (set(range(4, 16)) - {5}))
    for g, ids in blocks.items():
        require(len(ids) == 2 + (g in PROTECTED) and split(ids, [G[g]]))
        require(all(packets[a, FIRST] == packets[ids[0], FIRST] for a in ids))
    require(len({packets[a, FIRST] for a in range(40)}) == 25)
    require(split(blocks[0], [3]) and split(blocks[9], [32]))
    require(split(PROTECTED[4], [18]) and split(PROTECTED[8], [18]))
    require(split(blocks[4], [3, 18]) and split(blocks[8], [32, 18]))
    require(len(panel) == 12 and split(range(40), panel))

    def answer(a, f):
        u, v = exp.profiles[a]
        return u[0], v[0], bool(u[2] & f), bool(v[1] & f)

    helpful = {g: set() for g in PROTECTED}
    for f in range(1 << 13):
        solved = [g for g, ids in blocks.items()
                  if len(ids) == 2 and answer(ids[0], f) != answer(ids[1], f)]
        require(len(solved) <= 1)
        if solved:
            for g, (a, b) in PROTECTED.items():
                require(set((a, b)) < set(blocks[g]) and answer(a, f) == answer(b, f))
                if len({answer(row, f) for row in blocks[g]}) == 2:
                    helpful[g].add(solved[0])
    require(all(len(v) > 1 for v in helpful.values()))
    merges = []
    for i, j in combinations(range(13), 2):
        fs = [(1 << i) | (1 << j)] + [1 << v for v in range(13) if v not in (i, j)]
        if len({tuple(answer(a, f) for f in fs) for a in range(40)}) == 40:
            merges.append((i, j))
    require(merges == [(1, 4)])
    print(json.dumps(dict(positive=control, blocks=blocks, checked_packets=len(packets),
                          panel=panel, incompatible=incompatible(exp, PAIRS), merges=merges,
                          protected=PROTECTED, useful={k: sorted(v) for k, v in helpful.items()}),
                     indent=2, sort_keys=True))


if __name__ == "__main__":
    main()
