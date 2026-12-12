"""Check the final bookkeeping with all unassigned blocks relaxed to sizes 2..4."""
from collections import Counter
from itertools import permutations, product
import json


def splits():
    for d0, d1, c0, c1 in product((1, 2), (1, 2), (0, 1), (1, 2)):
        if d0 + d1 + c0 + c1 > 4:
            continue
        # t0 already occupies E00. Group the other T-minus vertices by H block.
        other = ["w"] * (d0 - 1) + ["t"] * d1 + ["c"] * (c0 + c1)
        for slots in permutations(("E10", "B00", "B10"), len(other)):
            for a9, a13 in product((0, 1), repeat=2):
                core = {
                    "D00": d0 + 1, "D01": d1 + a9,
                    "B00": 1 + c0 + int("B00" in slots), "B01": c1 + a13,
                }
                if min(core.values()) < 2:
                    continue
                for sizes in product((2, 3, 4), repeat=4):
                    blocks = dict(core, **dict(zip(("E10", "B10", "D10", "N10"), sizes)))
                    extras = sum(n - 2 for n in blocks.values())
                    if extras <= 3:
                        # The other eight blocks consume any leftover positions.
                        yield (d0, d1, c0, c1), other, slots, blocks, a13


def reason(indices, other, slots, b, a13):
    d0, d1, c0, c1 = indices
    if not a13 and b["B01"] == 2:
        return "B01_two_H"
    if any(g not in slots and b[g] == 2 for g in ("E10", "B10")):
        return "other_two_H"
    if any(x == "c" and b[g] == 2 for x, g in zip(other, slots)):
        return "overlap_source"
    forced = b["B01"] == 2 and (d0 == 1 or b[slots[other.index("w")]] == 2)
    if forced and max(b["D10"], b["N10"]) == 2:
        return "source_forced"
    binary_t = sum(x == "t" and b[g] == 2 for x, g in zip(other, slots))
    if binary_t:
        if max(b["D10"], b["N10"]) == 2:
            return "D01_common_probe"
        if forced and min(b["D10"], b["N10"]) == 2:
            return "D01_both_large"
    if d1 == 2 and b["D01"] == 2 and binary_t == 2:
        return "D01_two_ancestors"
    raise ValueError((indices, other, slots, b, a13))


if __name__ == "__main__":
    totals = Counter()
    by_type = Counter()
    for case in splits():
        totals[reason(*case)] += 1
        by_type[str(case[0])] += 1
    if len(by_type) != 5:
        raise ValueError("missing coarse type")
    print(json.dumps(dict(types=by_type, exclusions=totals, total=sum(totals.values())),
                     indent=2, sort_keys=True))
