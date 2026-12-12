"""Independent labeled metadata oracle and projected extension verification."""
from collections import defaultdict
from itertools import combinations
from math import comb

from stage import build, permute


def cells(family):
    if family == "":
        return [()]
    if family == "A":
        return [(a,) for a in range(3)]
    if family == "B":
        return [(3,)]
    if family == "AA":
        return list(combinations(range(3), 2))
    return [(a, 3) if family == "AB" else (3, a) for a in range(3)]


def observer(plan, family, masks, sym):
    # Synthetic E1, E2. A split may identify some names, never their pairing.
    w = {j: 9 + 3 * j for j in range(max(plan.a, plan.b))}
    if family == "AA":
        split = tuple(sorted(m.bit_count() for m in masks))
        sigma = sym.get(split, ())
        for i in range(len(sigma)):
            t = i
            while True:
                w[i] = min(w[i], 9 + 3 * t)
                t = sigma[t]
                if t == i:
                    break
    total = sum(w[j] for m in masks for j in w if m & (1 << j))
    same = (masks[0] & masks[1]).bit_count() if len(masks) == 2 else 0
    return 1000 - 2 * total - 7 * same, total + 3 * same


def fee(b, j):
    return (13 * b + 5 * j + 2 * b * j + 7) % 19


def fine_domain(plan):
    # No profile, orbit or signature calculation.
    for size in range(3):
        for bands in combinations(range(4), size):
            if 3 in bands and size == 2 and plan.b <= plan.a:
                bands = bands[::-1]
            keys = []
            for b in bands:
                total = (plan.b + plan.hidden_b if b == 3 else
                         plan.a + plan.hidden_a)
                keys.extend((b, j) for j in range(total))
            cap = min(plan.k, len(keys))
            amounts = [cap] if plan.full else range(cap + 1)
            for r in amounts:
                for take in combinations(keys, r):
                    yield bands, tuple(sorted(take))


def project(plan, fine):
    bands, take = fine
    family = "".join("B" if b == 3 else "A" for b in bands)
    return family, tuple(sum(1 << j for band, j in take if b == band and
                             j < (plan.b if b == 3 else plan.a)) for b in bands)


def orientations(family, masks, sym):
    if family != "AA":
        return {masks}
    split = tuple(sorted(m.bit_count() for m in masks))
    sigma = sym.get(split)
    group = set()
    pair = masks
    while pair not in group:
        group.add(pair)
        if not sigma:
            break
        pair = tuple(permute(x, sigma) for x in pair)
    return group | {pair[::-1] for pair in group}


def lift(plan, terminal, sym):
    # Analytic hidden count. Reconstruct one cheapest representative only.
    family, masks = terminal
    omitted = sum(plan.hidden(t) for t in family)
    gap = plan.quota(family) - sum(x.bit_count() for x in masks)
    hidden_weights = [gap] if plan.full else range(gap + 1)
    mult = sum(comb(omitted, r) for r in hidden_weights)
    assert mult > 0
    choices = orientations(family, masks, sym)
    best = None
    for bands in cells(family):
        hidden = [(b, j) for b, t in zip(bands, family)
                  for j in range(plan.visible(t), plan.visible(t) + plan.hidden(t))]
        hidden.sort(key=lambda key: (fee(*key), key))
        fill = hidden[:gap] if plan.full else []
        for pair in choices:
            visible = [(b, j) for b, t, x in zip(bands, family, pair)
                       for j in range(plan.visible(t)) if x >> j & 1]
            chosen = tuple(sorted(visible + fill))
            value = sum(fee(*key) for key in chosen)
            record = (value, (bands, chosen))
            if best is None or record < best:
                best = record
    labels = len(choices) * len(cells(family))
    return labels * mult, best, labels


def compare(plan, sym, quotient):
    proof, account, terms = build(plan, sym)
    if terms is None:
        assert proof["total"] > 4096 and account == {"fallback": 1}
        return dict(certificate=proof, charged=account, tested=False)
    classes = {}
    summaries = {}
    rows = 0
    for terminal in terms:
        family, masks = terminal
        for pair in orientations(family, masks, sym):
            assert (family, pair) not in classes
            classes[family, pair] = terminal
        mult, best, labels = lift(plan, terminal, sym)
        rows += labels
        summaries[terminal] = mult, best, observer(plan, family, masks, sym)
    mapping, effects, fees, fibers = {}, {}, {}, defaultdict(list)
    for fine in fine_domain(plan):
        p = project(plan, fine)
        q = classes[p]
        effect = observer(plan, *p, sym)
        cost = sum(fee(*key) for key in fine[1])
        mapping[fine] = q
        effects[fine] = effect
        fees[fine] = cost
        fibers[q].append(fine)
    assert fibers.keys() == summaries.keys()
    assert quotient.descends_through(mapping, mapping, effects)
    assert quotient.fiber_constancy_witness(mapping, mapping, effects) is None
    varying = quotient.fiber_constancy_witness(mapping, mapping, fees)
    asymmetric = 0
    for terminal, (mult, (cost, witness), effect) in summaries.items():
        group = fibers[terminal]
        assert len(group) == mult and witness in group
        assert min(fees[x] for x in group) == cost == fees[witness]
        assert effects[witness] == effect
        asymmetric += len({fees[x] for x in group}) > 1
    assert bool(varying) == bool(asymmetric)
    best = min((sum(e) + c, w) for _, (c, w), e in summaries.values())
    assert best[0] == min(sum(effects[x]) + fees[x] for x in effects)
    assert best[0] == sum(effects[best[1]]) + fees[best[1]]
    return dict(certificate=proof, charged=account, tested=True, raw=len(effects),
                externally_checked_fibers=len(fibers), unequal_fee_fibers=asymmetric,
                label_orientations_in_fee_audit=rows, best=best)


def boundary(plan, sym, quotient):
    # Negative controls use the same joint effect as the all-visible example.
    counter = []
    for j in range(plan.a):
        fine = [((0,), ()), ((0,), ((0, j),))]
        coarse = {x: "A" for x in fine}
        observed = {x: observer(plan, *project(plan, x), sym) for x in fine}
        assert not quotient.descends_through(fine, coarse, observed)
        assert quotient.fiber_constancy_witness(fine, coarse, observed)
        counter.append([j, observed[fine[0]], observed[fine[1]]])
    pairs = ((1, 5), (2, 5))  # {0} or {1} against {0,2}
    observed = {p: observer(plan, "AA", p, sym) for p in pairs}
    local = {p: "separate source swaps" for p in pairs}
    assert quotient.fiber_constancy_witness(pairs, local, observed)
    assert not quotient.descends_through(pairs, local, observed)
    # One shared key, two candidates. Separate optima are incompatible.
    options = [(), (0,), (1,)]
    joint = [(int(0 not in x), int(1 not in x)) for x in options]
    assert min(x for x, _ in joint) + min(y for _, y in joint) == 0
    assert min(map(sum, joint)) == 1
    return dict(deletion_fails=counter, separate_swaps=list(observed.values()),
                two_candidates=joint, maximal_vs_at_most_cost=[1, 0])
