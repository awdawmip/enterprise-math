"""Canonical block assignments for one gap among eleven non-stop blocks."""
from itertools import chain, combinations_with_replacement, product


def populations(gap, gap_size):
    """Group 0 already contains halt and A_q. Build all 25-action counts."""
    active = [i for i in range(1, 12) if i != gap]
    for extras in combinations_with_replacement(active, 3 - gap_size):
        sizes = [2] + [
            gap_size if i == gap else 2 + extras.count(i)
            for i in range(1, 12)
        ]
        if max(sizes) <= 4:
            yield tuple(sizes)


def splits(sizes):
    """h[g], a[g] count H, A in block g, omitting halt."""
    special = (1, 2, 4, 5, 6, 8, 9, 10)
    for choices in product(*(range(2 if sizes[g] >= 2 else 1) for g in special)):
        a = [1] + [0] * 11
        for g, v in zip(special, choices):
            a[g] = v
        h = [c - v for c, v in zip(sizes, a)]
        h[0] = 0
        if h[4] + h[1] + h[5] > a[2] + a[8] + a[10]:
            continue
        if h[8] + h[9] != a[4] + a[6]:
            continue
        for h11 in range(sizes[11] + 1):
            h[11] = h11
            a[11] = sizes[11] - h11
            a[7] = h[10] + h[11] - a[5]
            h[7] = sizes[7] - a[7]
            if min(a[7], h[7]) < 0:
                continue
            h[3] = 12 - sum(h[:3] + h[4:])
            a[3] = sizes[3] - h[3]
            if h[3] < 1 or a[3] < 0:
                continue
            if sum(a) != 12 or sum(h) != 12:
                raise ValueError("bad totals")
            if any(sizes[g] == 2 and a[g] == 0 for g in (8, 9, 10, 11)):
                continue
            yield tuple(h), tuple(a)


def assignments(sizes, h, a):
    """Sort by H, then A. State 0 is q and stays first."""
    options = {
        1: (2, 8, 10), 2: (1, 3, 9, 11), 3: (1, 2, 3, 8, 9, 10, 11),
        4: (2, 8, 10), 5: (2, 8, 10), 6: (1, 3, 9, 11), 7: (1, 3, 9, 11),
        8: (4, 6), 9: (4, 6), 10: (5, 7), 11: (5, 7),
    }
    binary_sources = {
        1: (2,), 4: (8,), 5: (10,), 8: (4,), 9: (6,), 10: (4, 5),
    }
    H = [3] + list(chain.from_iterable(
        [i] * (h[i] - int(i == 3)) for i in range(1, 12)
    ))
    A = [0]
    remaining = list(a)
    remaining[0] = 0

    def visit(k):
        if k == len(H):
            if sizes[11] == 2 and not any(
                x in (6, 7) and y == 11 for x, y in zip(H, A)
            ):
                return
            yield H, A.copy()
            return
        g = H[k]
        for y in options[g]:
            if not remaining[y] or (H[k - 1] == g and A[-1] > y):
                continue
            if sizes[y] == 2 and y in binary_sources and g not in binary_sources[y]:
                continue
            remaining[y] -= 1
            A.append(y)
            yield from visit(k + 1)
            A.pop()
            remaining[y] += 1

    yield from visit(1)


def cases():
    for gap in range(1, 12):
        for size in range(2):
            for sizes in populations(gap, size):
                for h, a in splits(sizes):
                    for H, A in assignments(sizes, h, a):
                        yield gap, size, H, A
