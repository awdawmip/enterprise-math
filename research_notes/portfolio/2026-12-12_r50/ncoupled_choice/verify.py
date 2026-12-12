"""Deterministic finite checks for the public N-coupled selection examples."""
from argparse import ArgumentParser
from collections import Counter
from fractions import Fraction as Q
from hashlib import sha1, sha256
from itertools import product
import json
from pathlib import Path

HERE = Path(__file__).resolve().parent
PREFIX = "research_notes/portfolio/2026-12-12_r50/ncoupled_choice/"
FILES = ("README.md", "decision.md", "selection.md", "verify.py", "results.json")
HALF = Q(1, 2)


def g(t):
    return Q(1, 2 << t)


def geometric(stop):
    return tuple(g(t) for t in range(stop)) + (2 * g(stop),)


def rank(rows):
    """Exact row reduction on differences from the first readout law."""
    rows = [tuple(map(Q, row)) for row in rows]
    pivots = {}
    for row in rows[1:]:
        diff = [x - y for x, y in zip(row, rows[0])]
        for i in range(len(diff)):
            lead = diff[i]
            if not lead:
                continue
            if i not in pivots:
                pivots[i] = tuple(d / lead for d in diff)
                break
            diff = [x - lead * y for x, y in zip(diff, pivots[i])]
    return len(pivots)


def branch_mass(x, y, r):
    """Enumerate all action and readout branches at a trigger."""
    law = [Q(0), Q(0)]
    positive = True
    for a, u in enumerate((1 - x, x)):
        options = ((1, Q(1)),) if a else enumerate((1 - y, y))
        for b, v in options:
            p = HALF + (b - r) / 4
            assert Q(1, 4) < p < Q(3, 4)
            for z, w in enumerate((1 - p, p)):
                mass = u * v * w
                law[z] += mass
                positive &= mass > 0
    assert sum(law) == 1
    assert law[1] - HALF == (x + (1 - x) * y - r) / 4
    return law[1], positive


def first_lower_bound(x):
    """Use exact rational x only to simulate a name with vanishing error."""
    assert x > 0
    for k in range(1, 80):
        scale = 1 << (k + 3)
        numerator = int(x * scale)
        if numerator > 8:
            assert 0 < Q(1, 1 << k) < x
            return k
    raise AssertionError("increase finite test window")


def threshold_tables():
    weights = geometric(4)
    assert sum(weights) == 1
    # Each raw stage emits nothing or a value from 0..3. Ignore duplicates.
    ranks = Counter()
    grid_checks = 0
    for raw in product(range(-1, 4), repeat=4):
        triggers = {t: v for t, v in enumerate(raw) if v >= 0 and raw.index(v) == t}
        r = {t: g(v) for t, v in triggers.items()}
        bound = max(triggers.values(), default=0)
        x = g(bound) / 2
        k = first_lower_bound(x)
        assert all(v < k for v in triggers.values())
        for t, target in r.items():
            y = (target - x) / (1 - x)
            assert branch_mass(x, y, target) == (HALF, True)
            assert branch_mass(Q(0), target, target) == (HALF, False)
            for j in range(17):
                a = Q(j, 16)
                if a < 1:
                    b = (target - a) / (1 - a)
                    assert (0 < a < 1 and 0 < b < 1) == (0 < a < target)
                else:
                    assert branch_mass(a, HALF, target)[0] > HALF
                grid_checks += 1
        laws = []
        for word in product((Q(0), Q(1)), repeat=len(r) + 1):
            hit = {t: branch_mass(word[0], b, r[t])[0] for t, b in zip(r, word[1:])}
            law = [p * z for t, p in enumerate(weights)
                   for z in (1 - hit.get(t, HALF), hit.get(t, HALF))]
            assert sum(law) == 1
            laws.append(law)
        d = rank(laws)
        assert d == len(triggers)
        ranks[d] += 1
    assert sum(ranks.values()) == 5**4
    return dict(raw_tables=sum(ranks.values()), rank_histogram=ranks, grid_cases=grid_checks)


def paired_law(events, actions):
    """The first six switches use three paired directions. The seventh diverts mass."""
    weights = geometric(2)
    times = geometric(7)
    law = [Q(0)] * 5
    for i, w in enumerate(weights):
        for t, q in enumerate(times):
            j = events.index(t) if t in events else -1
            if j in (2 * i, 2 * i + 1):
                p = HALF + ((-1)**j) * actions[j] / 4
            else:
                p = HALF
            law[0] += w * q * (1 - p)
            law[1 + i] += w * q * p
    if len(events) == 7:
        lost = times[events[-1]]
        law = [(1 - lost) * p for p in law]
        law[-1] += lost
    assert sum(law) == 1
    return law


def paired_tables():
    target = [HALF] + [p / 2 for p in geometric(2)] + [Q(0)]
    ranks = Counter()
    support = ordinary = vertices = 0
    for pattern in product((0, 1), repeat=7):
        events = [t for t, flip in enumerate(pattern) if flip]
        changes = len(events)
        a = min(6, changes)
        laws = [paired_law(events, control) for control in product((Q(0), Q(1)), repeat=a)]
        vertices += len(laws)
        d = rank(laws)
        assert d == (a + 1) // 2
        ranks[d] += 1
        exact = [v == target for v in laws]
        assert exact[0] == (changes < 7)
        ordinary += exact[0]
        if changes == 7:
            assert all(v[-1] > 0 for v in laws)
        elif changes % 2:
            i = d
            assert all(v[i] >= target[i] for v in laws)
            assert any(v[i] > target[i] for v in laws)
        else:
            x = [g(events[j ^ 1]) / 2 for j in range(changes)]
            assert all(0 < z < 1 for z in x)
            assert paired_law(events, x) == target
            support += 1
    assert (support, ordinary) == (64, 127)
    return dict(patterns=sum(ranks.values()), pure_policies=vertices,
                rank_histogram=ranks, ordinary_feasible=ordinary, full_support=support)


def lpo_tables():
    # First hit at 0..5, or no hit. Overflow never triggers.
    weights = geometric(6)
    records = 0
    for t in range(-1, 6):
        for x in ((Q(1, 128), HALF, Q(7, 8)) if t < 0 else (g(t),)):
            p = Q(0)
            for j, w in enumerate(weights):
                for a, mass in enumerate((1 - x, x)):
                    p += w * mass * (HALF + (a - g(t)) / 4 if j == t else HALF)
            assert p == HALF
            k = first_lower_bound(x)
            assert any(j == t for j in range(k)) == (t >= 0)
            records += 1
    return dict(first_hit_range=[0, 5], tested_positive_controls=records)


def finite_trees():
    # Standard binary heap indexing, root 1. All 15 internal nodes present.
    # Every surviving depth-four vertex continues as a full binary tree.
    paths = forbidden = 0
    for mask in range(1, 1 << 16):
        live = [False] * 32
        for j in range(16):
            live[16 + j] = bool(mask & (1 << j))
        for v in range(15, 0, -1):
            live[v] = live[2 * v] or live[2 * v + 1]
        v = 1
        while v < 16:
            l, r = live[2 * v], live[2 * v + 1]
            assert l or r
            bit = int(not l)
            if not (l and r):
                required = Q(1 + 2 * bit, 4)
                assert (required > HALF) == bool(bit)
                forbidden += 1
            v = 2 * v + bit
        assert mask & (1 << (v - 16))
        paths += 1
    for bit in (0, 1):
        target = Q(1 + 2 * bit, 4)
        for j in range(17):
            x = Q(j, 16)
            fair = sum(m * (HALF if a == bit else 0) for a, m in enumerate((1 - x, x)))
            assert (fair == HALF) == (x == bit)
            balance = sum(m * (HALF + (a - target) / 4)
                          for a, m in enumerate((1 - x, x)))
            assert (balance == HALF) == (x == target)
    return dict(depth_four_leaf_masks=paths, forced_steps_in_one_path=forbidden,
                forced_local_grid_checks=34)


def manifest():
    rows = []
    for name in FILES:
        data = (HERE / name).read_bytes()
        obj = b"blob " + str(len(data)).encode("ascii") + b"\0" + data
        rows.append(dict(path=PREFIX + name, git_blob_sha1="sha1:" + sha1(obj).hexdigest(),
                         sha256="sha256:" + sha256(data).hexdigest()))
    return dict(scope="portable_author_output_manifest_only", output_manifest=rows)


def encoded(x):
    return json.dumps(x, sort_keys=True, indent=2) + "\n"


def main():
    parser = ArgumentParser()
    flags = parser.add_mutually_exclusive_group()
    flags.add_argument("--manifest", action="store_true")
    flags.add_argument("--check", action="store_true")
    args = parser.parse_args()
    if not __debug__:
        raise RuntimeError("run without optimization")
    result = encoded(dict(threshold=threshold_tables(), paired=paired_tables(),
                          finite_trees=finite_trees(), lpo=lpo_tables()))
    if args.manifest or args.check:
        assert (HERE / "results.json").read_bytes() == result.encode()
        rows = encoded(manifest())
        if args.check:
            assert (HERE / "output_manifest.json").read_bytes() == rows.encode()
            print("OK")
        else:
            print(rows, end="")
    else:
        print(result, end="")


if __name__ == "__main__":
    main()
