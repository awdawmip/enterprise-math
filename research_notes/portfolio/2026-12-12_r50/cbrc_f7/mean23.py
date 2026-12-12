"""Exact dilation cancellations. No homogeneity assumption on q."""
from collections import Counter, defaultdict
import json
from pathlib import Path

if not __debug__:
    raise RuntimeError("Assertions required")


def verify():
    rows = [tuple(map(int, row.split())) for row in
            Path(__file__).with_suffix(".txt").read_text().splitlines()]
    groups = defaultdict(Counter)
    mass = fixed = radius = 0
    for a, b, c, d, w in rows:
        assert w
        mass += abs(w)
        k = a - 2*b - c + 2*d
        radius = max(radius, *map(abs, (a, b, c, d, a-b, c-d, a-2*b, c-2*d)))
        for x, y, v in ((a+k, b+k, w), (c-k, d-k, w), (a, b, -w), (c, d, -w)):
            if y == 0:
                fixed += v * int(x != 0)
                continue
            x, y = abs(x), abs(y)  # averaging both signs and using x-evenness
            i = j = 0
            while x % 2 == y % 2 == 0:
                x //= 2
                y //= 2
                i += 1
            while x % 3 == y % 3 == 0:
                x //= 3
                y //= 3
                j += 1
            groups[x, y][i, j] += v

    # Pair the remaining positive and negative copies in lexicographic order.
    moves = []
    cost2 = cost3 = 0
    for (x, y), weights in sorted(groups.items()):
        pos = sorted(weights.elements())
        neg = sorted((-weights).elements())
        assert len(pos) == len(neg)
        for (i, j), (u, v) in zip(pos, neg):
            cost2 += abs(i-u)
            cost3 += abs(j-v)
            moves.append([x, y, i, j, u, v])
    assert (len(rows), mass, fixed, radius) == (16, 27, 14, 196)
    assert cost2 + cost3 == 42
    return {"file": "mean23.txt", "rows": len(rows), "absolute_weight": mass,
            "axis_sum": fixed, "axis_witness_radius": radius,
            "cost2": cost2, "cost3": cost3, "moves": moves,
            "global_lower_bound": "14/27"}


if __name__ == "__main__":
    print(json.dumps(verify(), indent=2))
