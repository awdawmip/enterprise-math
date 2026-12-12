"""True 16-state packets testing the necessity of reasoning about other probes."""
from collections import defaultdict
from itertools import product, combinations
from pathlib import Path
import json
import sys

BASE = Path(__file__).resolve().parents[3] / "2026-12-05_r48" / "family"
sys.path.insert(0, str(BASE))
from check import literal
from r37_certificate import produce, verify
from r43_probes import Experiment

A = [0, 27, 36, 42, 12, 23, 33, 14, 15, 3, 18, 24, 45, 29, 48, 41]
B = [25, 32, 38, 4, 31, 20, 3, 37, 7, 1, 38, 11, 16, 29, 46, 28]
FIRST = 8320
FOLLOW = [1, 33792, 48, 544, 386, 514, 13824, 2050, 8194, 64, 12, 8, 2560, 4096, 16384, 32776]
PANEL = [1536, 264, 8224, 576, 640, 6, 2050, 32896, 129, 8320, 528, 12416, 24704]


A2 = [0, 23, 0, 6, 30, 39, 33, 36, 12, 45, 21, 24, 48, 3, 42, 2]
B2 = [31, 26, 26, 3, 37, 14, 25, 17, 0, 16, 22, 10, 13, 47, 40, 28]
FOLLOW2 = [1, 32772, 8, 45448, 256, 2080, 13952, 2050, 36914, 36928, 52, 2, 10240, 22534, 4736, 4100]
PANEL2 = [6, 33024, 164, 2052, 4228, 32852, 644, 12, 10244, 18436, 32788, 1156, 129]


def require(ok):
    if not ok:
        raise ValueError("test failed")


def test(A, B, FIRST, FOLLOW, PANEL, gap):
    acts = [None] + list(product(range(16), (-1, 0, 1)))
    rules = {key: acts[v] for key, v in zip(product("ab", range(16)), A + B) if v}
    exp = Experiment("aab", 16, rules, "a", 0)
    require(all(x == 0 or x % 3 != 1 for x in A))
    require([x for x in B if x and x % 3 == 0] == [3])
    masks = sorted(set([FIRST, 65, 1025, 1024] + FOLLOW + PANEL))
    packets = {}
    for a, f in product(range(len(acts)), masks):
        m = exp.model(a, f)
        packet = produce(m)
        other, events = literal(m)
        require(other == packet and exp.read(packet) == exp.signature(a, f))
        checked = verify(m, packet)
        require(all(checked.outputs(key) == answer for key, answer in events.items()))
        packets[a, f] = packet

    def split(ids, fs):
        return len(ids) == len({tuple(packets[a, f] for f in fs) for a in ids})

    blocks = defaultdict(list)
    for a, act in enumerate(acts):
        if act is not None and act[1] < 0:
            continue
        u, v = exp.profiles[a]
        key = 8 * bool(u[0]) + 4 * bool(v[0]) + 2 * bool(u[2] & FIRST) + bool(v[1] & FIRST)
        blocks[key].append(a)
    require(set(blocks) == set(range(16)) - {gap})
    for g, ids in blocks.items():
        require(len(ids) in (2, 3) and split(ids, [FOLLOW[g]]))
        require(all(packets[a, FIRST] == packets[ids[0], FIRST] for a in ids))
    require(len({packets[a, FIRST] for a in range(len(acts))}) == 31)
    require(split(range(len(acts)), PANEL))

    # Binary blocks share no resolving mask. Their endpoints are already fixed.
    pairs = {g: tuple(v) for g, v in blocks.items() if len(v) == 2}
    triples = {g: list(combinations(v, 2)) for g, v in blocks.items() if len(v) == 3}
    helps = {g: [set(), set(), set()] for g in triples}
    hits = 0
    for mask in range(1 << 16):
        def answer(a):
            u, v = exp.profiles[a]
            return bool(u[2] & mask), bool(v[1] & mask)

        solved = [g for g, (a, b) in pairs.items() if answer(a) != answer(b)]
        require(len(solved) <= 1)
        if solved:
            hits += 1
            for g, rows in triples.items():
                for j, (a, b) in enumerate(rows):
                    if answer(a) != answer(b):
                        helps[g][j].add(solved[0])
    for g in triples:
        require(not any(split(pair, [FOLLOW[g]]) for pair in pairs.values()))
    if gap == 5:
        require(blocks[6] == [18, 21, 32])
        require(blocks[0] == [0, 2] and blocks[1] == [6, 9])
        for pair, mask in zip(triples[6], (65, 1025, 65)):
            require(split(blocks[0], [mask]) and split(pair, [mask]))
            require(split(blocks[1], [1024]) and split(pair, [1024]))
    else:
        require(gap == 1)
        for rows in helps.values():
            require(min(map(len, rows)) <= 1)
        require(any(all(rows) and len(set.union(*rows)) > 1 for rows in helps.values()))
    return dict(first=FIRST, pending=blocks, supplied_panel=PANEL,
                checked_packets=len(packets), projection_masks=1 << 16,
                exactly_one_binary_split=hits,
                binary_helpers_by_pair={g: list(map(sorted, rows)) for g, rows in helps.items()})


def main():
    reports = [test(A, B, FIRST, FOLLOW, PANEL, 5), test(A2, B2, 32900, FOLLOW2, PANEL2, 1)]
    print(json.dumps(reports, indent=2, sort_keys=True))


if __name__ == "__main__":
    main()
