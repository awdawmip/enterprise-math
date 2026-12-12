"""Direct checks for four real left-side tables obstructing the merged query."""
from collections import defaultdict
from hashlib import sha256
from itertools import combinations, product
import json

from merged import LeftFourteen, FREE, TRUE
from challenge16 import Experiment, literal, produce, verify, require


N = 14
ACTIONS = [None] + list(product(range(N), (-1, 0, 1)))
CODES = [a for a in range(len(ACTIONS)) if a % 3 != 1 or a == 4]
TABLES = {
    "15-1": (
        [0, 4, 30, 33, 6, 11, 15, 18, 17, 39, 36, 21, 41, 27],
        [41, 11, 5, 16, 10, 16, 38, 34, 23, 14, 7, 37, 4, 28],
        8224, [1, 2, 64, 128, 2048, 0, 128, 4096, 4, 16, 8, 256, 2, 1024, 512, 1],
        (9, 12),
    ),
    "14-2": (
        [0, 4, 30, 36, 6, 39, 18, 26, 20, 24, 42, 3, 24, 21],
        [37, 16, 16, 32, 29, 14, 26, 4, 31, 17, 13, 19, 1, 23],
        4352, [1, 2, 66, 128, 0, 8192, 512, 128, 4, 16, 8, 32, 2, 0, 1024, 2048],
        (15, 18),
    ),
    "14-3": (
        [0, 4, 6, 9, 0, 12, 27, 6, 36, 21, 18, 39, 24, 33],
        [29, 0, 22, 16, 5, 4, 23, 41, 11, 22, 28, 37, 17, 4],
        8336, [1, 8, 32, 2, 1024, 512, 0, 4096, 4, 0, 64, 64, 2, 320, 2048, 32],
        (14, 15),
    ),
    "15-15": (
        [0, 4, 12, 6, 8, 33, 36, 29, 9, 20, 18, 39, 24, 21],
        [40, 22, 14, 0, 8, 4, 26, 17, 29, 23, 7, 32, 41, 2],
        528, [1, 256, 4, 2, 1024, 8192, 4096, 8, 32, 8, 64, 128, 2, 2048, 0, 1],
        (3, 42),
    ),
}


class Trial(LeftFourteen):
    # Keep the trajectory and merge witness. Drop the bans on other savings.
    def left_panel(self):
        self.add(*self.F)
        for g in (0, 12):
            self.add(-self.big[g])
            self.add(-self.gaps[g])
        holes = 16 - self.pending
        for c in combinations(FREE, len(FREE) - holes + 1):
            self.add(*(self.gaps[g] for g in c))
        for c in combinations(FREE, holes + 1):
            self.add(*(-self.gaps[g] for g in c))
        self.mark = [TRUE, TRUE]
        for i in range(2, self.n):
            u, v = self.hit(self.U[i], self.F), self.hit(self.V[i], self.F)
            self.mark.append(self.any((-self.F[i], self.both(u, v))))
        self.merge_witness()


def fields(exp, a):
    u, v = exp.profiles[a]
    return u[2], v[1]


def label(exp, a, mask):
    u, v = exp.profiles[a]
    return 8 * bool(u[0]) + 4 * bool(v[0]) + 2 * bool(u[2] & mask) + bool(v[1] & mask)


def assignment(exp, a_row, b_row, first, follow, case, witness):
    p = Trial(case)
    fixed = {1}

    def fix(x, value):
        y = x if value else -x
        require(-y not in fixed)
        fixed.add(y)

    def mask(vector, bits):
        for j, x in enumerate(vector):
            fix(x, bits & (1 << j))

    mask(p.F, first)
    for row, probe in zip(p.G, follow):
        mask(row, probe)
    for i, code in enumerate(a_row + b_row):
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
        hits = [e for e in p.choices[i] if p.transitions[e] == dst]
        # At positions (1,i), i>=2, the two null destinations encode
        # a move to physical z first, and a halt second.
        if len(hits) == 2:
            require(2 <= i < N and dst is None and code in (0, 4))
            hits = [hits[int(code == 0)]]
        require(len(hits) == 1)
        for e in p.choices[i]:
            fix(e, e in hits)
    for i, code in enumerate(a_row):
        for row, bits in zip((p.U[i], p.V[i]), fields(exp, code)):
            mask(row, bits)
    members = [[] for _ in range(16)]
    ids = [3 * i + k for k in (3, 2) for i in range(N)] + [0, 4]
    for a, col, row in zip(ids, p.cols, p.rows):
        g = label(exp, a, first)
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
    chosen = sorted(ids.index(a) for a in witness)
    for (flags, _), row in zip(p.chosen, chosen):
        fix(flags[row], True)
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


def inspect(key):
    case, block = key.split("-")
    a_row, b_row, first, follow, witness = TABLES[key]
    rules = {k: ACTIONS[a] for k, a in zip(product("ab", range(N)), a_row + b_row) if a}
    require([a for a in a_row if a % 3 == 1] == [4])
    require(not any(a and a % 3 == 0 for a in b_row))
    exp = Experiment("aab", N, rules, "a", 0)
    blocks = defaultdict(list)
    for a in CODES:
        blocks[label(exp, a, first)].append(a)
    require(len(blocks) == int(case) and min(map(len, blocks.values())) == 2)
    panel = sorted(set([first] + [follow[g] for g in blocks]))
    require(len(panel) <= 13)
    require(all(label(exp, a, first) == int(block) for a in witness))
    merged = [3] + [1 << i for i in range(2, N)]
    masks = sorted(set(panel + merged + [1, 2]))
    packets = {}
    for a, mask in product(range(len(ACTIONS)), masks):
        model = exp.model(a, mask)
        packet = produce(model)
        other, events = literal(model)
        require(packet == other and exp.read(packet) == exp.signature(a, mask))
        checked = verify(model, packet)
        require(all(checked.outputs(k) == v for k, v in events.items()))
        packets[a, mask] = packet
    ids = range(len(ACTIONS))
    for mask in masks:
        for a, b in combinations(CODES, 2):
            same = label(exp, a, mask) == label(exp, b, mask)
            require((packets[a, mask] == packets[b, mask]) == same)
        require(len({packets[a, mask] for a in ids}) == N - 1 + len({packets[a, mask] for a in CODES}))
    for g, items in blocks.items():
        require(len({packets[a, follow[g]] for a in items}) == len(items))
    require(len({tuple(packets[a, f] for f in panel) for a in ids}) == len(ids))
    collisions = [(a, b) for a, b in combinations(ids, 2)
                  if all(packets[a, f] == packets[b, f] for f in merged)]
    require(collisions == [witness])
    return dict(a=a_row, b=b_row, blocks=blocks, witness=witness, fields=[fields(exp, a) for a in witness],
                first=first, follow=follow, panel=panel, packets=len(packets),
                assignment=assignment(exp, a_row, b_row, first, follow, case, witness))


if __name__ == "__main__":
    print(json.dumps({key: inspect(key) for key in TABLES}, indent=2, sort_keys=True))
