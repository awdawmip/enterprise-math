"""Fourteen exclusive requirements need not provide a depth-two tree."""
from collections import defaultdict
from itertools import combinations, product
from pathlib import Path
import json
import sys

BASE = Path(__file__).resolve().parents[3] / "2026-12-05_r48" / "family"
sys.path.insert(0, str(BASE))
from check import literal
from r37_certificate import produce, verify
from r43_probes import Experiment


A = [0, 24, 18, 36, 9, 33, 12, 35, 3, 27, 30, 20, 32, 21]
B = [40, 3, 4, 41, 5, 14, 7, 0, 35, 25, 22, 38, 37, 13]
FIRST = 6144
N = 14
ACTIONS = [None] + list(product(range(N), (-1, 0, 1)))
MASKS = range(1 << N)
PAIRS = [(3*i+2, a) if i != 11 else (38, 39) for i, a in enumerate(A)]


def require(ok):
    if not ok:
        raise ValueError("counterexample failed")


def main():
    require(all(a % 3 != 1 for a in A))
    require([b for b in B if b and b % 3 == 0] == [3])
    rules = {k: ACTIONS[a] for k, a in zip(product("ab", range(N)), A + B) if a}
    exp = Experiment("aab", N, rules, "a", 0)
    active = [a for a in range(len(ACTIONS)) if a % 3 != 1]
    rows = {}
    for a in active:
        u, v = exp.profiles[a]
        rows[a] = (8 * bool(u[0]) + 4 * bool(v[0]), u[2], v[1])

    def answer(a, f):
        g, m, t = rows[a]
        return g + 2 * bool(m & f) + bool(t & f)

    used, records = set(), []
    for i, (a, b) in enumerate(PAIRS):
        fields = {}
        for j, name in enumerate(("M", "I"), 1):
            x, y = rows[a][j], rows[b][j]
            if x != y:
                require(x ^ y == 1 << i)
                fields[name] = x & y
        require(len(set(fields.values())) == 1 and rows[a][0] == rows[b][0])
        c = next(iter(fields.values()))
        probes = {f for f in MASKS if answer(a, f) != answer(b, f)}
        require(probes == {f for f in MASKS if f & (1 << i) and not c & f})
        require(probes and not used & probes)
        used |= probes
        records.append(dict(pair=(a, b), blocker=c, fields=list(fields), count=len(probes)))
    for i, j in combinations(range(N), 2):
        require(records[i]["blocker"] >> j & 1 or records[j]["blocker"] >> i & 1)

    roots = []
    for f in MASKS:
        uncut = [answer(a, f) for a, b in PAIRS if answer(a, f) == answer(b, f)]
        if len(uncut) == len(set(uncut)):
            roots.append(f)
    require(roots == [FIRST])
    blocks = defaultdict(list)
    for a in active:
        blocks[answer(a, FIRST)].append(a)
    require(blocks[4] == [6, 15, 21, 41] and blocks[8] == [9, 14, 42])
    require(len(blocks) == 13 and min(map(len, blocks.values())) == 2)
    tree = {}
    for g, ids in sorted(blocks.items()):
        opts = [f for f in MASKS if len({answer(a, f) for a in ids}) == len(ids)]
        if g in (4, 8):
            require(not opts)
            follow = [2 if g == 4 else 4, 13]
        else:
            follow = [next(i for i in range(N) if (1 << i) in opts)]
        tree[g] = dict(actions=ids, one_probe_count=len(opts), follow=follow)

    packets = {}
    panel = [1 << i for i in range(N)]
    for a in range(len(ACTIONS)):
        for f in [FIRST] + panel:
            model = exp.model(a, f)
            packet = produce(model)
            other, events = literal(model)
            require(packet == other and exp.read(packet) == exp.signature(a, f))
            checked = verify(model, packet)
            require(all(checked.outputs(k) == v for k, v in events.items()))
            packets[a, f] = packet
    require(len({tuple(packets[a, f] for f in panel) for a in range(len(ACTIONS))}) == len(ACTIONS))
    require(len({packets[a, FIRST] for a in range(len(ACTIONS))}) == 27)
    for entry in tree.values():
        ids = entry["actions"]
        require(len({packets[a, FIRST] for a in ids}) == 1)
        require(len({tuple(packets[a, 1 << i] for i in entry["follow"]) for a in ids}) == len(ids))
    print(json.dumps(dict(checked_packets=len(packets), masks=len(MASKS), distinct_uncut_blocks=roots,
                          pairs=records, exclusive_probes=len(used), tree=tree),
                     indent=2, sort_keys=True))


if __name__ == "__main__":
    main()
