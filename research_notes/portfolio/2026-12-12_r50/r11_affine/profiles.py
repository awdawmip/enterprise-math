"""Finite cycle certificate and input witnesses. Pure analytical count recurrence."""
from collections import Counter
from fractions import Fraction
import hashlib
import importlib.util
from itertools import product
import json
from math import lcm
from pathlib import Path


def load(filename):
    path = Path(__file__).resolve().with_name(filename + ".py")
    spec = importlib.util.spec_from_file_location("r11_" + filename, path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


a = load("affine")


def insist(test, message):
    if not test:
        raise ArithmeticError(message)


def rooted(walk):
    """A directed simple cycle starts at its least vertex. Edges indexed by target, port."""
    v = walk[-1]
    for j in a.PORTS:
        u = a.other(v, j)
        if u == walk[0]:
            yield tuple((y, 3 - (x ^ y).bit_length())
                        for x, y in zip(walk, walk[1:] + (u,)))
        elif u > walk[0] and u not in walk:
            yield from rooted(walk + (u,))


CYCLES = tuple(c for v in a.V for c in rooted((v,)))


def score(c, m):
    weight = sum((j + 3 - 2 * m[v][j]) // 3 for v, j in c)
    length = sum(m[v][j] for v, j in c)
    return weight, length


def vertex_set(c):
    return frozenset(v for v, _ in c)


def catalogue():
    """Retain a cycle if it can be positive and maximal on its own induced subgraph."""
    count = 0
    accepted = Counter()
    digest = hashlib.sha256()
    for c in CYCLES:
        allowed = [f for f in CYCLES if vertex_set(f) <= vertex_set(c)]
        for xs in product(*(range(int(j != 2), 3) for v, j in c)):
            count += 1
            m = [[2, 2, 2] for _ in a.V]
            for (v, j), n in zip(c, xs):
                m[v][j] = n
            w, d = score(c, m)
            if w <= 0 or not d:
                continue
            if any(y * d > w * z for y, z in (score(f, m) for f in allowed)):
                continue
            accepted[w, d, len(c)] += 1
            digest.update(bytes([len(c)] + [3 * v + j for v, j in c] + list(xs)))
    insist((len(CYCLES), count) == (68, 14820), "cycle enumeration")
    return {"cycles_by_size": dict(sorted(Counter(map(len, CYCLES)).items())),
            "decorations": count,
            "retained_w_length_sites_count": [list(k) + [v] for k, v in sorted(accepted.items())],
            "retained_sha256": digest.hexdigest()}


# (p, P, prefix length, stock m, optional prefix stock). Each stock lists targets 0..7.
ROWS = (
    (0, 3, 0, "220220222222222222222222"),
    (1, 2, 0, "222222222222222222222222"),
    (3, 9, 0, "222221222222222222222222"),
    (5, 16, 0, "221222212221222222222222"),
    (10, 32, 3, "221222122221122221221222", "220222122221122221221222"),
    (9, 30, 0, "221222122221122221221212"),
    (2, 7, 0, "222220222222222222222222"),
    (4, 14, 3, "221122222222122221222222", "220122222222122221222222"),
    (8, 28, 3, "221212122221122221221212", "220212122221122221221212"),
    (7, 26, 0, "221222122220122220220222"),
    (3, 12, 0, "220222212220222222222222"),
    (6, 24, 0, "220222122220122220221212"),
    (5, 22, 0, "220222122220122220220212"),
    (1, 5, 0, "221221222222222222222222"),
    (2, 10, 8, "220122222222122220222222", "220121222222122220222222"),
    (4, 20, 8, "220212122220122220220212", "220211122220122220220212"),
    (1, 8, 0, "221220222222222222222222"),
)
SECOND_NINE = (3, 9, 3, "221222222222221222222222", "220222222222221222222222")
# (prime, P, first gap d). The other gap is d + P/prime.
LOWER = ((2, 32, 81), (3, 9, 81), (5, 30, 80), (7, 28, 80), (11, 22, 82), (13, 26, 84))


def prepare(row, gap, stagger=False):
    _, _, width, stock, *before = row
    base = before[0] if before else stock
    dates = []
    for u, j, r in a.labels(1):
        rank = 2 if j != 2 or r == 3 else 1
        i = 3 * a.other(u, j) + j
        insist(int(base[i]) <= int(stock[i]), "monotone stock")
        if rank <= int(base[i]):
            dates.append(3)
        elif rank <= int(stock[i]):
            dates.append(3 + width)
        else:
            dates.append(3 + width + gap)
    if stagger:
        insist(dates[0] == max(dates) and a.labels(1)[0] == (0, 0, 1), "stagger")
        dates[0] += 1
    return a.Case(1, dates)


def lower_cases():
    for prime, period, gap in LOWER:
        row = SECOND_NINE if prime == 3 else next(x for x in ROWS if x[1] == period)
        for d in (gap, gap + period // prime):
            yield prime, row, d, prepare(row, d, stagger=(prime == 2))


def witness(row):
    p, period, width, stock, *prefix = row
    c = prepare(row, 90)
    s, _ = a.sample(c, width + 2)
    m = a.receipts(c, width + 3)
    insist("".join(str(x) for r in m for x in r) == stock, "stock")
    block = a.Block(s, m)
    tau, measured, gain = block.cycle
    insist((period, p) == (measured, gain), "least pair")
    pairs = [score(cycle, m) for cycle in CYCLES]
    if any(not d for w, d in pairs):
        insist((p, period) == (0, 3), "blocked pair")
        slope = None
    else:
        slope = max([Fraction(0)] + [Fraction(w, d) for w, d in pairs])
        insist(period == p * (2 + 3 * slope), "rate")
        slope = str(slope)
    states = [z for z, _ in block.records]
    insist(len(set(states[:-1])) == tau + period and states[-1] == states[tau], "repeat")
    return {"p": p, "P": period, "tau": tau, "lambda": slope,
            "prefix_length": width, "prefix": prefix[0] if prefix else None, "stock": stock}


def lower_table():
    records = {}
    for prime, row, d, c in lower_cases():
        first, levels, _ = a.terminal(c)
        records.setdefault(prime, []).append([d, first - c.M, levels[0] - levels[1]])
    bound = 1
    for prime, period, gap in LOWER:
        first, second = records[prime]
        insist(second[0] - first[0] == period // prime, "gap")
        insist(first[1] != second[1] and (first[2] == 0) != (second[2] == 0), "separation")
        power = 1
        while period % (power * prime) == 0:
            power *= prime
        bound *= power
    return records, bound


def main():
    proof = catalogue()
    targets = [witness(row) for row in ROWS]
    extra = witness(SECOND_NINE)
    lower, bound = lower_table()
    period = lcm(*(row[1] for row in ROWS))
    insist(period == bound == 1441440, "universal period")
    print(json.dumps({"cycle_check": proof, "profiles": targets, "second_nine": extra,
                      "lower_gap_H_minus_M_L_difference": lower, "universal": period},
                     sort_keys=True, indent=2))


if __name__ == "__main__":
    main()
