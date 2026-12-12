"""Asymptotic first-hit laws, computed without measured inputs, labels or timings."""
from decimal import Decimal as D, getcontext
from fractions import Fraction
from math import gcd, isqrt

from prefix import M, sanity

getcontext().prec = 60
RATIOS = [(a, b) for a in range(1, 6) for b in range(1, a + 1) if gcd(a, b) == 1]


def cofactor(a, b):
    d = 1 if a * b % 2 else 2
    return d, d * d * a * b


def primitives():
    out = {}
    for v in range(1, isqrt(M) + 1):
        for u in range(v, M // v + 1):
            d, m = cofactor(u, v)
            if gcd(u, v) == 1 and m <= M:
                out[(u, v)] = d, m
    return out


def bounds(a, b):
    return ((D(6 * b) / (5 * a)).sqrt(), (D(8 * b) / (5 * a)).sqrt())


def independent_constants(full):
    """Integrate sqrt(s) over the line segment in each prime rectangle."""
    result = {}
    for (u, v), (d, m) in full.items():
        mass = D(0)
        coef = (D(8 * u) / d).sqrt() * (1 if u == v else 2) / v
        for a, b in RATIOS:
            x, y = bounds(a, b)
            w, z = bounds(b, a)
            area = (y - x) * (z - w) / (2 if a == b else 1)
            assert a == b or y < w
            lo, hi = max(x, w * v / u), min(y, z * v / u)
            if hi > lo:
                integral = D(2) / 3 * (hi * hi.sqrt() - lo * lo.sqrt())
                mass += coef * integral / (len(RATIOS) * area)
        if mass:
            result[m] = result.get(m, D(0)) + mass
    return result


def structural_weights():
    weights = {}
    for a, b in RATIOS:
        d, m = cofactor(a, b)
        assert m not in weights
        weights[m] = (D(8) / d).sqrt() / (6 * len(RATIOS))
    assert len(weights) == 10
    return weights


def profile(order, weights):
    """Probability or leading coefficient of observing a hit by each rank."""
    best = {}
    total = D(0)
    curve = []
    for m in order:
        for root, weight in weights.items():
            h = isqrt(m // root)
            if m == root * h * h and h < best.get(root, M + 1):
                if root in best:
                    total -= weight / D(best[root]).sqrt()
                total += weight / D(h).sqrt()
                best[root] = h
        curve.append(total)
    assert abs(curve[-1] - sum(weights.values())) < D("1e-50")
    return curve


def check_support(keys):
    active = {m: {h: isqrt(m // h) for h in keys if isqrt(m // h) ** 2 * h == m}
              for m in range(1, M + 1) if m % 8 in (0, 1, 3, 5, 7)}
    for m, effects in active.items():
        if effects:
            top = max(effects)
            assert all(k in active[top] and active[top][k] <= h for k, h in effects.items())
    assert {m: effects for m, effects in active.items() if m in keys and len(effects) > 1} == {
        16: {1: 4, 16: 1}, 48: {3: 4, 48: 1}, 80: {5: 4, 80: 1}}


def fmt(x):
    return f"{x:.10f}"


def main():
    plans = sanity()
    full = primitives()
    static = set(plans["S"][0])
    assert {m for _, m in full.values()} == static
    for bound in (2, 3, 4, 5, 10, M):
        ratios = {r: m for r, (_, m) in full.items() if Fraction(*r) <= bound}
        print("ratio bound", bound, "ratios", len(ratios), "required", len(set(ratios.values())))
    structural = structural_weights()
    check_support(structural)
    independent = independent_constants(full)
    print("ratio, primitive, earliest eligible refinement at prefix end (0 = none)")
    for a, b in RATIOS:
        _, m = cofactor(a, b)
        h = [min((k for k in range(1, isqrt(M // m) + 1) if m * k * k in order[:limit]),
                 default=0) for order, limit in plans.values()]
        print(f"{a}/{b}", m, *h)
    print("order, prefix, structure P(prefix), P(full), mean trials, independent prefix, full, mean reduction")
    for tag, (order, budget) in plans.items():
        A, B = profile(order, structural), profile(order, independent)
        vals = (A[budget - 1], A[-1], D(625) - sum(A[:-1]),
                B[budget - 1], B[-1], sum(B[:-1]))
        print(tag, budget, *(fmt(v) for v in vals))
    # Sharp ideal lower bound with 1 fixed first. Not used in timing or routing.
    u, v = D(2).sqrt() / 30, D(1) / 30
    marginals = [u, v + u / 2, v + u / 2, u, v, v, v, v, u / 2, u / 2]
    assert abs(sum(marginals) - sum(structural.values())) < D("1e-50")
    ideal = D(625) - sum((624 - i) * benefit for i, benefit in enumerate(marginals))
    print("structure, rank lower bound with first multiplier 1", fmt(ideal))


if __name__ == "__main__":
    main()
