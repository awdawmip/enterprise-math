"""A positive control for the complement witness, omitting the co-probe bans."""
from collections import defaultdict
from functools import lru_cache
from itertools import combinations, product
import json

from cover15 import Complement
from challenge import A, B, FIRST, G, N, ACTIONS, CODES
from challenge16 import Experiment, literal, produce, require, verify
from control16 import test


class Trial(Complement):
    def gap_panel(self):
        pass

    def gap_redundancies(self):
        self.paired = [self.both(self.mark[i], self.any(
            self.both(flag, -self.big[g]) for g, flag in enumerate(self.A[i])))
                       for i in self.R]
        self.panel_witness()
        for (_, _, take), index in zip(self.chosen, (14, 29)):
            self.add(take[index])


REQUIREMENTS = [
    (0, 0, 2, 0), (1, 5, 17, 30197), (2, 6, 8, 67), (4, 14, 27, 1383),
    (5, 44, 45, 29141), (6, 9, 20, 5), (7, 23, 42, 12629), (8, 15, 26, 85),
    (10, 18, 32, 29173), (12, 3, 38, 341), (13, 39, 41, 4437), (14, 23, 44, 12757),
]
SINGLE_TREE = (5, {0: (0, {}), 2: (2, {}), 4: (1, {4: (9, {}), 6: (6, {})}),
                   6: (8, {}), 7: (10, {}), 8: (3, {11: (9, {})}), 9: (4, {}),
                   10: (1, {}), 11: (1, {}), 12: (7, {12: (12, {}), 13: (13, {}), 15: (14, {})}),
                   13: (11, {})})


def main():
    b, follow = B.copy(), G.copy()
    b[5], b[14] = 40, 17
    follow[5], follow[8], follow[10], follow[15] = 2592, 40, 2080, 2592
    require([x for x in b if x and x % 3 == 0] == [3])

    def table(vals):
        rules = {key: ACTIONS[v] for key, v in zip(product("ab", range(N)), A + vals) if v}
        return Experiment("aab", N, rules, "a", 0)

    old = table(B)
    exp = table(b)

    def label(a, f, machine=exp):
        u, v = machine.profiles[a]
        return 8 * bool(u[0]) + 4 * bool(v[0]) + 2 * bool(u[2] & f) + bool(v[1] & f)

    def blocks(f, ids=CODES, prior=False):
        parts = defaultdict(list)
        for a in ids:
            parts[label(a, f, old if prior else exp)].append(a)
        return dict(parts)

    @lru_cache(None)
    def one(ids, prior=False):
        if len(ids) > 4:
            return False
        return any(len(blocks(f, ids, prior)) == len(ids) for f in range(1 << N))

    def depth(ids, node):
        name, branches = node
        sub = blocks(1 << name, ids)
        require(set(branches) == {g for g, s in sub.items() if len(s) > 1})
        return 1 + max((depth(sub[g], child) for g, child in branches.items()), default=0)

    require(all(label(a, FIRST) == label(a, FIRST, old) for a in CODES))
    base = blocks(FIRST)
    require(len(base) == 14 and min(map(len, base.values())) == 2)
    require(depth(CODES, SINGLE_TREE) == 3)
    unmarked = [i for i in range(N) if label(3*i+2, FIRST) != label(A[i], FIRST)]
    require(unmarked == [5, 14])
    fields = {a: [exp.profiles[a][0][2], exp.profiles[a][1][1]] for a in CODES}
    witnesses = []
    for g, ids in base.items():
        for a, c in combinations(ids, 2):
            m, u = fields[a]
            r, v = fields[c]
            d = (m ^ r) | (u ^ v)
            if d & ~FIRST == 0:
                witnesses.append([g, a, c, d])
    require(witnesses == [[15, 44, 45, 32]])
    success, old_success, changed = [], [], []
    old_pair_split = []
    shared_panel = sorted({FIRST} | {follow[g] for g in base})
    require(len(shared_panel) == 14)
    for g, ids in base.items():
        f = follow[g]
        require(len(blocks(f, ids)) == len(ids))
        require(all(label(a, f) == label(a, f, old) for a in ids))
    for f in range(1 << N):
        before = tuple(label(a, f, old) for a in CODES)
        after = tuple(label(a, f) for a in CODES)
        if before != after:
            require(any((p == r) != (q == s) for (p, q), (r, s)
                        in combinations(zip(before, after), 2)))
            changed.append(f)
        if label(30, f, old) != label(36, f, old):
            require(before != after)
            old_pair_split.append(f)
        hit = 0
        for i, a, c, forbidden in REQUIREMENTS:
            separated = label(a, f) != label(c, f)
            require(separated == (bool(f & (1 << i)) and not f & forbidden))
            hit += separated
        require(hit <= 1)
        if all(one(tuple(rows)) for rows in blocks(f).values()):
            success.append(f)
        if all(one(tuple(rows), True) for rows in blocks(f, prior=True).values()):
            old_success.append(f)
    require(success == old_success == [FIRST] and len(changed) == 36)
    require(set(shared_panel).intersection(changed) == {2080})
    require([a for a in CODES if label(a, 2080) != label(a, 2080, old)] == [45])
    require(len(old_pair_split) == 8)
    common = [1, 10, 4, 16, 2592, 64, 128, 256, 1024, 4096, 8192]
    panels = [common + [16384], common + [FIRST]]
    require([sum(f.bit_count() for f in panel) for panel in panels] == [15, 16])
    masks = set(follow + changed + common + [FIRST, 1536] + [1 << i for i in range(N)])

    def actual(machine):
        packets = {}
        for a, f in product(range(len(ACTIONS)), sorted(masks)):
            model = machine.model(a, f)
            packet = produce(model)
            other, events = literal(model)
            require(packet == other and machine.read(packet) == machine.signature(a, f))
            checked = verify(model, packet)
            require(all(checked.outputs(k) == v for k, v in events.items()))
            packets[a, f] = packet
        return packets

    packets = actual(exp)
    before = actual(old)

    def split(ids, fs):
        return len(ids) == len({tuple(packets[a, f] for f in fs) for a in ids})

    all_ids = range(len(ACTIONS))
    for f in masks:
        by_label = blocks(f)
        require(len({packets[a, f] for a in all_ids}) == N + len(by_label))
        for ids in by_label.values():
            require(len({packets[a, f] for a in ids}) == 1)
        require(len({before[a, f] for a in all_ids}) == N + len(blocks(f, prior=True)))
        for a, c in combinations(CODES, 2):
            require((before[a, f] == before[c, f]) == (label(a, f, old) == label(c, f, old)))
        differs = any((before[a, f] == before[c, f]) != (packets[a, f] == packets[c, f])
                      for a, c in combinations(all_ids, 2))
        require(differs == (f in changed))
    for g, ids in base.items():
        require(split(ids, [follow[g]]))
        require(len({before[a, follow[g]] for a in ids}) == len(ids))
    require(all(split(all_ids, panel) for panel in panels))
    require(split(all_ids, shared_panel))
    require(len({tuple(before[a, f] for f in shared_panel) for a in all_ids}) == len(all_ids))
    require(all(split(base[g], [1536]) for g in (5, 7)))
    marked_panel = [FIRST] + [1 << i for i in range(N) if i not in unmarked]
    require(not split([44, 45], marked_panel))
    record = dict(changed_b=b, probes=follow, successful_firsts=success, unmarked=unmarked,
                  shared_panel=shared_panel, changed_partitions=changed, old_pair_splits=old_pair_split,
                  complement_witnesses=witnesses, blocks=base, requirements=REQUIREMENTS,
                  panels=panels, singleton_tree=SINGLE_TREE, checked_packets=len(packets)+len(before),
                  masks=1 << N, positive_control=test(A, b, FIRST, follow, Trial("all")))
    print(json.dumps(record, indent=2, sort_keys=True))


if __name__ == "__main__":
    main()
