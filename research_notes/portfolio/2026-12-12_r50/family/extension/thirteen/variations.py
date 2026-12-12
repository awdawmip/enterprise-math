"""Classify all public b[10] choices with the same named exit R0."""
from collections import defaultdict
import json
from short import B, FIRST, N, ACTIONS, ROWS, observe, walk

THIRD = {(0, 2): 0, (5, 15, 21): 1, (8, 18, 24): 2, (11, 36): 3,
         (6, 14): 4, (9, 17): 5, (12, 20): 6, (23, 35): 7, (3, 26): 8,
         (27, 29): 9, (32, 38): 12, (32, 33, 38): 12, (33, 39): 12}


def classify(code):
    b = B[:10] + (code,) + B[11:]
    rows = [(walk(a, 0, b), walk(a, 1, b)) for a in ACTIONS]
    if any(old != new for a, (old, new) in enumerate(zip(ROWS, rows)) if a != 33):
        raise ValueError("unexpected affected action")
    if rows[33][0] != ROWS[33][0]:
        raise ValueError("unexpected physical change")

    def sig(a, f):
        return observe(a, f, rows)

    if len({tuple(sig(a, 1 << i) for i in range(N)) for a in ACTIONS}) != len(ACTIONS):
        raise ValueError("singleton collision")
    parts = defaultdict(list)
    for a in ACTIONS:
        parts[sig(a, 1024), sig(a, 2048)].append(a)
    for ids in parts.values():
        if len(ids) > 1:
            third = 1 << THIRD[tuple(ids)]
            if len({sig(a, third) for a in ids}) != len(ids):
                raise ValueError("third singleton probe failed")

    ids = [a for a in ACTIONS if sig(a, FIRST) == sig(33, FIRST)]
    legal = [f for f in range(1 << N) if len({sig(a, f) for a in ids}) == len(ids)]
    if legal and (len(legal) != 32 or min(legal) != 256):
        raise ValueError("unexpected follow-up choices")
    return dict(code=code, inner=rows[33][1], affected_block=ids,
                follow_count=len(legal), adaptive=2 if legal else 3)


def main():
    choices = sorted([0, 3] + [3 * i + d for i in range(N) for d in (1, 2)])
    result = [classify(x) for x in choices]
    sharp = [r["code"] for r in result if r["adaptive"] == 2]
    if len(choices) != 28 or sharp != [2, 3, 4, 7, 14, 17, 23]:
        raise ValueError("wrong classification")
    print(json.dumps(dict(sharp=sharp, choices=result), indent=2, sort_keys=True))


if __name__ == "__main__":
    main()
