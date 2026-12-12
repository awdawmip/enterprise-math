"""Direct, proof-free positive controls for the right-hand 15-block encoding."""
from hashlib import sha256
import json
from challenge16 import A, B, FIRST, FOLLOW, A2, B2, FOLLOW2
from endmodel import EndModel


class Restricted(EndModel):
    def gap_panel(self):
        # Leave out the saving restrictions. Each example has a short fixed panel.
        pass


def visit(a, b, pos, state, hidden):
    names = 0 if hidden is not None else 1 << state
    seen = set()
    while (pos, state) not in seen:
        seen.add((pos, state))
        code = (a if pos < 2 else b)[state]
        if pos < 2 and state == 0:
            if hidden is None:
                return names, True, False
            code = hidden
        if code == 0:
            break
        state, step = divmod(code - 1, 3)
        pos += step - 1
        if pos == 3:
            return names, False, True
        if pos < 0:
            raise ValueError("unexpected leftward exit")
        names |= 1 << state
    return names, False, False


def test(a, b, first, follow, form=None, omit=()):
    if form is None:
        form = Restricted("right15")
    n = form.n
    if len(a) != n or len(b) != n:
        raise ValueError("wrong number of public rules")
    true = {1}

    def fix(lit, value):
        x = lit if value else -lit
        if -x in true:
            raise ValueError("inconsistent assumption", x)
        true.add(x)

    def mask(variables, value):
        for i, x in enumerate(variables):
            fix(x, value & (1 << i))

    mask(form.F, first)
    for variables, value in zip(form.G, follow):
        mask(variables, value)
    for cell, code in enumerate(a + b):
        side, state = divmod(cell, n)
        labels, pivot, escape = visit(a, b, side + 1, state, None)
        mask((form.X + form.Y)[cell], labels)
        fix((form.xq + form.yq)[cell], pivot)
        fix((form.T + form.P)[cell], escape)
        if cell == 0:
            continue
        dest = None
        if code:
            j, step = divmod(code - 1, 3)
            target = side + step - 1
            if target < 2 and (target, j) != (side, state):
                dest = n * target + j
        for edge in form.choices[cell]:
            fix(edge, form.transitions[edge] == dest)

    def fields(code):
        m, _, x = visit(a, b, 0, 0, code)
        y, _, t = visit(a, b, 1, 0, code)
        g = 8 * x + 4 * t + 2 * bool(first & m) + bool(first & (y | 1))
        return g, (m, y | 1)

    for i in range(n):
        for vs, value in zip((form.U[i], form.V[i]), fields(a[i])[1]):
            mask(vs, value)
    codes = [3 * i + mode for mode in (3, 2) for i in range(n)] + [0]
    rows = [[] for _ in range(16)]
    whole = [[] for _ in range(16)]
    for index, (code, flags, pair) in enumerate(zip(codes, form.cols, form.rows)):
        g, observed = fields(code)
        mask(flags, 1 << g)
        for vs, value in zip(pair, observed):
            mask(vs, value)
        if omit:
            for k in range(16):
                fix(form.skip[k][index], k == g and code in omit)
        if code not in omit:
            rows[g].append(observed)
        whole[g].append(observed)
    for g, block in enumerate(rows):
        if not omit:
            fix(form.leftout[g], False)
        if len(block) < 2:
            if block:
                raise ValueError("these controls expect an empty gap")
            for row in form.duos[g]:
                for field in row:
                    mask(field, 0)
            for d, support in form.dy[g]:
                mask(d, 0)
                mask(support, 0)
            continue
        for pos, (d, support) in enumerate(form.dy[g]):
            union = 0
            meet = (1 << n) - 1
            for row in block:
                union |= row[pos]
                meet &= row[pos]
            mask(d, union ^ meet)
            mask(support, union)

    for g, fields in getattr(form, "whole", {}).items():
        for pos, (d, support) in enumerate(fields):
            union = 0
            meet = (1 << n) - 1 if whole[g] else 0
            for row in whole[g]:
                union |= row[pos]
                meet &= row[pos]
            mask(d, union ^ meet)
            mask(support, union)

    pending = form.clauses
    while pending:
        new = []
        count = len(true)
        for c in pending:
            if any(x in true for x in c):
                continue
            rest = [x for x in c if -x not in true]
            if not rest:
                raise ValueError("rejected positive control", first, c)
            if len(rest) == 1:
                true.add(rest[0])
            else:
                new.append(rest)
        if new and len(true) == count:
            raise ValueError("unresolved clauses", len(new), new[:3])
        pending = new
    if not all(any(x in true for x in c) for c in form.clauses):
        raise ValueError("failed second check")
    data = bytes(int(i in true) for i in range(1, form.top + 1))
    return dict(first=first, variables=form.top, clauses=len(form.clauses),
                assignment_sha256=sha256(data).hexdigest())


if __name__ == "__main__":
    result = [test(A, B, FIRST, FOLLOW), test(A2, B2, 32900, FOLLOW2)]
    print(json.dumps(result, indent=2, sort_keys=True))
