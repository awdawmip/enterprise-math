"""Exact checks for the three remaining forced prices, Python 3.10+ and Node."""
from collections import Counter
from fractions import Fraction
from functools import lru_cache
import json
from random import Random

from remaining import (A, B, L, LOW, NIBBLE, PAIR, TAU_219, TAU_221, U, X,
                       XB, ZERO_X, ab_offset, discount, forced_value, identify_forced)
from check import CENTERS, GEN_SHA, digest, masks, maximal, reconstruct, support


def geometry(rows):
    # In the lower game there are only five test types. Every outcome of
    # the cheaper test can be lifted to one actual scalar at the chosen price.
    block = [64 * g + 16 * j + l for g in (0, 1) for j in (1, 2) for l in range(16)]
    record = []
    for k, row in rows.items():
        def key(h):
            l = h % 16
            if k == 214:
                return {8: 2, 9: 3, 12: 6, 13: 7}.get(l, l)
            if k == 215:
                return X if l == B else l
            if k <= 221:
                return l
            if 223 <= k <= 290:
                return h // 64
            if 296 <= k <= 312:
                return h // 16 % 4
            return 0

        for outcome in sorted(set(map(key, block))):
            group = [h for h in block if key(h) == outcome]
            y = max(2 * row[h] - L for h in group)
            assert all(abs(y - 2 * row[h]) <= L for h in group)
            record.append([k, group, y])
    for k, a, b, threshold in ((219, 9, 12, TAU_219), (220, 9, 12, 0),
                                (221, 8, 1, 0), (221, 9, 12, 0), (221, 0, X, TAU_221)):
        row = rows[k]
        assert abs(row[a] - row[b]) == threshold
        tau = max(L, threshold)
        y = row[a] + row[b]
        assert all(abs(y - 2 * row[h]) <= tau for h in block if h % 16 in (a, b))

    # Any smaller support is contained in one maximal U-1 support, since
    # all centers are integers. Equal centers never split at smaller tau.
    sets = {k: sorted(masks(rows[k], U - 1)) for k in range(214, 222)}
    for k in sets:
        assert all(rows[k][i] == rows[k][(i // 128) * 128 + i % 16] for i in range(256))
    for k in (215, 216):
        for s in sets[k]:
            if s & LOW[A]:
                assert s & ~LOW[A] == 0
            if k == 215 and s & XB or k == 216 and s & LOW[B]:
                assert not (s >> 128 and s & ((1 << 128) - 1))
                assert s & ~XB == 0
    for i in (0, 128):
        assert rows[221][i + A] == rows[221][i + B]
        for s in sets[214]:
            loc = s >> i & NIBBLE
            if loc & (1 | (1 << B)):
                assert loc.bit_count() == 1
    local = {}
    for k in (219, 220, 221):
        kinds = Counter()
        for mask in maximal(sets[k]):
            i = 128 * int(bool(mask >> 128))
            assert mask >> i << i == mask and mask.bit_length() <= i + 128
            S = mask >> i & NIBBLE
            if S.bit_count() > 1:
                for q in (214, 215):
                    for j in (0, 128):
                        # S is separated at both prices in either final half.
                        assert all((z >> j & S).bit_count() <= 1 for z in sets[q])
                if S & PAIR:
                    assert k == 221
                    if S & (1 << X):
                        assert S == ZERO_X
                        kinds["0,X"] += 1
                    else:
                        assert S & (1 << B) and S & (1 << A)
                        kinds["A,B"] += 1
                else:
                    kinds["ordinary"] += 1
            else:
                kinds["single"] += 1
        local[k] = dict(kinds)
    assert all(s.bit_count() <= 8 for s in masks(rows[219], TAU_219 - 1))
    assert all(s & (1 << X) == 0 or s.bit_count() == 8
               for s in masks(rows[221], TAU_221 - 1))
    return {"maximal_at_U_minus_1": local, "lifted_outcomes": len(record),
            "lifted_outcomes_sha256": digest(record),
            "thresholds": {"219": TAU_219, "221": TAU_221}}


def small_lower():
    cells = [(g, j, l) for g in (0, 1) for j in (1, 2) for l in (X, A, B)]
    tests = []
    for k, label in (
        (214, lambda g, j, l: l == B),
        (215, lambda g, j, l: l == A),
        (216, lambda g, j, l: l),
        (223, lambda g, j, l: g),
        (296, lambda g, j, l: j),
    ):
        outcomes = [label(*c) for c in cells]
        tests.append((k, [tuple(int(y != x) for y in outcomes) for x in sorted(set(outcomes))]))

    @lru_cache(None)
    def value(state):
        if sum(x > 0 for x in state) <= 1:
            return 0
        best = float("inf")
        for k, losses in tests:
            children = {tuple(max(x - a, 0) for x, a in zip(state, loss)) for loss in losses}
            if state not in children:
                best = min(best, k + max(map(value, children)))
        return best

    out = {}
    for f in range(4):
        state = tuple(f + int(l != X) for _, _, l in cells)
        out[f] = value(state)
        assert out[f] + 221 == forced_value(f, 221, L)
    return {"residual_after_221_AB": out, "states": value.cache_info().currsize}


def arithmetic():
    for f in range(1, 2 * 46009 + 1):
        d = discount(f)
        delta = ab_offset(f)
        assert f // 24 == (9 * f - 214 + 215) // 216
        assert (delta > -d) == (f < 109)
        if f <= 221:
            v = min(max(215 * t - 208 * f, 214 - f - t) for t in range(f + 1))
            assert v == 214 - 2 * f + f // 24
        T = max(1, 214 - f - delta, 1 - delta)
        assert T <= f and 215 * T <= 208 * f + delta
        assert max(214 - f - T, 1 - T) <= delta
        if not d:
            if f >= 2:
                t = max(1, (216 - f - delta) // 2)
                assert max(215 - f, 1) - 2 * t <= delta
                assert 215 + 214 * t <= 208 * f + delta
                assert 213 - f - 207 <= delta
            continue
        assert T == d + 1 and f >= 221 * d and delta == -d
        last = discount(f - 1)
        assert last >= d - 1
        if d <= 9:
            t = v = (d + 2) // 2
            assert 1 - 2 * t <= -d
        else:
            t, v = 112, 213 * (d - 9) + 1
            assert v + t + d <= f - (d - 1) // 208
        assert 215 + 216 * v + 214 * t <= 208 * f - d
        assert 214 * t - 215 * v - 431 <= -d
        assert v - 1 <= (213 * last + 1 if last else 0)
        assert f - (d - 1) // 208 >= 220 * d
        assert 208 * (f + 1 - 214) >= d + 214
    # Check either side of both exact closed thresholds, including rationals.
    for k, tau in ((219, TAU_219), (221, TAU_221)):
        assert forced_value(8, k, tau - Fraction(1, 10**9)) == forced_value(8, k, L)
        assert forced_value(8, k, tau) == forced_value(8, k, U - 1)
    return {"integers_checked": 2 * 46009, "first_equal_to_singleton":
            {"ordinary": 107, "AB": 109, "0X_joined_with_AB": 213}}


def replay(rows):
    rng = Random(122612)
    tally = Counter()
    calls = hits = 0
    tight_log = []

    @lru_cache(None)
    def true(q, h, tau):
        return support(rows[q], tau, 2 * rows[q][h])

    @lru_cache(None)
    def meet(q, h, i, tau):
        ans = support(rows[q], tau, rows[q][h] + rows[q][i])
        assert ans >> h & ans >> i & 1
        return ans

    @lru_cache(None)
    def options(q, tau):
        return sorted(masks(rows[q], tau))

    def run(f, k, tau, h, answer, kind, tight=False):
        nonlocal calls, hits
        count = Counter()
        cost = errors = 0

        def read(q):
            nonlocal calls, cost, errors
            if not count:
                assert q == k
            calls += 1
            count[q] += 1
            cost += q
            ans = answer(q, count[q], errors)
            errors += not (ans >> h & 1)
            assert errors <= f, (f, h, q, count)
            return ans

        assert identify_forced(f, k, tau, read) == h
        tally[kind] += 1
        limit = forced_value(f, k, tau)
        assert cost <= limit
        if tight:
            assert cost == limit and errors == f, (f, k, cost, limit, errors, count)
            hits += 1
            tight_log.append([f, k, tau, h, cost, sorted(count.items())])

    # All integer f in the range of visible surcharges. The final low reply
    # switches back to the true label after the f adversarial replies.
    for f in range(214):
        if f <= 107:
            for k, tau in ((219, TAU_219), (220, L)):
                def ordinary(q, i, errors):
                    if q == k:
                        return meet(q, 25, 28, tau)
                    return true(q, 28 if q == 214 and i <= f else 25, tau)
                run(f, k, tau, 25, ordinary, "ordinary_pair", True)

        def ab(q, i, errors):
            return true(q, 17 if q == 214 and i <= f else 24, L)
        run(f, 221, L, 24, ab, "AB", True)
        if f >= 2:
            def xzero(q, i, errors):
                if q == 221:
                    return meet(q, 16, 18, TAU_221)
                if q == 215:
                    return meet(q, 17, 18, TAU_221)
                return true(q, 16 if q == 214 and i <= f else 18, TAU_221)
            run(f, 221, TAU_221, 18, xzero, "0X", True)

    for f in (0, 8, 214, 221, 222, 223, 442, 443, 2212, 2213, 46009):
        d = discount(f)
        for k in (219, 220, 221):
            if k != 219 and f < 214:
                continue

            def delayed(q, i, errors):
                if q == 216:
                    cutoff = 213 * d + 1 if d else f or 1
                    return true(q, 18 if i + 1 <= cutoff else 24, L)
                if q == 215 and d:
                    return meet(q, 17, 18, L)
                if q == 215 and i < f:
                    return true(q, 24, L)
                if q == 214 and i <= 214 * d:
                    return true(q, 17, L)
                return true(q, 18, L)
            run(f, k, L, 18, delayed, "single", True)

    # Hit B in both halves, then test early and late departures, high votes,
    # and a possible opposite-half truth. The actual scalar is never split.
    for f in (2, 3, 8, 24, 108, 109, 213, 221, 222, 443, 1991, 2212, 2213, 2434):
        d = discount(f)
        t = max(1, (216 - f - ab_offset(f)) // 2) if not d else (
            (d + 2) // 2 if d <= 9 else 112)
        v = 0 if not d else (t if d <= 9 else 213 * (d - 9) + 1)
        for b in (17, 145):
            for off, after, high in ((0, 0, False), (214, 1, False), (214, t, False),
                                     (216, v, False), (0, 0, True), (214, 1, True)):
                def b_case(q, i, errors):
                    if q == 223 and high and errors < f:
                        return true(q, b ^ 64, U - 1)
                    if q == off and i == after and errors < f:
                        return 0
                    if q == 215:
                        return meet(q, b, b + 1, U - 1)
                    return true(q, b, U - 1)
                run(f, 221, U - 1, b, b_case, "B_timing")

            def other(q, i, errors):
                if q == 221 or q == 215 and i == 1 or q == 216 and i <= v:
                    return true(q, b, U - 1)
                return true(q, b ^ 128, U - 1)
            run(f, 221, U - 1, b ^ 128, other, "opposite_half")

        if not d:
            continue
        for special in (0, (d - 1) // 8, (d + 7) // 8):
            for high in (False, True):
                def xmode(q, i, errors):
                    if q == 221:
                        return meet(q, 16, 18, TAU_221)
                    if q == 215:
                        return meet(q, 17, 18, TAU_221)
                    if q == 223 and high and errors < f:
                        return true(q, 82, TAU_221)
                    if q == 216 and i <= special and errors < f:
                        return true(q, 24, TAU_221)
                    return true(q, 18, TAU_221)
                run(f, 221, TAU_221, 18, xmode, "0X_switches")
        for k, h in ((220, 25), (221, 24)):
            for stop in (1, d):
                def stop_early(q, i, errors):
                    return 0 if q == 215 and i == stop else true(q, h, U - 1)
                run(f, k, U - 1, h, stop_early, "early_contradiction")

    # Every realizable support, including empty and nonmaximal ones, for
    # four fixed chamber points. Subsequent masks are drawn from the same tau.
    for k in (219, 220, 221):
        for tau in (L, TAU_221, TAU_219, U - 1):
            for first in options(k, tau):
                for f in (2, 8, 222):
                    h = rng.choice([h for h in range(256) if not first or first >> h & 1])
                    ok = {q: [u for u in options(q, tau) if u >> h & 1]
                          for q in (214, 215, 216, 223, 296)}

                    def noisy(q, i, errors):
                        if q == k:
                            return first
                        choices = options(q, tau) if errors < f and rng.randrange(9) == 0 else ok[q]
                        return rng.choice(choices)
                    run(f, k, tau, h, noisy, "all_initial_supports")

    return {"histories": sum(tally.values()), "queries": calls, "tight": hits,
            "groups": dict(tally), "tight_sha256": digest(tight_log)}


def main():
    rows = reconstruct()
    report = {"generator_sha256": GEN_SHA, "center_sha256": CENTERS,
              "geometry": geometry(rows), "small_exact_game": small_lower(),
              "arithmetic": arithmetic(), "execution": replay(rows),
              "forced_at_L_and_U_minus_1":
              {f: {k: [forced_value(f, k, tau) for tau in (L, U - 1)]
                   for k in (219, 220, 221)}
               for f in (0, 1, 2, 3, 8, 23, 24, 107, 108, 109, 212, 213, 221, 222, 46009)}}
    print(json.dumps(report, indent=2, sort_keys=True))


if __name__ == "__main__":
    main()
