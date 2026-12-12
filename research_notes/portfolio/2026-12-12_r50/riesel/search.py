"""Find matching low-period covers and disjoint test points. Stdlib only."""
from collections import defaultdict
from functools import cache
import json

L = 1680
B = {0, 3, 5, 8, 10, 15, 21, 23, 26, 28, 30, 31, 33}
DOMAIN = [n for n in range(L) if n % 35 in B]
DIV = [h for h in range(1, L+1) if L % h == 0]


def alternatives(x):
    options = {}
    for h in DIV:
        if h not in (2, 3, 4) and (h < 7 or h in (8, 10)):
            continue
        part = defaultdict(int)
        for i, y in enumerate(DOMAIN):
            part[y % h] |= 1 << i
        for r, mask in part.items():
            if x % h == r or (h < 7 and (h, r) not in [(2, 1), (3, 1), (4, 2)]):
                continue
            if not any(h % d == 0 and (d, r % d) in options for d in DIV if d < h):
                options[h, r] = mask
    out = []
    for key, mask in sorted(options.items(), key=lambda item: (-item[1].bit_count(), item[0])):
        if not any(mask & big == mask for big, _ in out):
            out.append((mask, key))
    return out


def solve(x, a, options):
    # Each missing point is a clause of the competing classes that could cover it.
    raw = {}
    for i, y in enumerate(DOMAIN):
        if (y-x) % a:
            clause = sum(1 << j for j, (mask, key) in enumerate(options) if mask >> i & 1)
            raw.setdefault(clause, y)
    clauses = []
    for mask in sorted(raw, key=lambda t: (t.bit_count(), t)):
        if not any(mask & prior == prior for prior in clauses):
            clauses.append(mask)
    columns = [sum(1 << i for i, clause in enumerate(clauses) if clause >> j & 1)
               for j in range(len(options))]

    @cache
    def covering(todo):
        if not todo:
            return ()
        possible = sorted(((col & todo, j) for j, col in enumerate(columns) if col & todo),
                          key=lambda item: -item[0].bit_count())
        live = []
        for col, j in possible:
            if not any(col & big == col for big, _ in live):
                live.append((col, j))
        pivot = min((i for i in range(len(clauses)) if todo >> i & 1),
                    key=lambda i: sum(col >> i & 1 for col, j in live))
        return min(((options[j][1],) + covering(todo & ~col)
                    for col, j in live if col >> pivot & 1), key=len)

    def packing(start, available, need):
        if not need:
            return ()
        for i in range(start, len(clauses)):
            mask = clauses[i]
            if mask.bit_count()*need > available.bit_count():
                break
            if mask & available != mask:
                continue
            tail = packing(i+1, available ^ mask, need-1)
            if tail is not None:
                return (raw[mask],) + tail
        return None

    cover = covering((1 << len(clauses))-1)
    tests = packing(0, (1 << len(options))-1, len(cover))
    assert tests is not None
    return [x, a, sorted(cover), sorted(tests)]


if __name__ == "__main__":
    rows = []
    for root in (0, 336, 960):
        options = alternatives(root)
        rows.extend(solve(root, a, options) for a in DIV)
    print("[\n" + ",\n".join(json.dumps(row) for row in rows) + "\n]")
