"""Verify every raw packet and all singleton separations of a ten-state example."""
from collections import defaultdict
from hashlib import sha256
from itertools import combinations, product
import json
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "sixteen"))
from challenge16 import Experiment, literal, produce, verify, require


N = 10
A_ROW = [0, 18, 21, 30, 6, 12, 29, 9, 24, 14]
B_ROW = [26, 16, 29, 0, 3, 14, 4, 7, 25, 25]
ACTIONS = [None] + list(product(range(N), (-1, 0, 1)))
RULES = {k: ACTIONS[a] for k, a in zip(product("ab", range(N)), A_ROW + B_ROW) if a}
EXP = Experiment("aab", N, RULES, "a", 0)
MASKS = range(1 << N)
IDS = range(len(ACTIONS))
CODES = [x for x in IDS if x % 3 != 1]
FIRST = 512
FOLLOW = {0: 0, 4: 1, 6: 2, 7: 3, 8: 4, 10: 5, 11: 6, 12: 0, 13: 7, 14: 8}
TRIAD = (3, 26, 27)
ORDINARY = {i: tuple(sorted((3*i + 2, A_ROW[i]))) for i in range(1, 9)}


def fields(x):
    u, v = EXP.profiles[x]
    return u[2], v[1]


def label(x, m):
    u, v = EXP.profiles[x]
    return 8 * bool(u[0]) + 4 * bool(v[0]) + 2 * bool(u[2] & m) + bool(v[1] & m)


def packets():
    separations = {p: 0 for p in combinations(CODES, 2)}
    trace = sha256()
    for m in MASKS:
        raw = {}
        for x in IDS:
            model = EXP.model(x, m)
            raw[x] = produce(model)
            other, events = literal(model)
            require(raw[x] == other and EXP.read(raw[x]) == EXP.signature(x, m))
            verified = verify(model, raw[x])
            require(all(verified.outputs(k) == v for k, v in events.items()))
            trace.update(len(raw[x]).to_bytes(8, "big"))
            trace.update(raw[x])
        answer = {x: label(x, m) for x in CODES}
        require(len(set(raw.values())) == N + len(set(answer.values())))
        for p in separations:
            a, b = p
            require((raw[a] == raw[b]) == (answer[a] == answer[b]))
            if raw[a] != raw[b]:
                separations[p] |= 1 << m
    return separations, trace.hexdigest()


def inspect():
    require([a for a in A_ROW if a % 3 == 1] == [])
    require([a for a in B_ROW if a and a % 3 == 0] == [3])
    sep, digest = packets()
    success = []
    for m in MASKS:
        parts = defaultdict(list)
        for a in CODES:
            parts[label(a, m)].append(a)
        for block in parts.values():
            allowed = (1 << len(MASKS)) - 1
            for pair in combinations(block, 2):
                allowed &= sep[pair]
            if not allowed:
                break
        else:
            success.append(m)
    require(FIRST in success)
    first_blocks = defaultdict(list)
    for a in CODES:
        g = label(a, FIRST)
        first_blocks[g].append(a)
    require(set(FOLLOW) == {g for g, block in first_blocks.items() if len(block) >= 2})
    for g, i in FOLLOW.items():
        require(len(first_blocks[g]) == len({label(a, 1 << i) for a in first_blocks[g]}))

    triad = list(combinations(TRIAD, 2))
    for p, q in combinations(ORDINARY.values(), 2):
        require(not (sep[p] & sep[q]))
    for p, q in product(ORDINARY.values(), triad):
        require(not (sep[p] & sep[q]))
    for p, q in combinations(triad, 2):
        require(sep[p] & sep[q])
    require(not (sep[triad[0]] & sep[triad[1]] & sep[triad[2]]))
    singles = defaultdict(list)
    for p, bits in sep.items():
        wins = [i for i in range(N) if bits & (1 << (1 << i))]
        require(wins)
        if len(wins) == 1:
            singles[wins[0]].append(p)
    for i, p in ORDINARY.items():
        require(singles[i] == [p])
    require(singles[0] == [(0, 2), (3, 27)])
    require(singles[9] == [(14, 29), (26, 27)])
    for i, p, q in [(3, (0, 2), ORDINARY[1]), (516, (14, 29), ORDINARY[2]),
                    (513, (3, 27), (26, 27))]:
        require(sep[p] & sep[q] & (1 << i))
    weights = {1 << i: 2 for i in ORDINARY}
    weights.update({1: 1, 512: 1, 513: 1})
    require(sum(weights.values()) == 19)
    for bits in sep.values():
        require(sum(w for m, w in weights.items() if bits & (1 << m)) >= 2)
    for m in MASKS:
        v = 2 * sum(bool(sep[p] & (1 << m)) for p in ORDINARY.values())
        v += sum(bool(sep[p] & (1 << m)) for p in triad)
        require(v <= 2)
    return dict(a=A_ROW, b=B_ROW, first=FIRST, successful=success, blocks=first_blocks, follow=FOLLOW,
                packets=len(MASKS) * len(IDS), packets_sha256=digest,
                profiles={x: [label(x, 0) // 4, *fields(x)] for x in CODES},
                single_support=singles, ordinary=ORDINARY, triad=TRIAD,
                half_units=weights, clique_size=9, fixed=10)


if __name__ == "__main__":
    print(json.dumps(inspect(), indent=2, sort_keys=True))
