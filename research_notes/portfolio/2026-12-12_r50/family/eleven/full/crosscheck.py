"""Reconstruct both assignment sets by joining multisets of sources for A."""
from collections import defaultdict
from hashlib import sha256
from itertools import combinations_with_replacement
from pathlib import Path
import json
import sys

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
import roles
import full_roles


# In this split the rows on the right never change these block sizes.
LOCKED = (4, 5, 8, 10)


def populations():
    """Unrestricted 0..4 counts, 25 actions and at most one gap."""
    def visit(counts, left, used_gap):
        n = 12 - len(counts)
        if left > 4 * n or left < 2 * (n - int(not used_gap)):
            return
        if not n:
            if left == 0:
                yield tuple(counts)
            return
        for size in range(5):
            if size < 2 and used_gap:
                continue
            yield from visit(counts + [size], left - size, used_gap or size < 2)

    yield from visit([2], 23, False)


def sources(columns):
    """Each A block selects an unordered multiset of compatible H blocks."""
    if not columns:
        yield ()
        return
    (a, allowed, limit), *others = columns
    for size in range(limit + 1):
        for src in combinations_with_replacement(allowed, size):
            prefix = tuple((h, a) for h in src)
            for tail in sources(others):
                yield prefix + tail


def contribution(rows):
    result = [0] * 12
    for h, a in rows:
        result[h] += 1
        result[a] += 1
    return tuple(result)


def eleven_allowed(sizes, rows):
    required = [(8, (4,)), (9, (6,)), (10, (4, 5)), (11, (6, 7))]
    for g, src in required:
        if sizes[g] == 2 and not any(a == g and h in src for h, a in rows):
            return False
    for g, src in [(1, 2), (4, 8), (5, 10)]:
        if sizes[g] == 2 and any(a == g and h != src for h, a in rows):
            return False
    return True


def joined():
    goals = defaultdict(list)
    for sizes in populations():
        goals[tuple(sizes[i] for i in LOCKED)].append(sizes)

    right = defaultdict(list)
    # Three A_3 at most, since H_q occupies one slot of block 3.
    for rows in sources([
        (a, (2, 3, 6, 7), count)
        for a, count in [(1, 1), (3, 3), (9, 1), (11, 4)]
    ]):
        right[contribution(rows)].append(rows)

    for left in sources([
        (4, (8, 9), 1), (5, (10, 11), 1), (6, (8, 9), 1), (7, (10, 11), 4),
        (2, (1, 3, 4, 5), 1), (8, (1, 3, 4, 5), 1), (10, (1, 3, 4, 5), 1),
    ]):
        got = list(contribution(left))
        got[0] = 2
        got[3] += 1
        key = tuple(got[i] for i in LOCKED)
        for sizes in goals[key]:
            needed = tuple(x - y for x, y in zip(sizes, got))
            for tail in right.get(needed, ()):
                rows = left + tail
                if any(a % 4 != 3 and sizes[a] < 2 for _, a in rows):
                    continue
                if min(sizes) < 2 and not eleven_allowed(sizes, rows):
                    continue
                yield 11 + int(min(sizes) >= 2), ((3, 0),) + tuple(sorted(rows))


def main():
    original = {
        11: {tuple(zip(h, a)) for _, _, h, a in roles.cases()},
        12: {tuple(zip(h, a)) for _, h, a in full_roles.cases()},
    }
    alternate = {11: set(), 12: set()}
    for active, rows in joined():
        if rows in alternate[active]:
            raise ValueError("duplicate join result")
        alternate[active].add(rows)

    results = {}
    for active in (11, 12):
        actual = alternate[active]
        expected = original[active]
        if actual != expected:
            raise ValueError(f"set mismatch for {active} active blocks")
        sequence = bytes(v for rows in sorted(actual) for pair in rows for v in pair)
        results[active] = dict(assignments=len(actual), sha256=sha256(sequence).hexdigest())
    print(json.dumps(results, indent=2, sort_keys=True))


if __name__ == "__main__":
    main()
