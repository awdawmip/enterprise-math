"""A complete two-pivot calculation with no imports from the project."""
from collections import defaultdict
from itertools import combinations
import json

A = (0, 15, 18, 36, 6, 9, 12, 35, 3, 27, 30, 14, 32)
B = (7, 19, 22, 19, 23, 4, 25, 3, 37, 25, 3, 26, 35)
N = 13
ACTIONS = range(3 * N + 1)
FIRST = (1 << 11) | (1 << 12)


def walk(action, pos, b=B):
    state = 0
    labels = int(pos == 1)
    seen = set()
    while (pos, state) not in seen:
        seen.add((pos, state))
        code = b[state] if pos == 2 else A[state] if state else action
        if not code:
            break
        state, direction = divmod(code - 1, 3)
        pos += direction - 1
        if pos < 0:
            return f"L{state}", labels
        if pos > 2:
            return f"R{state}", labels
        labels |= 1 << state
    return "-", labels


ROWS = [(walk(a, 0), walk(a, 1)) for a in ACTIONS]


def observe(a, mask, rows=ROWS):
    (outside, m), (inside, i) = rows[a]
    return outside, int(inside != "-"), int(bool(m & mask)), int(bool(i & mask))


def groups(mask):
    parts = defaultdict(list)
    for a in ACTIONS:
        parts[observe(a, mask)].append(a)
    return parts


def main():
    exits = [a for a in A[1:] if a and a % 3 == 1] + [b for b in B if b and not b % 3]
    if exits != [3, 3]:
        raise ValueError("unexpected named exit")
    count = len({tuple(observe(a, 1 << i) for i in range(N)) for a in ACTIONS})
    if count != len(ACTIONS):
        raise ValueError("collision among singleton probes")

    blockers = []
    for i, parent in enumerate(A):
        action = 3 * i + 2
        if i == 11:
            action, parent = 39, 38
        marks = set()
        for (e, u), (f, v) in zip(ROWS[action], ROWS[parent]):
            if e != f or (u != v and u != v | (1 << i)):
                raise ValueError("bad extension", i, action, parent)
            if u != v:
                marks.add(v)
        if len(marks) != 1:
            raise ValueError("missing or inconsistent blocker", i)
        blockers.append(marks.pop())

    directions = defaultdict(int)
    for i, j in combinations(range(N), 2):
        ij, ji = (blockers[i] >> j) & 1, (blockers[j] >> i) & 1
        if not (ij or ji):
            raise ValueError("missing obstruction", i, j)
        directions[ij + ji] += 1

    pending = []
    for key, ids in sorted(groups(FIRST).items()):
        if len(ids) < 2:
            continue
        options = [i for i in range(N)
                   if len({observe(a, 1 << i) for a in ids}) == len(ids)]
        if len(options) != 1:
            raise ValueError("expected exactly one singleton follow-up", ids)
        g = 8 * (key[0] == "R0") + 4 * key[1] + 2 * key[2] + key[3]
        i = options[0]
        pending.append(dict(block=g, actions=ids, singleton=i,
                            answers=[observe(a, 1 << i)[2:] for a in ids]))
    pending.sort(key=lambda row: row["block"])
    if sorted(row["singleton"] for row in pending) != list(range(12)):
        raise ValueError("expected precisely the first twelve names")

    small = []
    for f in range(1 << N):
        blocks = groups(f)
        if max(map(len, blocks.values())) <= 4:
            small.append(f)
    print(json.dumps(dict(profiles=ROWS, blockers=blockers, directions=directions,
                          fixed_classes=count, pending=pending, no_overflow=small),
                     indent=2, sort_keys=True))


if __name__ == "__main__":
    main()
