"""Fill every Boolean variable from a real ten-state machine without SAT."""
from hashlib import sha256
import json

from ten import ACTIONS, A_ROW, B_ROW, EXP, FIRST, FOLLOW, N, fields, label, require
from triad import Triad


def assignment(exp, a_row, b_row, first, follow):
    p = Triad("10")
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
            if side < 2:
                dst = side * N + j
        hits = [e for e in p.choices[i] if p.transitions[e] == dst]
        require(len(hits) == 1)
        for e in p.choices[i]:
            fix(e, e in hits)
    for i, code in enumerate(a_row):
        for row, bits in zip((p.U[i], p.V[i]), fields(code)):
            mask(row, bits)
    ids = [3 * i + k for k in (3, 2) for i in range(N)] + [0]
    for a, col, row in zip(ids, p.cols, p.rows):
        g = label(a, first)
        mask(col, 1 << g)
        for u, bits in zip(row, fields(a)):
            mask(u, bits)
    # X=26 has the additional name 9. Y=3 has the additional name 0.
    # Z=27 has neither in its physical field.
    for flags, action in zip(p.selected, (26, 3, 27)):
        fix(flags[ids.index(action)], True)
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


if __name__ == "__main__":
    masks = [1 << FOLLOW[g] if g in FOLLOW else 0 for g in range(16)]
    print(json.dumps(assignment(EXP, A_ROW, B_ROW, FIRST, masks), sort_keys=True, indent=2))
