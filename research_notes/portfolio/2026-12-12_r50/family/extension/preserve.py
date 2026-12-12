"""Recompute the old block labels and check the local alternatives in preserve.md."""
from collections import Counter
from itertools import product
from pathlib import Path
import json
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "lower"))
from compact import N, ROWS


def first(action):
    (x, m), (y, i) = ROWS[action]
    return 8 * (x != "-") + 4 * (y != "-") + 2 * bool(m & 2) + bool(i & 2)


def require(ok):
    if not ok:
        raise ValueError("local check failed")


def additions(h, a):
    labels = [0] + H + A + [h, a]
    counts = Counter(labels)
    if max(counts.values()) > 4 or sum(v >= 2 for v in counts.values()) < 12:
        return False
    for g in range(1, 16):
        if g % 4 == 3:
            continue
        if (A + [a]).count(g) > 1 or (a == g and g not in H):
            return False
    # X is the first public trajectory of the new name. Its first hit bit
    # equals the internal bit of the new stay because the root omits 0.
    t, p = bool(a & 4), bool(h & 4)
    for pivot in (False, True):
        if pivot and t:
            continue
        escapes = t or pivot and p
        hit = bool(a & 1) or pivot and bool(h & 1)
        if escapes == bool(h & 8) and hit == bool(h & 2):
            return True
    return False


def block_three():
    # After the exclusion of 8 there is no constraint here on the order of Y12.
    causes = Counter()
    for y in range(1 << 13):
        if not y & (1 << 12) or y & (1 << 8):
            continue
        difference = y & ~((1 << 12) | 1)
        if not difference:
            continue
        single = next((i for i in (2, 4, 5, 6, 7, 9, 10, 11)
                       if difference & (1 << i)), None)
        if single is not None:
            causes["single"] += 1
        elif difference & (1 << 1):
            causes["1 and 2"] += 1
        else:
            require(difference == 1 << 3)
            causes["3 and 4"] += 1
    return dict(causes)


def block_twelve():
    # Y10 <= Y9 <= Y0 and q in Y0. Enumerate hit patterns, not machines.
    counts = Counter()
    for q, eight, y0, y9, y10 in product((0, 1), repeat=5):
        if not y10 <= y9 <= y0 or q > y0:
            continue
        h0 = (y0, y0)
        h10 = (y9, q or y10)
        a8 = (y0 or eight, y0 or eight)
        require(len({h0, h10, a8}) < 3)
        counts["H0=A8" if h0 == a8 else "H0=H10"] += 1
    return dict(counts)


H = [first(3 * i + 3) for i in range(N)]
A = [first(3 * i + 2) for i in range(N)]
if __name__ == "__main__":
    require(H == [12, 11, 8, 9, 4, 6, 5, 6, 13, 14, 12, 10])
    require(A == [0, 15, 4, 6, 8, 9, 10, 11, 12, 13, 14, 15])
    candidates = [(h, a) for h, a in product(range(1, 16), repeat=2) if additions(h, a)]
    require(candidates == [(3, 3), (10, 5), (11, 5), (14, 5), (15, 5)])
    print(json.dumps(dict(H=H, A=A, before_source_argument=candidates,
                          block_three=block_three(), block_twelve=block_twelve()),
                     indent=2, sort_keys=True))
