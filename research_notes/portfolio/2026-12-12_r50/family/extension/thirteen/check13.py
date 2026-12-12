"""Check every native R37 packet for aab with one public exit R0."""
from collections import defaultdict
from functools import lru_cache
from hashlib import sha256
from itertools import combinations, product
from pathlib import Path
import json
import sys

UPSTREAM = Path(__file__).resolve().parents[4] / "2026-12-05_r48" / "family"
sys.path.insert(0, str(UPSTREAM))
from check import literal
from r37_certificate import produce, verify
from r43_probes import Experiment

A = [0, 15, 18, 36, 6, 9, 12, 35, 3, 27, 30, 14, 32]
B = [7, 19, 22, 19, 23, 4, 25, 3, 37, 25, 3, 26, 35]
FIRST = 6144
N = len(A)
MASKS = range(1 << N)
ACTIONS = [None] + list(product(range(N), (-1, 0, 1)))


def require(ok, *error):
    if not ok:
        raise ValueError(error)


def machine():
    rules = {
        key: ACTIONS[code] for key, code in zip(product("ab", range(N)), A + B) if code
    }
    outward = [(c, i, j, d) for (c, i), (j, d) in rules.items()
               if (c, d) in (("a", -1), ("b", 1))]
    require(A[0] == 0 and len(B) == N and outward == [("b", 7, 0, 1), ("b", 10, 0, 1)], outward)
    return Experiment("aab", N, rules, "a", 0)


def native(exp):
    digest = sha256()
    rows = []
    for action in range(len(ACTIONS)):
        row = []
        for mask in MASKS:
            model = exp.model(action, mask)
            packet = produce(model)
            separate, events = literal(model)
            require(separate == packet, "literal mismatch", action, mask)
            checked = verify(model, packet)
            require(len(events) == 4 * N, "entry count", action, mask)
            for key, answer in events.items():
                require(checked.outputs(key) == answer, "entry mismatch", action, mask, key)
            require(exp.read(packet) == exp.signature(action, mask), "signature", action, mask)
            digest.update(packet)
            row.append(packet)
        rows.append(row)
    count = len(rows) * len(MASKS)
    return rows, dict(packets=count, bytes_each=len(rows[0][0]),
                      cells=exp.N * count, entries_with_prior=4 * N * count,
                      sha256_by_action_then_mask=digest.hexdigest())


def fixed(exp, rows):
    panel = [1 << i for i in range(N)]
    signatures = {tuple(row[g] for g in panel) for row in rows}
    require(len(signatures) == len(ACTIONS), "monochromatic panel")
    pairs = []
    used = set()
    for i, parent in enumerate(A):
        action = 3 * i + 2
        if i == 11:
            action, parent = 39, 38
        big, small = exp.profiles[action], exp.profiles[parent]
        require([u[0] for u in big] == [v[0] for v in small], "endpoints", i)
        differences = {}
        for name, cell, field in (("M", 0, 2), ("I", 1, 1)):
            x, y = big[cell][field], small[cell][field]
            require(x == y or x == y | (1 << i), "extension", action, parent, name)
            if x != y:
                differences[name] = y
        require(len(set(differences.values())) == 1, "no common blocker", i)
        blocker = next(iter(differences.values()))
        expected = {f for f in MASKS if f & (1 << i) and not f & blocker}
        observed = {f for f in MASKS if rows[action][f] != rows[parent][f]}
        require(expected == observed and (1 << i) in observed, "probe family", i)
        require(not used & observed, "overlap", i)
        used.update(observed)
        pairs.append(dict(i=i, pair=[action, parent], fields=list(differences),
                          blocker=blocker, count=len(observed)))
    for a, b in combinations(pairs, 2):
        require(a["blocker"] & (1 << b["i"]) or b["blocker"] & (1 << a["i"]),
                "missing direction", a["i"], b["i"])
    return dict(panel=panel, distinct=len(signatures), pairs=pairs,
                probes_in_union=len(used), disjoint_pairs_checked=N * (N - 1) // 2)


def adaptive(rows):
    @lru_cache(None)
    def follow(block):
        return [f for f in MASKS if len({rows[a][f] for a in block}) == len(block)]

    large, bad, good = 0, 0, []
    tree = []
    for f in MASKS:
        grouped = defaultdict(list)
        for a, row in enumerate(rows):
            grouped[row[f]].append(a)
        if max(map(len, grouped.values())) > 4:
            large += 1
            continue
        blocks = [tuple(b) for b in grouped.values() if len(b) > 1]
        if not all(follow(b) for b in blocks):
            bad += 1
            continue
        good.append(f)
        if f != FIRST:
            continue
        for packet, ids in sorted(grouped.items()):
            branch = dict(first_packet=packet.hex(), actions=ids)
            if len(ids) > 1:
                legal = follow(tuple(ids))
                g = legal[0]
                branch.update(second=g, legal_count=len(legal),
                              decision={rows[a][g].hex(): a for a in ids})
            tree.append(branch)
    require(FIRST in good and tree and large + bad + len(good) == len(MASKS), "roots")
    pending = [len(b["actions"]) for b in tree if len(b["actions"]) > 1]
    return dict(first=FIRST, pending_sizes=sorted(pending), tree=tree, all_good_roots=good,
                some_block_over_four=large, small_but_no_depth_two=bad)


def main():
    exp = machine()
    rows, stats = native(exp)
    active = [a for a, act in enumerate(ACTIONS) if act is None or act[1] >= 0]
    bins = defaultdict(list)
    for a in active:
        bins["".join(str(int(bool(x[0]))) for x in exp.profiles[a])].append(a)
    result = dict(states=N, word="aab", hidden=["a", 0], public_a=A, public_b=B,
                  active_endpoints=bins, native=stats, fixed=fixed(exp, rows),
                  adaptive=adaptive(rows))
    print(json.dumps(result, indent=2, sort_keys=True))


if __name__ == "__main__":
    main()
