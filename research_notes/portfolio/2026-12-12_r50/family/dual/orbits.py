"""Assignments for exactly one joint escape, normalized by state names."""
from collections import defaultdict
from functools import lru_cache
from itertools import combinations_with_replacement

PARTS = tuple(
    (n, k, mode)
    for n, k in ((13, 12), (12, 12), (12, 11))
    for mode in ("C", "R", "Q")
)
LOCKED = (4, 5, 8, 10)
DIRECT = (1, 2, 4, 5, 6, 8, 9, 10)


def populations(n, k):
    """The lone joint escape is already removed, leaving 2*n actions."""
    for gap in (range(1, 12) if k == 11 else (None,)):
        active = [i for i in range(1, 12) if i != gap]
        for size in (range(2) if k == 11 else (0,)):
            extra = 2 * n - 2 * k - size
            for add in combinations_with_replacement(active, extra):
                if any(add.count(i) > 2 for i in add):
                    continue
                yield (2,) + tuple(
                    size if i == gap else 2 + add.count(i) for i in range(1, 12)
                )


def multisets(spec):
    if not spec:
        yield ()
        return
    (a, allowed, cap), *tail = spec
    for rest in multisets(tail):
        for size in range(cap + 1):
            for choices in combinations_with_replacement(allowed, size):
                yield tuple((h, a) for h in choices) + rest


def contribution(rows):
    counts = [0] * 12
    for h, a in rows:
        if h != 12:
            counts[h] += 1
        counts[a] += 1
    return tuple(counts)


def allowed(sizes, rows):
    for g in DIRECT:
        count = sum(a == g for h, a in rows)
        if count > 1 or sizes[g] < 2 * count:
            return False
    return True


@lru_cache(maxsize=2)
def right_table(has_q_base):
    table = defaultdict(list)
    for rows in multisets([
        (1, (2, 3, 6, 7), 1), (3, (2, 3, 6, 7), 3 if has_q_base else 4),
        (9, (2, 3, 6, 7), 1), (11, (2, 3, 6, 7), 4),
    ]):
        table[contribution(rows)].append(rows)
    return table


def cases(n, k, mode):
    goals = defaultdict(list)
    for sizes in populations(n, k):
        goals[tuple(sizes[i] for i in LOCKED)].append(sizes)
    special = {"Q": (0,), "C": (4, 5, 6, 7), "R": (1, 2, 3, 8, 9, 10, 11)}
    right = right_table(mode != "Q")
    q = (12 if mode == "Q" else 3, 0)
    spec = [
        (4, (8, 9), 1), (5, (10, 11), 1), (6, (8, 9), 1), (7, (10, 11), 4),
        (2, (1, 3, 4, 5), 1), (8, (1, 3, 4, 5), 1), (10, (1, 3, 4, 5), 1),
    ]
    for a0 in special[mode]:
        first = (q,) if mode == "Q" else (q, (12, a0))
        for left in multisets(spec):
            if a0 in DIRECT and any(a == a0 for h, a in left):
                continue
            got = list(contribution(first + left))
            got[0] += 1  # halt
            key = tuple(got[i] for i in LOCKED)
            for sizes in goals[key]:
                need = tuple(x - y for x, y in zip(sizes, got))
                for tail in right.get(need, ()):
                    rows = first + tuple(sorted(left + tail))
                    if not allowed(sizes, rows):
                        continue
                    if len(rows) != n:
                        raise ValueError("wrong row count")
                    h, a = zip(*rows)
                    yield list(h), list(a)
