"""An actual left-exit machine meeting the 15-block constraints before helper counts."""
from collections import defaultdict
from hashlib import sha256
from itertools import combinations, product
import json

from left import LeftFifteen
from challenge16 import Experiment, literal, produce, verify


A = [0, 4, 39, 14, 9, 6, 36, 33, 12, 45, 15, 27, 3, 24, 42]
B = [17, 19, 16, 10, 4, 20, 34, 31, 28, 0, 25, 8, 19, 37, 40]
FIRST = 4360
FOLLOW = [3, 0, 145, 4352, 13569, 32, 8708, 2048, 48, 129, 72, 4, 3, 16384, 512, 4096]
REPLACE = {9: 384, 15: 4096}
N = 15
ACTIONS = [None] + list(product(range(N), (-1, 0, 1)))


class WithoutCount(LeftFifteen):
    def count_helpers(self):
        pass


def require(ok):
    if not ok:
        raise ValueError("failed left control")


def fields(exp, a):
    u, v = exp.profiles[a]
    return u[2], v[1]


def label(exp, a):
    u, v = exp.profiles[a]
    return 8 * bool(u[0]) + 4 * bool(v[0]) + 2 * bool(u[2] & FIRST) + bool(v[1] & FIRST)


def assignment(exp):
    p = WithoutCount("left15")
    fixed = {1}

    def fix(x, value):
        y = x if value else -x
        require(-y not in fixed)
        fixed.add(y)

    def mask(vector, bits):
        for j, x in enumerate(vector):
            fix(x, bits & (1 << j))

    mask(p.F, FIRST)
    for row, probe in zip(p.G, FOLLOW):
        mask(row, probe)
    for i, code in enumerate(A + B):
        # The public graph is cut at both occurrences of the hidden key.
        tag = exp.tags[N + i]
        require(tag != exp.first)
        # The R48 colour excludes the cut vertex. X,Y include it.
        mask((p.X + p.Y)[i], exp.colors[N + i] | int(tag == exp.first + 1))
        fix((p.xq + p.yq)[i], tag == exp.first + 1)
        fix((p.T + p.P)[i], 1 <= tag <= 2 * N)
        if not i:
            continue
        dst = None
        if code:
            j, step = ACTIONS[code]
            side = i // N + step
            if side >= 0:
                dst = side * N + j
        for e in p.choices[i]:
            fix(e, p.transitions[e] == dst)
    for i, code in enumerate(A):
        for row, bits in zip((p.U[i], p.V[i]), fields(exp, code)):
            mask(row, bits)
    members = [[] for _ in range(16)]
    ids = [3 * i + k for k in (3, 2) for i in range(N)] + [0, 4]
    for a, col, row in zip(ids, p.cols, p.rows):
        g = label(exp, a)
        mask(col, 1 << g)
        members[g].append(a)
        for u, bits in zip(row, fields(exp, a)):
            mask(u, bits)
    for g, block in enumerate(members):
        fix(p.leftout[g], False)
        if not block:
            for row in p.duos[g]:
                for u in row:
                    mask(u, 0)
        for j, (d, support) in enumerate(p.dy[g]):
            union = 0
            meet = (1 << N) - 1 if block else 0
            for a in block:
                bits = fields(exp, a)[j]
                union |= bits
                meet &= bits
            mask(d, union ^ meet)
            mask(support, union)
    pending = p.clauses
    while pending:
        size = len(fixed)
        todo = []
        for clause in pending:
            if any(t in fixed for t in clause):
                continue
            free = [t for t in clause if -t not in fixed]
            if not free:
                raise ValueError("unsatisfied clause", clause)
            if len(free) == 1:
                fix(free[0], True)
            else:
                todo.append(clause)
        require(not todo or len(fixed) > size)
        pending = todo
    require(all(any(t in fixed for t in c) for c in p.clauses))
    data = bytes(int(i in fixed) for i in range(1, p.top + 1))
    return dict(variables=p.top, clauses=len(p.clauses), assignment_sha256=sha256(data).hexdigest())


def main():
    rules = {k: ACTIONS[a] for k, a in zip(product("ab", range(N)), A + B) if a}
    require([a for a in A if a % 3 == 1] == [4] and not any(a and a % 3 == 0 for a in B))
    exp = Experiment("aab", N, rules, "a", 0)
    blocks = defaultdict(list)
    for a, act in enumerate(ACTIONS):
        if act is None or act[1] >= 0 or a == 4:
            blocks[label(exp, a)].append(a)
    require(set(blocks) == set(range(16)) - {1})
    require(all(2 <= len(ids) <= 3 for ids in blocks.values()))
    pairs = {g: ids for g, ids in blocks.items() if len(ids) == 2}
    triples = {g: ids for g, ids in blocks.items() if len(ids) == 3}
    require(triples == {3: [11, 12, 26], 8: [6, 17, 30]})
    panel = [FIRST] + [REPLACE.get(g, FOLLOW[g]) for g in sorted(pairs) if g != 12]
    require(len(panel) == 13)
    packets = {}
    for a in range(len(ACTIONS)):
        for mask in sorted(set(panel + FOLLOW)):
            model = exp.model(a, mask)
            packet = produce(model)
            other, events = literal(model)
            require(packet == other and exp.read(packet) == exp.signature(a, mask))
            checked = verify(model, packet)
            require(all(checked.outputs(k) == v for k, v in events.items()))
            packets[a, mask] = packet

    def split(ids, fs):
        return len({tuple(packets[a, f] for f in fs) for a in ids}) == len(ids)

    require(split(range(len(ACTIONS)), panel))
    require(len({packets[a, FIRST] for a in range(len(ACTIONS))}) == 29)
    for g, ids in blocks.items():
        require(len({packets[a, FIRST] for a in ids}) == 1 and split(ids, [FOLLOW[g]]))
    for g in triples:
        require(not any(split(ids, [FOLLOW[g]]) for ids in pairs.values()))
    require(split(triples[3], list(REPLACE.values())))
    for h, mask in REPLACE.items():
        require(split(pairs[h], [mask]) and not split(triples[3], [mask]))
    require(split(triples[8], [FOLLOW[5]]))
    require(not any(split(triples[3], [FOLLOW[h]]) for h in pairs))
    ordinary = {g: ids for g, ids in pairs.items() if g not in (0, 12)}
    helpers = {g: [set(), set(), set()] for g in triples}
    with_q, with_z = set(), set()
    forced = 0
    for f in range(1 << N):
        def answer(a):
            m, i = fields(exp, a)
            return bool(m & f), bool(i & f)

        solved = [g for g, (a, b) in ordinary.items() if answer(a) != answer(b)]
        require(len(solved) <= 1)
        if solved == [5]:
            require(len({answer(a) for a in triples[8]}) == 3)
            forced += 1
        if f & 1:
            with_q.update(solved)
        if f & 2:
            with_z.update(solved)
        if f & 3 == 3:
            require(not solved)
            solved.append(0)  # Simultaneous helper for 0 and 12.
        for g, ids in triples.items():
            for j, (a, b) in enumerate(combinations(ids, 2)):
                if answer(a) != answer(b):
                    helpers[g][j].update(solved)
    require(all(a == b for a in with_q for b in with_z))
    result = dict(first=FIRST, blocks=blocks, panel=panel, checked_packets=len(packets),
                  projection_masks=1 << N, with_q=sorted(with_q), with_z=sorted(with_z),
                  masks_resolving_5_and_8=forced,
                  helpers={g: list(map(sorted, v)) for g, v in helpers.items()},
                  before_count=assignment(exp))
    print(json.dumps(result, indent=2, sort_keys=True))


if __name__ == "__main__":
    main()
