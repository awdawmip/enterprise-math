from hashlib import sha256
from collections import defaultdict
import json

from orders import Pairs
from control16 import visit


def test(part, a, b, first):
    n = len(a)
    p = Pairs(part)
    if p.n != n or len(b) != n:
        raise ValueError("state count mismatch")
    fixed = {1}

    def fix(x, value):
        y = x if value else -x
        if -y in fixed:
            raise ValueError("inconsistent value", y)
        fixed.add(y)

    def mask(row, bits):
        for i, x in enumerate(row):
            fix(x, bits & (1 << i))

    def fields(code):
        m, _, u = visit(a, b, 0, 0, code)
        v, _, t = visit(a, b, 1, 0, code)
        return 8 * u + 4 * t + 2 * bool(m & first) + bool((v | 1) & first), (m, v | 1)

    mask(p.F, first)
    for cell, code in enumerate(a + b):
        side, name = divmod(cell, n)
        labels, pivot, escape = visit(a, b, side + 1, name, None)
        mask((p.X + p.Y)[cell], labels)
        fix((p.xq + p.yq)[cell], pivot)
        fix((p.T + p.P)[cell], escape)
        if not cell:
            continue
        target = None
        if code:
            j, step = divmod(code - 1, 3)
            new_side = side + step - 1
            if new_side < 2 and (new_side, j) != (side, name):
                target = new_side * n + j
        for e in p.choices[cell]:
            fix(e, p.transitions[e] == target)
    for i in range(n):
        for vs, value in zip((p.U[i], p.V[i]), fields(a[i])[1]):
            mask(vs, value)
    rows = defaultdict(list)
    ids = [3 * i + d for d in (3, 2) for i in range(n)] + [0]
    for action, flags, vs in zip(ids, p.cols, p.rows):
        g, row = fields(action)
        mask(flags, 1 << g)
        for column, bits in zip(vs, row):
            mask(column, bits)
        rows[g].append(row)
    follow = []
    for g, bits in enumerate(p.G):
        block = rows[g]
        if len(block) <= 1:
            probe = 0
        else:
            probe = next(1 << i for i in range(n) if
                         len({(bool(m & (1 << i)), bool(t & (1 << i))) for m, t in block}) == len(block))
        mask(bits, probe)
        follow.append(probe)

    pending = p.clauses
    while pending:
        size = len(fixed)
        todo = []
        for row in pending:
            if any(x in fixed for x in row):
                continue
            unset = [x for x in row if -x not in fixed]
            if not unset:
                raise ValueError("violated clause", row)
            if len(unset) == 1:
                fix(unset[0], True)
            else:
                todo.append(row)
        if todo and len(fixed) == size:
            raise ValueError("not all clauses assigned", len(todo))
        pending = todo
    if not all(any(x in fixed for x in row) for row in p.clauses):
        raise ValueError("second check failed")
    data = bytes(int(i in fixed) for i in range(1, p.top + 1))
    return dict(part=part, first=first, follow=follow, clauses=len(p.clauses),
                variables=p.top, assignment_sha256=sha256(data).hexdigest())


def natural12():
    a = [0, 32, 15, 18, 9, 12, 36, 6, 3, 27, 30, 5]
    b = [10, 13, 19, 22, 23, 7, 4, 3, 34, 25, 2, 8]
    order = [0] + list(range(2, 12)) + [1]

    def change(code):
        if not code:
            return 0
        j, step = divmod(code - 1, 3)
        return 3 * order.index(j) + step + 1

    return test("12", [change(a[i]) for i in order], [change(b[i]) for i in order], 1 << 11)


if __name__ == "__main__":
    first = test("13-y", [0, 15, 18, 36, 6, 9, 12, 35, 3, 27, 30, 14, 32],
                 [7, 19, 22, 19, 23, 4, 25, 3, 37, 25, 3, 26, 35], 6144)
    second = test("13-y", [0, 24, 18, 36, 9, 33, 12, 35, 3, 27, 30, 20, 32],
                  [20, 3, 4, 13, 5, 14, 7, 0, 35, 25, 22, 38, 37], 6144)
    print(json.dumps([natural12(), first, second], sort_keys=True, indent=2))
