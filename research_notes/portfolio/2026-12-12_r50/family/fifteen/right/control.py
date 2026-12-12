"""Two successful first probes on one table. Only one extends to an optimal fixed panel."""
from collections import defaultdict
from functools import lru_cache
from hashlib import sha256
from itertools import product
import json

from right15 import RightFifteen
from challenge16 import Experiment, literal, produce, require, verify


N = 15
A = [0, 36, 6, 24, 33, 30, 6, 9, 42, 18, 21, 45, 3, 39, 2]
B = [28, 23, 3, 14, 31, 22, 25, 13, 0, 4, 10, 7, 34, 37, 11]
FIRST, OTHER = 18496, 18752
G = [1, 0, 4, 1, 128, 8, 512, 1024, 16424, 32, 16, 2, 4096, 8192, 256, 2048]
SINGLE = G.copy()
SINGLE[8] = 8
PANEL = [2, 8, 16, 32, 65, 128, OTHER, 512, 1024, 2048, 4096, 8192, 16388]
ACTIONS = [None] + list(product(range(N), (-1, 0, 1)))
CODES = [3 * i + d for d in (3, 2) for i in range(N)] + [0]


class WithoutTripleTest(RightFifteen):
    def triple_after_edge(self, big, has_triple):
        pass


def label(exp, a, f):
    u, v = exp.profiles[a]
    return 8 * bool(u[0]) + 4 * bool(v[0]) + 2 * bool(u[2] & f) + bool(v[1] & f)


def assignment(exp):
    form = WithoutTripleTest("src")
    fixed = {1}

    def fix(x, value):
        y = x if value else -x
        require(-y not in fixed)
        fixed.add(y)

    def mask(row, bits):
        for i, x in enumerate(row):
            fix(x, bits & (1 << i))

    def fields(a):
        u, v = exp.profiles[a]
        return u[2], v[1]

    mask(form.F, FIRST)
    for row, bits in zip(form.G, G):
        mask(row, bits)
    for i, code in enumerate(A + B):
        tag = exp.tags[N + i]
        require(tag != exp.first)
        # R48 excludes the cut cell, while X and Y include it.
        mask((form.X + form.Y)[i], exp.colors[N + i] | int(tag == exp.first + 1))
        fix((form.xq + form.yq)[i], tag == exp.first + 1)
        fix((form.T + form.P)[i], 1 <= tag <= 2 * N)
        if i:
            dst = None
            if code:
                j, step = ACTIONS[code]
                side = i // N + step
                if side < 2:
                    dst = side * N + j
            for e in form.choices[i]:
                fix(e, form.transitions[e] == dst)
    for i, code in enumerate(A):
        for row, bits in zip((form.U[i], form.V[i]), fields(code)):
            mask(row, bits)
    for a, col, rows in zip(CODES, form.cols, form.rows):
        mask(col, 1 << label(exp, a, FIRST))
        for row, bits in zip(rows, fields(a)):
            mask(row, bits)
    # Block 1 is empty. Fill its two unused rows arbitrarily.
    for rows in form.duos[1]:
        for row in rows:
            mask(row, 0)
    pending = form.clauses
    while pending:
        size = len(fixed)
        todo = []
        for clause in pending:
            if any(x in fixed for x in clause):
                continue
            rest = [x for x in clause if -x not in fixed]
            if not rest:
                raise ValueError("violated clause", clause)
            if len(rest) == 1:
                fix(rest[0], True)
            else:
                todo.append(clause)
        require(not todo or len(fixed) > size)
        pending = todo
    require(all(any(x in fixed for x in c) for c in form.clauses))
    data = bytes(int(i in fixed) for i in range(1, form.top + 1))
    return dict(variables=form.top, clauses=len(form.clauses),
                assignment_sha256=sha256(data).hexdigest())


def main():
    rules = {key: ACTIONS[v] for key, v in zip(product("ab", range(N)), A + B) if v}
    exp = Experiment("aab", N, rules, "a", 0)
    require(all(a % 3 != 1 for a in A))
    require([b for b in B if b and b % 3 == 0] == [3])

    def blocks(f):
        by_label = defaultdict(list)
        for a in sorted(CODES):
            by_label[label(exp, a, f)].append(a)
        return by_label

    @lru_cache(None)
    def one_probe(ids):
        if len(ids) > 4:
            return False
        if len(ids) < 2:
            return True
        return any(len({label(exp, a, f) for a in ids}) == len(ids) for f in range(1 << N))

    first, other = blocks(FIRST), blocks(OTHER)
    require(set(first) == set(other) == set(range(16)) - {1})
    require(first[8] == [11, 24, 27] and other[14] == [42])
    require(all(len(ids) == 2 for g, ids in first.items() if g != 8))
    require(sum(len(ids) > 1 for ids in other.values()) == 14)
    pairs = {g: ids for g, ids in first.items() if len(ids) == 2}
    success, neighbors = [], set()
    counts = {g: 0 for g in pairs}
    for f in range(1 << N):
        solved = [g for g, (a, b) in pairs.items() if label(exp, a, f) != label(exp, b, f)]
        for g in solved:
            counts[g] += 1
        require(len(solved) <= 2)
        if len(solved) == 2:
            require(3 in solved)
            neighbors.update(set(solved) - {3})
        if all(one_probe(tuple(ids)) for ids in blocks(f).values()):
            success.append(f)
    require(success == [FIRST, OTHER])
    require(neighbors == set(pairs) - {3} and min(counts.values()) > 0)

    records = {}
    for a, f in product(range(len(ACTIONS)), sorted(set([FIRST, 9] + G + SINGLE + PANEL))):
        model = exp.model(a, f)
        packet = produce(model)
        other_packet, events = literal(model)
        require(other_packet == packet and exp.read(packet) == exp.signature(a, f))
        checked = verify(model, packet)
        require(all(checked.outputs(k) == answer for k, answer in events.items()))
        records[a, f] = packet

    def split(ids, fs):
        return len({tuple(records[a, f] for f in fs) for a in ids}) == len(ids)

    for f, partition in ((FIRST, first), (OTHER, other)):
        require(len({records[a, f] for a in range(len(ACTIONS))}) == N + len(partition))
        for g, ids in partition.items():
            require(len({records[a, f] for a in ids}) == 1 and split(ids, [SINGLE[g]]))
            if f == FIRST:
                require(split(ids, [G[g]]))
    require(len(PANEL) == 13 and OTHER in PANEL and split(range(len(ACTIONS)), PANEL))
    require(not any(split(pair, [G[8]]) for pair in pairs.values()))
    require(all(split(first[g], [8]) for g in (3, 5, 8)))
    require(all(split(first[g], [2]) for g in (3, 11)))
    require(split(first[0], [9]) and split(first[9], [32]))
    require(split(first[8], [9, 32]) and not any(split(first[8], [f]) for f in (9, 32)))
    result = dict(first=FIRST, second=OTHER, blocks=first, other_blocks=other,
                  neighbors_of_3=sorted(neighbors), binary_masks=counts, panel=PANEL,
                  checked_packets=len(records), projection_masks=1 << N,
                  all_successful_firsts=success, before_triple_test=assignment(exp))
    print(json.dumps(result, sort_keys=True, indent=2))


if __name__ == "__main__":
    main()
