"""A real 13-state positive control before adding triple-after-pair cuts."""
from collections import defaultdict
from itertools import product
import json

from nodoublezero import NoDoubleZero
from control16 import test
from challenge16 import Experiment, literal, produce, require, verify


A = [0, 24, 18, 21, 36, 33, 12, 9, 3, 27, 30, 12, 32]
B = [10, 0, 5, 14, 16, 37, 4, 3, 38, 25, 22, 7, 17]
FIRST = 6160
G = [3, 0, 0, 0, 2, 4, 8, 16, 4148, 2112, 128, 2368, 772, 2576, 1024, 2084]
PAIRS = [(14, 36), (8, 18), (38, 39), (12, 20), (32, 38), (30, 32),
         (27, 29), (3, 26), (11, 21), (9, 23), (5, 24), (0, 2)]


class Weaker(NoDoubleZero):
    def triple_after_pair(self, big):
        pass


def incompatible(exp, pairs):
    used = set()
    sizes = []
    require(len(pairs) == 12)
    for a, b in pairs:
        (u, v), (r, s) = exp.profiles[a], exp.profiles[b]
        require(u[0] == r[0] and v[0] == s[0])
        probes = {f for f in range(1 << 13) if bool(f & u[2]) != bool(f & r[2])
                  or bool(f & v[1]) != bool(f & s[1])}
        require(probes and not probes & used)
        used.update(probes)
        sizes.append(dict(pair=[a, b], separating_masks=len(probes)))
    return sizes


def main():
    control = test(A, B, FIRST, G, Weaker("13-13"))
    panel = [FIRST, 1, 4, 40] + [G[g] for g in (4, 7, 9, 10, 12, 13, 14, 15)]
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
    require(set(blocks) == {0} | set(range(4, 16)))
    for g, ids in blocks.items():
        require(len(ids) in (2, 3) and split(ids, [G[g]]))
        require(all(packets[a, FIRST] == packets[ids[0], FIRST] for a in ids))
    require(len({packets[a, FIRST] for a in range(40)}) == 26)
    require(split(blocks[0], [1]) and split(blocks[11], [1]))
    require(split(blocks[5], [4]) and split(blocks[6], [40]))
    require(blocks[8] == [6, 17, 33] and split(blocks[8], [4, 40]))
    require(len(panel) == 12 and split(range(40), panel))
    print(json.dumps(dict(positive=control, blocks=blocks, checked_packets=len(packets),
                          panel=panel, incompatible=incompatible(exp, PAIRS)), indent=2,
                     sort_keys=True))


if __name__ == "__main__":
    main()
