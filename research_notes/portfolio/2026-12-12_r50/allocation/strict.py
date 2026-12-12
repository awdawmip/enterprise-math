"""One-fold scalar-envelope path for separable, nonconstant metadata prices."""
from collections import Counter
from math import comb, lcm

from fibers import observer
from stage import build, cycles


def alpha(b):
    return (7, 1, 4, 6)[b]


def beta(j):
    return (5 * j + 3) % 11


def price(b, j):
    return alpha(b) + beta(j)


def prepare(plan, sym, paid):
    # Hidden tables and aggregated column prices. No pair of masks is tried.
    tables, rotations = {}, {}
    cheap = sorted(range(3), key=alpha)
    for family in ("", "A", "B", plan.cross, "AA"):
        left = iter(cheap)
        bands = tuple(next(left) if t == "A" else 3 for t in family)
        hide = [(b, j) for t, b in zip(family, bands)
                for j in range(plan.visible(t), plan.visible(t) + plan.hidden(t))]
        paid["hidden_price_inputs"] += len(hide)
        tables[family] = bands, sorted(hide, key=lambda e: (price(*e), e))
    for ij, p in sym.items():
        d = lcm(*cycles(p))
        cols = [tuple(range(plan.a))]
        for _ in range(1, d):
            cols.append(tuple(p[u] for u in cols[-1]))
        rotations[ij] = cols
        paid["column_index_entries"] += d * plan.a
    return tables, rotations


def evaluate(plan, sym):
    mass = {}
    proof, seen, terms = build(plan, sym, multiplicity=mass)
    if terms is None:
        return proof, seen, None
    paid = Counter(seen)
    tables, rotations = prepare(plan, sym, paid)
    result = {}
    for terminal in terms:
        family, masks = terminal
        bands, pool = tables[family]
        sizes = tuple(x.bit_count() for x in masks)
        gap = plan.quota(family) - sum(sizes)
        weights = [gap] if plan.full else range(gap + 1)
        hidden_count = sum(comb(len(pool), r) for r in weights)
        fill = pool[:gap] if plan.full else []
        actual_choices = 3 if "A" in family else 1
        count = mass.get(terminal, 1) * actual_choices * hidden_count
        # The same unordered physical pair supplies the hidden pool in either
        # orientation. The larger visible assignment uses the cheaper band.
        if family == "AA" and sizes[0] < sizes[1]:
            bands = bands[::-1]
        active = [(b, j) for b, t, x in zip(bands, family, masks)
                  for j in range(plan.visible(t)) if (x >> j) & 1]
        paid["visible_bit_scans"] += sum(plan.visible(t) for t in family)
        if family == "AA" and sizes in rotations:
            weights_by_source = Counter(j for _, j in active)
            cols = rotations[sizes]
            best = min(cols, key=lambda row: sum(n * beta(row[j])
                       for j, n in weights_by_source.items()))
            paid["source_price_terms"] += len(cols) * len(weights_by_source)
            active = [(b, best[j]) for b, j in active]
        chosen = tuple(sorted(active + fill))
        fee = sum(price(*e) for e in chosen)
        paid["witness_keys"] += len(chosen)
        # One evaluation at the chosen orbit representative, no second fold.
        effect = observer(plan, family, masks, sym)
        paid["joint_evaluations"] += 1
        if family == "AA":
            bands = tuple(sorted(bands))
        result[terminal] = count, fee, effect, (bands, chosen)
    assert paid["joint_evaluations"] == proof["Q"]
    return proof, dict(paid), result


def audit(plan, sym, quotient):
    # Entire fine oracle is external to evaluate(), for verification only.
    proof, seen, result = evaluate(plan, sym)
    if result is None:
        assert proof["total"] > 4096 and seen == {"fallback": 1}
        return dict(fallback=True)
    import fibers
    from collections import defaultdict
    lookup = {}
    for terminal in result:
        family, masks = terminal
        for pair in fibers.orientations(family, masks, sym):
            assert (family, pair) not in lookup
            lookup[family, pair] = terminal
    labeled, effects, fees = {}, {}, {}
    groups = defaultdict(list)
    for x in fibers.fine_domain(plan):
        projected = fibers.project(plan, x)
        t = lookup[projected]
        labeled[x] = t
        effects[x] = observer(plan, *projected, sym)
        fees[x] = sum(price(*e) for e in x[1])
        groups[t].append(x)
    assert quotient.descends_through(labeled, labeled, effects)
    assert result.keys() == groups.keys()
    for t, (m, c, e, w) in result.items():
        assert len(groups[t]) == m and w in groups[t]
        assert fees[w] == c == min(fees[x] for x in groups[t])
        assert effects[w] == e
    best = min((c + sum(e), w) for _, c, e, w in result.values())
    assert best[0] == min(fees[x] + sum(effects[x]) for x in fees)
    return dict(measured=seen, best=best, raw=len(labeled), variable=sum(
        len({fees[x] for x in group}) > 1 for group in groups.values()))
