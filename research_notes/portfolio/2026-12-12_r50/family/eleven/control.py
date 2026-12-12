"""Direct positive control on the 11-state R48 table (accepting set {4})."""
from cnf import Formula

A = [0, 18, 12, 9, 8, 3, 14, 15, 30, 27, 21]
B = [10, 19, 22, 23, 25, 4, 20, 28, 32, 31, 12]
N = len(A)
F = {4}


def trace(pos, state, hidden):
    """Stop at a pivot in public mode. In hidden mode return strict visits."""
    seen = set()
    labels = set()
    while (pos, state) not in seen:
        seen.add((pos, state))
        if not hidden and state == 0 and pos < 2:
            return labels, True, False
        code = (A if pos < 2 else B)[state]
        if hidden and state == 0 and pos < 2:
            code = hidden
        if not code:
            break
        state, direction = divmod(code - 1, 3)
        pos += direction - 1
        if pos == 3:
            return labels, False, True
        if pos < 0:
            raise ValueError("unexpected left exit")
        labels.add(state)
    return labels, False, False


def direct():
    rows, groups = [], []
    for mode in (3, 2):
        for i in range(N):
            m, _, phys = trace(0, 0, 3 * i + mode)
            y, _, inner = trace(1, 0, 3 * i + mode)
            rows.append((m, y | {0}))
            groups.append(8 * phys + 4 * inner + 2 * bool(m & F) + bool(y & F))
    p = Formula(groups[:N], groups[N:])
    fixed = []

    def mask(variables, labels):
        fixed.extend(x if k in labels else -x for k, x in enumerate(variables))

    mask(p.F, F)
    for (m, y), (v, w) in zip(rows, p.rows):
        mask(v, m)
        mask(w, y)
    for slot, code in enumerate(A + B):
        side, i = divmod(slot, N)
        labels, pivot, _ = trace(side + 1, i, None)
        mask((p.X + p.Y)[slot], labels | {i})
        x = (p.xq + p.yq)[slot]
        fixed.append(x if pivot else -x)
        if not slot:
            continue
        dst = None
        if code:
            target, direction = divmod(code - 1, 3)
            loc = side + direction - 1
            if loc < 2 and (target, loc) != (i, side):
                dst = loc * N + target
        fixed.extend(g if p.transitions[g] == dst else -g for g in p.choices[slot])
    return p, fixed


def check_positive(hex_data):
    p, fixed = direct()
    bits = int(hex_data, 16)

    def val(x):
        return ((bits >> (abs(x) - 1)) & 1) == (x > 0)

    if bits.bit_length() > p.top or not all(val(x) for x in fixed):
        raise ValueError("positive control mismatch")
    if not all(any(val(x) for x in c) for c in p.clauses):
        raise ValueError("positive CNF control rejected")
    return dict(states=N, groups=p.groups, variables=p.top, clauses=len(p.clauses))
