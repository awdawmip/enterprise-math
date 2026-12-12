"""Directly check the interval description and its subset recurrence."""
from itertools import combinations, permutations, product
import json

from overlap import A_ROW, B_ROW, FIRST, Experiment, require


def label(exp, x, m):
    u, v = exp.profiles[x]
    return 8 * bool(u[0]) + 4 * bool(v[0]) + 2 * bool(u[2] & m) + bool(v[1] & m)


def fields(exp, x):
    u, v = exp.profiles[x]
    return u[2], v[1]


def check(a_row, b_row, first):
    n = len(a_row)
    names = range(n)
    actions = [None] + list(product(names, (-1, 0, 1)))
    rules = {k: actions[x] for k, x in zip(product("ab", names), a_row + b_row) if x}
    exp = Experiment("aab", n, rules, "a", 0)
    codes = [x for x in range(len(actions)) if x % 3 != 1]
    pairs = list(combinations(codes, 2))
    bits = {p: 1 << pos for pos, p in enumerate(pairs)}
    natural = [tuple(sorted((3*i + 2, a_row[i]))) for i in names]
    singleton = [1 << i for i in names]
    allowed = set(singleton + [first] + [2**i + 2**j for i, j in combinations(names, 2)])
    same = {}
    for m in allowed:
        out = {x: label(exp, x, m) for x in codes}
        same[m] = sum(bits[x, y] for x, y in pairs if out[x] == out[y])
    tail = [i for i, p in enumerate(natural) if not same[first] & bits[p]]
    result = {}
    for i, k in permutations(tail, 2):
        initial = 2**i + 2**k
        leaves = [j for j in names if j not in (i, k)
                  and not same[2**i + 2**j] & bits[natural[j]]]
        eligible = sum(2**j for j in leaves)
        survivors = same[initial] & same[first]
        intervals = []
        for p, bit in bits.items():
            if p in natural or not survivors & bit:
                continue
            (m, v), (r, w) = (fields(exp, a) for a in p)
            need = ((m ^ r) | (v ^ w)) & ~initial
            ban = sum(2**j for j in leaves if not same[2**i + 2**j] & bit)
            if not need & ~eligible and not need & ban:
                intervals.append((bit, need, ban))
        require(len(intervals) <= len(tail) + (6 if n == 13 else 2))

        possible = [x == 0 for x in range(1 << len(intervals))]
        for j in leaves:
            x = sum(1 << pos for pos, (_, need, _) in enumerate(intervals) if need & (1 << j))
            y = sum(1 << pos for pos, (_, _, ban) in enumerate(intervals) if ban & (1 << j))
            possible = [possible[z & ~x] or possible[z & ~y] for z in range(len(possible))]
        successes = 0
        sample = None
        for choice in range(1 << len(leaves)):
            selected = sum(2**j for r, j in enumerate(leaves) if choice & (1 << r))
            left = same[initial]
            for j in names:
                if j not in (i, k):
                    m = 2**j + (2**i if selected & 2**j else 0)
                    left &= same[m]
            predicted = sum(bit for bit, need, ban in intervals
                            if not need & ~selected and not ban & selected)
            require(left == predicted)
            if not left:
                successes += 1
                if sample is None:
                    sample = selected
            if n == 6 and (i, k) == (1, 2):
                if not selected:
                    require(left == bits[5, 9])
                if selected == 1:
                    require(left == 0)
        require(possible[-1] == (successes > 0))
        if not successes:
            base = [ban for _, need, ban in intervals if not need]
            require(base and min(m.bit_count() for m in base) <= len(intervals) - len(base))
        result[f"{i},{k}"] = dict(candidates=len(intervals), leaves=eligible,
                                  panels=2**len(leaves), successes=successes, sample=sample)
    return result


if __name__ == "__main__":
    data = {"6": check(A_ROW, B_ROW, FIRST)}
    data["13"] = check([0, 15, 18, 36, 6, 9, 12, 35, 3, 27, 30, 14, 32],
                       [7, 19, 22, 19, 23, 4, 25, 3, 37, 25, 3, 26, 35], 6144)
    require(len(data["13"]) == 2 and all(not e["successes"] for e in data["13"].values()))
    print(json.dumps(data, indent=2, sort_keys=True))
