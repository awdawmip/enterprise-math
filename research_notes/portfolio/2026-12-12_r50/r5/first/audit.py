"""Reconstruct R5 and check the forced first-action claims. Python 3.10+."""
from collections import Counter
from functools import lru_cache
import json
from random import Random

from forced import bounds, cost, first_choices, identify_first
from check import FIVE, L, U, digest, masks, maximal, reconstruct, support


def support_audit(rows):
    full = {k: masks(row, U - 1) for k, row in rows.items()}
    five = {k: maximal(masks([row[h] for h in FIVE], L)) for k, row in rows.items()}
    for k in range(216, 315):
        ref = (216 if k <= 221 else 223 if 223 <= k <= 290 else
               296 if 296 <= k <= 312 else None)
        if ref is None:
            assert five[k] == (31,)
        else:
            assert all(any((a | b) == b for b in five[k]) for a in five[ref])
            if k not in (219, 220, 221):
                assert all(any((a | b) == b for b in full[ref]) for a in full[k])
                # Only 216 may have a two-code overlap. At 223 or 296
                # each nonempty support is exactly one known high class.
                if ref != 216:
                    assert full[k] == full[ref]

    actions = {}
    for k, sets in five.items():
        actions[sets] = min(k, actions.get(sets, k))

    def children(caps, sets):
        return {tuple(a if (hit >> i) & 1 else max(0, a - 1)
                      for i, a in enumerate(caps)) for hit in sets}

    @lru_cache(None)
    def value(caps):
        if sum(c > 0 for c in caps) < 2:
            return 0
        best = float("inf")
        for sets, k in actions.items():
            nxt = children(caps, sets)
            if caps not in nxt:
                best = min(best, k + max(value(c) for c in nxt))
        return best

    forced_values = {}
    for f in range(9):
        state = (f + 1,) * 5
        forced_values[f] = {}
        for k, sets in five.items():
            v = k + max(value(c) for c in children(state, sets))
            lo, hi = bounds(f, k)
            assert v == lo <= hi
            forced_values[f][k] = v
    return full, {"f0_to_f8_five_label_forced": 9 * len(rows),
                  "f8_values_sha256": digest(list(forced_values[8].values())),
                  "states": value.cache_info().currsize,
                  "five_label_mask_sha256": digest(five)}


def verify_arithmetic():
    assert 216 * 212 * 214 + 214 == 213 * 46009 - 215
    count = Counter()
    # Two periods include the low-f exceptions and all higher residues.
    for f in range(2 * 46009):
        exact_choices = [k for k in (214, 215, 216, 223, 296) if bounds(f, k)[0] == cost(f)]
        assert exact_choices == first_choices(f)
        if f >= 46009:
            count[tuple(exact_choices)] += 1
        for a in (True, False):
            d = 1 + (208 * f + 215) // 46009 if a else max(0, (208 * f - 215) // 46009)
            if d <= int(a):
                continue
            w = 213 * (d - 1) if a else 213 * d + 1
            assert w >= 2 * (d + (d + 7) // 8 - 1)
            assert 216 * w + d + 215 * int(not a) <= 208 * f + 216
            assert f + 1 - (d + 215 * int(not a) - 1) // 208 >= w + d
            assert 213 * d - 214 * int(a) <= w - 1
    return {str(k): v for k, v in count.items()}


def replay(rows, full):
    calls = histories = hits = 0
    rng = Random(13375)
    raw = {k: sorted(sets) for k, sets in full.items()}

    def run(f, k, h, respond, tight=False):
        nonlocal calls, histories, hits
        expense = errors = 0
        bucket = Counter()

        def read(q):
            nonlocal calls, expense, errors
            if not bucket:
                assert k == q
            calls += 1
            bucket[q] += 1
            expense += q
            mask = respond(q, bucket[q], errors)
            errors += not ((mask >> h) & 1)
            assert errors <= f
            return mask

        assert identify_first(f, k, read) == h
        histories += 1
        assert expense <= bounds(f, k)[1]
        if tight:
            assert (expense, errors) == (bounds(f, k)[0], f), (f, k, expense, errors)
            hits += 1

    def meet(k, a, b):
        y = max(2 * rows[k][a], 2 * rows[k][b]) - L
        s = support(rows[k], L, y)
        assert (s >> a) & (s >> b) & 1
        return s

    ax, xb = meet(214, 18, 24), meet(215, 18, 17)

    @lru_cache(None)
    def truth(k, h):
        return support(rows[k], L, 2 * rows[k][h])

    for f in (0, 1, 8, 212, 213, 214, 220, 221, 222, 223, 441, 442, 443, 444, 2212, 46009):
        for k in (214, 215):
            def adversary(q, pos, errors):
                if q >= 223:
                    return truth(q, 18)
                if k == 214:
                    if q == 214 and pos == 1:
                        return ax
                    d = 1 + (208 * f + 215) // 46009
                    if d == 1:
                        if q == 216 and pos == 1:
                            return truth(q, 24)
                        if q == 215 and pos > 1 and errors < f:
                            return truth(q, 24)
                        return xb if q == 215 else truth(q, 18)
                    w = 213 * (d - 1)
                else:
                    d = max(0, (208 * f - 215) // 46009)
                    if d == 0:
                        if q == 215 and pos == 1:
                            return xb
                        if f > 213:
                            if q == 216 and pos in (1, f + 1):
                                return truth(q, 24)
                            if q == 215 and errors < f:
                                return truth(q, 24)
                        if q == 214 and errors < f:
                            return truth(q, 17)
                        return truth(q, 18)
                    w = 213 * d + 1
                if q == 216:
                    return truth(q, 18 if pos <= w else 24)
                if q == 215:
                    return xb
                return truth(q, 17 if errors < f else 18)

            run(f, k, 18, adversary, tight=True)
            for h in (18, 24, 129):
                for high in (223, 296):
                    def delayed(q, pos, errors):
                        if q == high and errors < f:
                            return truth(q, h ^ (64 if high == 223 else 16))
                        return truth(q, h)
                    run(f, k, h, delayed)
    for k in range(214, 315):
        for f in (0, 8, 221, 222, 443):
            h = rng.randrange(256)
            ok = {q: [s for s in raw[q] if (s >> h) & 1]
                  for q in (k, 214, 215, 216, 223, 296)}
            run(f, k, h, lambda q, pos, errors:
                rng.choice(raw[q] if errors < f and rng.randrange(10) == 0 else ok[q]))
    return {"queries": calls, "histories": histories, "tight_214_215": hits}


def main():
    rows = reconstruct()
    full, checks = support_audit(rows)
    print(json.dumps({
        "forced": checks,
        "first_sets_per_period_after_213": verify_arithmetic(),
        "execution": replay(rows, full),
        "examples": {f: {"optimal": first_choices(f), "forced_214": bounds(f, 214)[0],
                         "forced_215": bounds(f, 215)[0]}
                     for f in (0, 8, 212, 213, 221, 222, 223, 442, 443, 46009)},
    }, sort_keys=True, indent=2))


if __name__ == "__main__":
    main()
