"""Reconstruct original integer centers, verify the game, replay the R50 policy.

Run python3 -B check.py from this directory with Node.js and Python >=3.10.
The proof covers every f. The numerical/audit checks here are finite.
"""
from collections import Counter
from functools import lru_cache
from hashlib import sha256
import json
from pathlib import Path
from random import Random
import subprocess

from policy import A, B, LOW, NIBBLE, X, XB, cost, discount, identify, support


HERE = Path(__file__).resolve().parent
GENERATOR = HERE.parents[3] / "research_checks/R5_F8_REBUILD_20261202_695bbd77.js"
GEN_SHA = "318f75380f1cdf522d2d04e440d5611cb8717573c441ad7608197d73a1392052"
CENTERS = "98597812f7c6616acc3294bdc55273ad13f2604f43dabb057aaab9fb41e8cdf8"
L = 25845652773852463277015040000
U = 58182461585441404127941754880
FIVE = (18, 24, 17, 82, 34)
PRICES = (214, 215, 216, 223, 296)
PAIR = (1 << X) | (1 << B)
TRIPLE = PAIR | (1 << A)


def digest(obj):
    return sha256(json.dumps(obj, sort_keys=True, separators=(",", ":")).encode()).hexdigest()


def reconstruct():
    raw = GENERATOR.read_bytes()
    assert sha256(raw).hexdigest() == GEN_SHA
    cmd = ["node", "--jitless", "--max-old-space-size=192", "--max-semi-space-size=4",
           "--single-threaded", "-"]
    trailer = b"\nconst a=verify(); console.log(canonical(a.counts));"
    packet = json.loads(subprocess.check_output(cmd, input=raw + trailer))
    assert digest(packet) == CENTERS
    rows = {k: xs for k, *xs in packet}
    assert list(rows) == list(range(214, 315))
    assert all(len(row) == 256 for row in rows.values())
    return rows


def masks(row, tau):
    # Probe each endpoint and one point in every adjacent open cell, using
    # exact rational comparison via twice the scalar. Includes empty support.
    cuts = {2 * n + sign * tau for n in set(row) for sign in (-1, 1)}
    return {sum(1 << i for i, n in enumerate(row) if abs(y - 4 * n) <= 2 * tau)
            for cut in cuts for y in (2 * cut - 1, 2 * cut, 2 * cut + 1)}


def maximal(supports):
    return tuple(sorted(s for s in supports if not any((s | t) == t and s != t
                                                        for t in supports)))


def lower_check(rows):
    exclusions = Counter()
    answer_log = []
    actions = {}
    cheapest = [None] * 4
    for k, row in rows.items():
        centers = [row[h] for h in FIVE]
        meet_x = [i for i, n in enumerate(centers) if abs(n - centers[0]) <= L]
        y = max(2 * centers[i] - L for i in meet_x)
        assert support(centers, L, y) == sum(1 << i for i in meet_x)
        excluded = tuple(h for i, h in enumerate(FIVE) if i not in meet_x)
        expected = ((17,) if k == 214 else (24,) if k == 215 else
                    (24, 17) if 216 <= k <= 221 else (82,) if 223 <= k <= 290 else
                    (34,) if 296 <= k <= 312 else ())
        assert excluded == expected
        exclusions[excluded] += 1
        for i in range(1, 5):
            if i not in meet_x and cheapest[i - 1] is None:
                cheapest[i - 1] = k
        y2 = 2 * centers[1] if 216 <= k <= 221 else y
        low = support(centers[:3], L, y2)
        # At 221, A and B have identical centers. The lower certificate
        # conservatively discards one additional unit for B.
        assert low == (3 if k == 214 else 5 if k == 215 else 2 if 216 <= k <= 220 else
                       6 if k == 221 else 7)
        answer_log.append([k, y, y2, excluded, low])
        groups = maximal(masks(centers, L))
        actions[groups] = min(actions.get(groups, k), k)
    assert cheapest == [215, 214, 223, 296]

    @lru_cache(None)
    def solve(c):
        if sum(a > 0 for a in c) <= 1:
            return 0
        best = float("inf")
        for groups, price in actions.items():
            nxt = {tuple(a if (s >> i) & 1 else max(a - 1, 0)
                         for i, a in enumerate(c)) for s in groups}
            if c not in nxt:
                best = min(best, price + max(solve(t) for t in nxt))
        return best

    values = [solve((f + 1,) * 5) for f in range(9)]
    assert values == [cost(f) for f in range(9)]
    return {
        "answer_sha256": digest(answer_log),
        "cheapest_for_24_17_82_34": cheapest,
        "exclusions": {str(k): v for k, v in exclusions.items()},
        "five_label_minimax_f0_to_f8": values,
        "five_label_states": solve.cache_info().currsize,
        "distinct_five_label_actions": len(actions),
    }


def upper_check(rows):
    groups = {k: masks(rows[k], U - 1) for k in PRICES}
    max_sizes = {k: len(maximal(s)) for k, s in groups.items()}
    assert max_sizes == {214: 18, 215: 29, 216: 31, 223: 4, 296: 4}
    for k in (223, 296):
        idx = (lambda h: h // 64) if k == 223 else (lambda h: h // 16 % 4)
        expected = {sum(1 << h for h in range(256) if idx(h) == i) for i in range(4)}
        assert groups[k] == {0, *expected}
    local = {k: set() for k in (214, 215, 216)}
    for k in local:
        for s in groups[k]:
            if k == 216 and s & LOW[A]:
                assert (s | LOW[A]) == LOW[A]
            if k == 215 and s & XB:
                assert not s & LOW[A]
            for base in range(0, 256, 16):
                hit = (s >> base) & NIBBLE
                local[k].add(hit)
                if k == 216:
                    assert hit.bit_count() <= 1
                elif k == 215:
                    assert hit.bit_count() <= 1 or hit == PAIR
                else:
                    assert hit.bit_count() <= 2
                    if hit.bit_count() == 2:
                        assert not hit & (1 << B)
                        assert not hit & (1 << X) or hit == (1 << X) | (1 << A)
    transitions = 0
    for live in range(1 << 16):
        n = live.bit_count()
        if n < 2:
            continue
        for hit in local[214 if live == PAIR else 215]:
            assert live & ~hit
            transitions += 1
        if live & PAIR != PAIR or live == PAIR:
            continue
        for hit in local[215 if live == TRIPLE else 214]:
            gone = live & ~hit
            assert gone.bit_count() >= 2 or (live == TRIPLE and gone == 1 << A)
            transitions += 1
    return {
        "maximal_support_counts": max_sizes,
        "support_counts_including_empty": {k: len(s) for k, s in groups.items()},
        "all_live_set_tail_checks": transitions,
    }


def arithmetic():
    for f in range(46009):
        d, residue = divmod(208 * f, 46009)
        assert d == discount(f)
        assert discount(f + 1) - d in (0, 1)
        assert discount(f + 46009) == d + 208
        if not d:
            continue
        w, n, m = 213 * d + 1, 212 * d + 1, (d + 7) // 8
        assert 216 * w + d + residue == 208 * f + 216
        assert n + d == w and 2 * (d + m - 1) <= w
        assert f - 214 * d >= (d - 1) // 208
        # Check the cheapest common prefix needed for a positive discount.
        assert 216 * (213 * (d + 1) + 1) + d + 1 > 208 * f + 216
    for f in range(1, 18):
        F, target = f + 1, 735 + 950 * f
        for u in range(F):
            for v in range(F - u):
                for w in range(F - u - v):
                    for i in range(F - u - w):
                        for p in range(F - u - w - i):
                            g = F - u - i - w - p
                            paid = 519 * F + 214 * (u + i) + 215 * (F - w) + 216 * (w + p)
                            # At A's exit: switch the answer and keep X,A alive
                            # if possible, or follow X,B on the displayed path.
                            assert paid + 215 * (F - p - 1) == target - g + 213 * (u + i)
                            assert paid + 214 * (F - p + g - 1) == target - w + 1 + 212 * (u + i + g)
                            assert v + (F - w - v) == F - w
    return {
        "residues_checked": 46009,
        "costs": {f: cost(f) for f in (0, 8, 213, 214, 221, 222, 442, 443, 46009, 10**12)},
    }


def replay(rows):
    cases = total_calls = 0
    worst = {}
    support_cache = {}

    def honest(k, h):
        key = (k, h)
        if key not in support_cache:
            support_cache[key] = support(rows[k], L, 2 * rows[k][h])
        return support_cache[key]

    def meet(k, a, b):
        y = max(2 * rows[k][a], 2 * rows[k][b]) - L
        mask = support(rows[k], L, y)
        assert (mask >> a) & (mask >> b) & 1
        return mask

    def run(f, h, answer):
        nonlocal cases, total_calls
        calls = Counter()
        spent = wrong = 0

        def read(k):
            nonlocal spent, wrong
            calls[k] += 1
            spent += k
            mask = answer(k, calls[k], wrong)
            wrong += not (mask >> h) & 1
            assert wrong <= f
            return mask

        assert identify(f, read) == h
        assert spent <= cost(f)
        cases += 1
        total_calls += sum(calls.values())
        return spent, wrong, dict(calls)

    common = meet(215, 18, 17)
    for f in (0, 1, 8, 213, 214, 221, 222, 442, 443, 1000, 1770, 1991, 46009):
        d = discount(f)
        w = 213 * d + 1

        def tight(k, i, wrong):
            if k == 216:
                cutoff = w if d else f or 1
                return honest(k, 18 if i <= cutoff else 24)
            if d and k == 215:
                return common
            if not d and k == 215 and i < f:
                return honest(k, 24)
            if d and k == 214 and i <= 214 * d:
                return honest(k, 17)
            return honest(k, 18)

        paid, errors, path = run(f, 18, tight)
        assert (paid, errors) == (cost(f), f)
        worst[f] = {"paid": paid, "errors": errors, "calls": path}

    for f in (222, 443, 1991):
        m = (discount(f) + 7) // 8
        # Exercise each mode. On the high branch, spend the full allowed
        # number of lies on 223, including cases with more stored answers
        # than the final residual allowance.
        for h in (18, 24):
            for special in (0, m - 1, m):
                for hard in (False, True):
                    def branch(k, i, wrong):
                        if k == 223 and hard and wrong < f:
                            return honest(k, h + 64)
                        if k == 216 and h == 18 and i <= special and wrong < f:
                            return honest(k, 24)
                        if k == 215 and h == 24 and i <= special and wrong < f:
                            return common
                        return honest(k, h)

                    run(f, h, branch)

    rand = Random(20261212)
    sets = {k: sorted(masks(rows[k], U - 1)) for k in PRICES}
    for f in (0, 1, 8, 222, 443):
        for h in range(256):
            run(f, h, lambda k, i, wrong: honest(k, h))
            # Choose one tau throughout this game. Empty and non-maximal
            # supports remain admissible as arbitrary errors.
            ok = {k: [s for s in gs if s >> h & 1] for k, gs in sets.items()}

            def noisy(k, i, wrong):
                options = sets[k] if wrong < f and rand.randrange(7) == 0 else ok[k]
                return rand.choice(options)

            run(f, h, noisy)
    return {"fixed_label_histories": cases, "queries": total_calls, "tight": worst}


def main():
    rows = reconstruct()
    print(json.dumps({
        "generator_sha256": GEN_SHA,
        "center_sha256": CENTERS,
        "centers": sum(map(len, rows.values())),
        "lower": lower_check(rows),
        "upper": upper_check(rows),
        "integer_checks": arithmetic(),
        "replay": replay(rows),
    }, sort_keys=True, indent=2))


if __name__ == "__main__":
    main()
