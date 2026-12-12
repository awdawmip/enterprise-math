"""Exact cardinality of the union of terminal masks after global band symmetry."""
from dataclasses import dataclass
from itertools import combinations
from math import comb


@dataclass(frozen=True, order=True)
class Band:
    free: int
    active: int
    hidden: int = 0


def regions(bands, k, full):
    for n in (1, 2):
        for family in combinations(bands, n):
            optional = sum(t.active.bit_count() for t in family)
            hidden = sum(t.hidden for t in family)
            c = min(k, optional + hidden)
            low = max(0, c - hidden) if full else 0
            free = sum(t.free.bit_count() for t in family)
            span = (free + low, free + min(c, optional))
            yield family, span
            if n == 2:
                yield family[::-1], span


def atom_size(rectangles, diagonal):
    n = len(rectangles[0][0])
    slots = 1 if diagonal else n
    low = max(span[0] for _, span in rectangles)
    high = min(span[1] for _, span in rectangles)
    lower, upper = [0] * slots, [-1] * slots
    for family, _ in rectangles:
        for i, b in enumerate(family):
            p = 0 if diagonal else i
            lower[p] |= b.free
            upper[p] &= b.free | b.active
    if any(l & ~u for l, u in zip(lower, upper)):
        return 0
    forced = sum(x.bit_count() for x in lower)
    variable = sum((x ^ y).bit_count() for x, y in zip(lower, upper))
    step = 2 if diagonal else 1
    return sum(comb(variable, r // step - forced) for r in range(low, high + 1)
               if not r % step and r // step >= forced)


def union_size(regs, diagonal):
    return sum((1 if i % 2 else -1) * atom_size(group, diagonal)
               for i in range(1, len(regs) + 1)
               for group in combinations(regs, i))


def count(bands, k, full):
    assert all(min(t.free, t.active, t.hidden) >= 0 and
               t.free & t.active == 0 for t in bands)
    regs = sorted(set(regions(bands, k, full)))
    one, two = ([s for s in regs if len(s[0]) == n] for n in (1, 2))
    s, t = union_size(one, False), union_size(two, False)
    d = union_size(two, True)
    assert (t + d) % 2 == 0
    return dict(single=s, ordered=t, diagonal=d, total=1 + s + (t + d) // 2,
                intersections=2 ** len(one) - 1 + 2 * (2 ** len(two) - 1))


def enumerate_cases(bands, k, full):
    # Unprojected labeled domain, including hidden positions.
    signed, count_raw = set(), 0
    for n in (0, 1, 2):
        for family in combinations(bands, n):
            options = []
            for i, t in enumerate(family):
                options.extend((i, 1 << b) for b in range(t.active.bit_length())
                               if (t.active >> b) & 1)
                options.extend((i, 0) for _ in range(t.hidden))
            quota = min(k, len(options))
            for h in ([quota] if full else range(quota + 1)):
                for take in combinations(options, h):
                    count_raw += 1
                    z = [b.free for b in family]
                    for i, bit in take:
                        z[i] |= bit
                    signed.add(tuple(sorted(z)))
    return count_raw, len(signed)


def run(public):
    rows = {}
    for step, raw, actual in public["per_budget_per_run"]["195000"][
            "rescued_actual_packets"]:
        b = {13: 9, 19: 4, 24: 0}[step]
        whole = (1 << max(8, b)) - 1
        bands = [Band(whole ^ 255, 255)] * 3 + [Band(whole ^ ((1 << b) - 1),
                                                      (1 << b) - 1)]
        proof = count(bands, 4, True)
        assert proof["total"] == actual
        assert enumerate_cases(bands, 4, True) == (raw, actual)
        rows[str(step)] = dict(maximal=proof, at_most=count(bands, 4, False))
    # A shifted free bit which is not readable in the other band.
    separate = [Band(512, 255)] * 3 + [Band(0, 511)]
    rows["control_13"] = count(separate, 4, True)
    assert enumerate_cases(separate, 4, True) == (12937, 3501)
    assert rows["control_13"]["total"] == 3501
    # Every three-band selection from the nine free/active patterns on two
    # positions, including overlaps across families and projected hidden keys.
    choices = [Band(f, a, (f + a) % 3) for f in range(4) for a in range(4)
               if not (f & a)]
    from itertools import combinations_with_replacement
    cases = labels = 0
    for triple in combinations_with_replacement(choices, 3):
        for k in range(5):
            for full in (False, True):
                raw, q = enumerate_cases(triple, k, full)
                assert count(triple, k, full)["total"] == q
                labels += raw
                cases += 1
    return dict(reconstructed=rows, small_domains=cases, small_raw=labels)
