"""Direct trajectories for the two marked cells. Uses no other code or data file."""
from collections import defaultdict
from itertools import combinations
import json

A = (0, 32, 15, 18, 9, 12, 36, 6, 3, 27, 30, 5)
B = (10, 13, 19, 22, 23, 7, 4, 3, 34, 25, 2, 8)
N = 12
ACTIONS = range(3 * N + 1)


def walk(action, pos):
    # Begin at state 0. Only the second marked cell counts the initial visit.
    state = 0
    names = int(pos == 1)
    visited = set()
    while (pos, state) not in visited:
        visited.add((pos, state))
        code = B[state] if pos == 2 else A[state] if state else action
        if code == 0:
            break
        state, direction = divmod(code - 1, 3)
        pos += direction - 1
        if pos < 0:
            return f"L{state}", names
        if pos > 2:
            return f"R{state}", names
        names |= 1 << state
    return "-", names


ROWS = [(walk(a, 0), walk(a, 1)) for a in ACTIONS]


def observe(a, mask):
    (outside, m), (inside, i) = ROWS[a]
    return outside, int(inside != "-"), int(bool(m & mask)), int(bool(i & mask))


def main():
    exits = [a for a in A[1:] if a and a % 3 == 1] + [b for b in B if b and not b % 3]
    if exits != [3]:
        raise ValueError("unexpected public exit")
    singles = {tuple(observe(a, 1 << i) for i in range(N)) for a in ACTIONS}
    if len(singles) != len(ACTIONS):
        raise ValueError("collision in fixed panel")

    blocked = []
    for i, parent in enumerate(A):
        action = 3 * i + 2
        marks = set()
        for (e, u), (f, v) in zip(ROWS[action], ROWS[parent]):
            if e != f or u != v | (1 << i):
                raise ValueError("not a one-label extension", action, parent)
            if u != v:
                marks.add(v)
        if len(marks) != 1:
            raise ValueError("missing or inconsistent blocker", action, parent)
        blocked.append(marks.pop())

    count = defaultdict(int)
    for i, j in combinations(range(N), 2):
        ij, ji = (blocked[i] >> j) & 1, (blocked[j] >> i) & 1
        if not (ij or ji):
            raise ValueError("missing obstruction", i, j)
        count[ij + ji] += 1

    groups = defaultdict(list)
    for a in ACTIONS:
        groups[observe(a, 2)].append(a)
    pending = []
    for key, ids in sorted(groups.items()):
        if len(ids) == 1:
            continue
        options = [i for i in range(N)
                   if len({observe(a, 1 << i) for a in ids}) == len(ids)]
        if not options:
            raise ValueError("no monochromatic second probe", ids)
        pending.append(dict(key=key, actions=ids, singleton_choices=options))

    print(json.dumps(dict(profiles=ROWS, blockers=blocked, directions=count,
                          fixed_classes=len(singles), pending=pending),
                     indent=2, sort_keys=True))


if __name__ == "__main__":
    main()
