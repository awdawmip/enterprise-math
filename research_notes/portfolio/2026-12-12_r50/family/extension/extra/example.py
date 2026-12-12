"""A 13-state table with four N actions and thirteen pending first-answer blocks."""
from collections import defaultdict
from functools import lru_cache
from itertools import combinations, product
import json
from pathlib import Path
import sys

BASE = Path(__file__).resolve().parents[4] / "2026-12-05_r48" / "family"
sys.path.insert(0, str(BASE))
from check import literal
from r37_certificate import produce, verify
from r43_probes import Experiment

A = [0, 24, 18, 36, 9, 33, 12, 35, 3, 27, 30, 20, 32]
B = [20, 3, 4, 13, 5, 14, 7, 0, 35, 25, 22, 38, 37]
FIRST = 6144
N = 13
MASKS = range(1 << N)
ACTIONS = [None] + list(product(range(N), (-1, 0, 1)))


def require(ok):
    if not ok:
        raise ValueError("failed verification")


def main():
    rules = {k: ACTIONS[c] for k, c in zip(product("ab", range(N)), A + B) if c}
    require(all(x == 0 or x % 3 != 1 for x in A))
    require([i for i, x in enumerate(B) if x and x % 3 == 0] == [1] and B[1] == 3)
    exp = Experiment("aab", N, rules, "a", 0)
    active = [a for a, z in enumerate(ACTIONS) if z is None or z[1] >= 0]

    def answer(a, f):
        u, v = exp.profiles[a]
        return u[0], v[0], bool(u[2] & f), bool(v[1] & f)

    def group(f):
        parts = defaultdict(list)
        for a in active:
            x, y, r, s = answer(a, f)
            parts[8 * bool(x) + 4 * bool(y) + 2 * r + s].append(a)
        return parts

    @lru_cache(None)
    def follow(ids):
        return [f for f in MASKS if len({answer(a, f) for a in ids}) == len(ids)]

    good, small = [], []
    for f in MASKS:
        groups = group(f)
        if max(map(len, groups.values())) > 4:
            continue
        small.append(f)
        if all(len(ids) == 1 or follow(tuple(ids)) for ids in groups.values()):
            good.append(f)
    require(good == [FIRST])
    parts = group(FIRST)
    require(set(parts) == set(range(16)) - {1, 3, 5})
    require(all(len(ids) >= 2 for ids in parts.values()))
    require(parts[2] == [5, 24] and parts[4] == [6, 15, 21])

    packets = {}
    for a in range(len(ACTIONS)):
        for f in [FIRST] + [1 << i for i in range(N)]:
            model = exp.model(a, f)
            packet = produce(model)
            other, events = literal(model)
            require(packet == other and exp.read(packet) == exp.signature(a, f))
            checked = verify(model, packet)
            require(all(checked.outputs(k) == v for k, v in events.items()))
            packets[a, f] = packet
    panel = [1 << i for i in range(N)]
    distinct = {tuple(packets[a, f] for f in panel) for a in range(len(ACTIONS))}
    require(len(distinct) == 40)
    require(len({packets[a, FIRST] for a in range(40)}) == N + 13)
    tree = []
    for g, ids in sorted(parts.items()):
        legal = follow(tuple(ids))
        choices = [i for i in range(N) if (1 << i) in legal]
        require(len(choices) == 1)
        second = 1 << choices[0]
        require(len({packets[a, FIRST] for a in ids}) == 1)
        require(len({packets[a, second] for a in ids}) == len(ids))
        tree.append(dict(block=g, actions=ids, singleton=choices[0], legal=len(legal)))

    pairs = []
    used = set()
    for i, parent in enumerate(A):
        a = 3 * i + 2
        if i == 11:
            a, parent = 38, 39
        x, y, r, s = exp.profiles[a][0], exp.profiles[a][1], \
            exp.profiles[parent][0], exp.profiles[parent][1]
        require(x[0] == r[0] and y[0] == s[0])
        diff = {}
        for field, large, small_set in (("M", x[2], r[2]), ("I", y[1], s[1])):
            if large != small_set:
                require(large == small_set | (1 << i))
                diff[field] = small_set
        require(len(set(diff.values())) == 1)
        blocker = next(iter(diff.values()))
        probes = set(follow((a, parent)))
        require(probes == {f for f in MASKS if f & (1 << i) and not f & blocker})
        require(probes and not used & probes)
        used.update(probes)
        pairs.append(dict(index=i, pair=[a, parent], fields=list(diff),
                          blocker=blocker, count=len(probes)))
    for u, v in combinations(pairs, 2):
        require(u["blocker"] >> v["index"] & 1 or v["blocker"] >> u["index"] & 1)
    print(json.dumps(dict(first=FIRST, first_no_overflow=small, first_successful=good,
                          checked_packets=len(packets), fixed_classes=len(distinct),
                          pairs=pairs, tree=tree), indent=2, sort_keys=True))


if __name__ == "__main__":
    main()
