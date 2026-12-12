"""Public aggregate inversion and finite capacity tests. No masked rows or archive."""
from itertools import combinations, combinations_with_replacement
from math import comb


def upto(n, k=4):
    return sum(comb(n, i) for i in range(k + 1))


def maximal(n, k=4):
    return comb(n, min(n, k))


def same(n):
    return (upto(2 * n) + upto(n, 2)) // 2


def shapes(left, largest, slots):
    if left == 0:
        yield ()
        return
    if not slots or slots * upto(largest) < left:
        return
    for x in range(largest + 1):
        if upto(x) <= left:
            for tail in shapes(left - upto(x), x, slots - 1):
                yield (x,) + tail


def flags(remain, shape):
    if not shape:
        if not remain:
            yield ()
        return
    for bit in (0, 1):
        rest = remain - bit * same(shape[0])
        if rest < 0:
            break
        for tail in flags(rest, shape[1:]):
            if tail and shape[0] == shape[1] and bit < tail[0]:
                continue
            yield (bit,) + tail


def first_charge(shape, bits):
    values = {sum(upto(x) * b for x, b in zip(shape, bits))}
    for a, b in combinations(shape, 2):
        values = {v + upto(n) for n in (a, b) for v in values}
    return values


def raw(shape, e=1):
    return e + sum(map(maximal, shape)) + sum(
        maximal(a + b) for a, b in combinations(shape, 2))


def recover(P, J, Q, N):
    # Every type pays at least 1. Pair count gives a much tighter type bound.
    type_cap = max(d for d in range(1, P + 1) if d * P - comb(d, 2) <= Q)
    largest = max(n for n in range(P + 1) if upto(n) <= P)
    cases = list(shapes(P, largest, type_cap))
    rows = []
    for shape in cases:
        budget = Q - P - sum(upto(a + b) for a, b in combinations(shape, 2))
        for empty_q in (0, 1):
            for bits in flags(budget - empty_q, shape):
                charges = first_charge(shape, bits)
                # Include also the alternative payment for the empty family.
                compatible = [empty_j for empty_j in range(empty_q + 1)
                              if J - Q + empty_q - empty_j in charges]
                rows.append(dict(types=shape, repeated=bits, empty_Q=empty_q,
                                 first_range=[min(charges), max(charges)],
                                 permitted_empty_J=compatible))
    matches = [x for x in rows if x["permitted_empty_J"]]
    assert len(matches) == 1
    keep = matches[0]
    assert (keep["types"], keep["repeated"], keep["empty_Q"],
            keep["permitted_empty_J"]) == ((8, 4), (1, 0), 1, [0])
    recovered = []
    m = 2
    while raw((8,) * m + (4,), 0) <= N:
        for empty_raw in (0, 1):
            if raw((8,) * m + (4,), empty_raw) == N:
                recovered.append(dict(m=m, empty_raw=empty_raw, first_AB=8))
        m += 1
    assert len(recovered) == 1 and recovered[0]["m"] == 3
    return dict(max_types=type_cap, max_optional=largest,
                shapes=len(cases), P_Q_matches=rows, final=recovered)


def orient_saved(h, delta, k=4):
    r = k - delta
    if r < 0:
        return 0
    return (comb(2 * h, r) - (0 if r % 2 else comb(h, r // 2))) // 2


def type_upper(caps):
    kinds = sorted(set(caps))
    ans = raw(kinds)
    for n in kinds:
        if caps.count(n) >= 2:
            r = min(2 * n, 4)
            ans += (comb(2 * n, r) + comb(n, r // 2)) // 2
    return ans


def four_bands():
    targets = (7157, 12937, 5882, 53377, 238481, 157793, 139497, 129842)
    ans = {str(n): [] for n in targets}
    bound = 0
    while maximal(bound + 1) <= max(targets):
        bound += 1
    for caps in combinations_with_replacement(range(bound + 1), 4):
        n = raw(caps)
        if n in targets:
            ans[str(n)].append([caps, type_upper(caps)])
    assert all(map(len, ans.values()))
    assert ans["12937"] == [[(8, 8, 8, 9), 3501]]
    compatible = [[h, delta] for h in range(9) for delta in range(5)
                  if orient_saved(h, delta) == 3501 - 3221]
    assert compatible == [[8, 1]]
    return dict(max_optional=bound, shapes=ans, overlap_12937=compatible)


def check(public):
    closest = public["closest_large_certificate"]
    P, J, Q, N = (closest[name] for name in
                  ("profiles_upper", "joins_upper", "terminal_upper", "raw"))
    assert P + J + Q == closest["total_upper"] == 5006
    return dict(S12=recover(P, J, Q, N), S11_four_bands=four_bands())
