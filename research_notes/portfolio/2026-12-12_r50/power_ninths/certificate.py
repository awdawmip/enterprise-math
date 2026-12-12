"""Exact certificate for the three residue intervals. Python 3.10+, no dependencies.

Coordinates in all affine forms (a,p,c) stand for a*n + p*q + c,
with e = 18*n + z and r = 3*q + rho. No assertions are needed.
"""
from collections import Counter
from itertools import combinations
from math import gcd
import json


EXTRA = (-1, 0, 0, 1, 1, 2, 3, 3, 3)
LAGS = (2, 1, 3, 1, 3, 2, 0, 2, 4)
FIRST = 8


def require(ok, payload):
    if not ok:
        raise ArithmeticError(payload)


def layout(e):
    """Left and reflected right distances, in residue order 0,1,2."""
    z = e % 18
    a, b = e // 2, e // 3
    left = (0, a + (1 - a) % 3 - 3 * (z == 0), b + (2 - b) % 3)
    right = (0, a + (2 - a) % 3 + 3 * (z in (3, 15)),
             b + (1 - b) % 3 + 3 * (z in (5, 14)))
    return left, right


def support(e):
    L, R = layout(e)
    mask = 0
    for j in range(3):
        width = 3 * e - R[j] - L[j]
        require(width >= 0 and width % 3 == 0 and L[j] % 3 == j, ("residue", e, j))
        mask |= (((1 << (width + 3)) - 1) // 7) << L[j]
    require(3 * e + 1 - mask.bit_count() == 5 * (e // 9) + EXTRA[e % 9],
            ("size", e))
    return mask


def matching(mask, r):
    """A run of length k contributes (k-1)-(k-2)+... = floor(k/2)."""
    total, sign = 0, 1
    while mask:
        mask &= mask >> r
        total += sign * mask.bit_count()
        sign = -sign
    return total


def direct_marks(e):
    L, R = layout(e)
    return [x for x in range(3 * e + 1) if L[x % 3] <= x <= 3 * e - R[x % 3]]


def explicit_matching(marks, r):
    used = set()
    S = set(marks)
    for x in marks:
        if x not in used and x + r in S and x + r not in used:
            used.add(x)
            used.add(x + r)
    return len(used) // 2


def parity(marks, r):
    by_fine = Counter(x % (2 * r) for x in marks)
    return sum(min(by_fine[i], by_fine[i + r]) for i in range(r))


def finite():
    cases = lags = 0
    baby = [(), (8,), (11,), (1, 14), (1, 17), (1, 19, 20), (1, 22, 23)]
    for e, removed in enumerate(baby, 2):
        marks = [x for x in range(3 * e + 1) if x not in removed]
        require(len(removed) >= 5 * e // 9 - 1, ("baby size", e))
        for r in range(1, 4 * e // 3 + 1):
            require(explicit_matching(marks, r) > e, ("baby", e, r))
            lags += 1
        cases += 1
    for e in range(9, 18 * FIRST):
        marks = direct_marks(e)
        mask = support(e)
        require(sum(1 << x for x in marks) == mask, ("mask", e))
        H = 4 * e // 3 + LAGS[e % 9]
        for r in range(1, H + 2):
            t = explicit_matching(marks, r)
            require((t > e) == (r <= H) and t == matching(mask, r), ("direct", e, r, t))
            if r > H:
                require(parity(marks, r) <= e, ("endpoint", e, r))
            lags += 1
        cases += 1
    return dict(cases=cases, lags_including_next=lags)


def core(z):
    # Distances at n=0 serve as intercepts, also for z too small for a layout.
    L, R = layout(z)
    e = 18 * FIRST + z
    X, Y = layout(e)
    for j, k in enumerate((0, 9, 6)):
        require(X[j] == L[j] + k * FIRST and Y[j] == R[j] + k * FIRST,
                ("intercept", z, j))
    p, w = X[1] - 2, Y[1] - 2
    margins = (p - e // 9 - X[2], w - Y[2], e - 1 - p - w)
    require(min(margins) >= 0, ("core", z, margins))
    support(e)
    return margins


def pieces(z, rho):
    L, R = layout(z)
    low = tuple(zip((0, 9, 6), L))
    high = tuple(zip((54, 45, 48), (3 * z - d for d in R)))

    def line(j, i, ends):
        t = j + i * rho
        a, c = ends[t % 3]
        require(a % 3 == (c - t) % 3 == 0, ("integrality", z, rho, j, i))
        return a // 3, -i, (c - t) // 3

    walls = set()
    terms = []
    for m in range(2, 28):
        for j in range(3):
            # Only the first and last occurrence of a residue can constrain a run.
            left = [line(j, i, low) for i in range(min(3, m))]
            right = [line(j, i, high) for i in range(max(0, m - 3), m)]
            for batch in (left, right):
                for (a, p, c), (d, t, g) in combinations(batch, 2):
                    walls.add((a - d, p - t, c - g))
            widths = [(a - d, p - t, c - g + 1)
                      for a, p, c in right for d, t, g in left]
            walls.update(widths)
            terms.append((1 if m % 2 == 0 else -1, widths))
    # n >= FIRST, d+1 <= r <= H0, and a separate equality r = H0+1.
    H0 = 4 * z // 3 + LAGS[z % 9]
    domain = [(1, 0, -FIRST), (-2, 3, rho - z // 9 - 1), (24, -3, H0 - rho)]
    walls.update(domain)
    return terms, walls, domain, H0


def rays(walls):
    roots = set()
    for a, p, c in walls:
        if p:
            g = gcd(a, p, c)
            sign = -1 if p > 0 else 1
            roots.add((sign * a // g, sign * c // g, abs(p) // g))
    # For a root q=(a*n+c)/p generate both nearest integers, for every n mod p.
    result = set()
    for a, c, p in roots:
        for k in range(p):
            y = a * k + c
            for v in {y // p, -((-y) // p)}:
                result.add((p, k, a, v))
    return sorted(result)


def restrict(ray, domain):
    # n=p*u+k, q=a*u+v. Return the inclusive range of nonnegative integral u.
    p, k, a, v = ray
    lo, hi = 0, None
    for x, y, z in domain:
        A, B = x * p + y * a, x * k + y * v + z
        if A == 0:
            if B < 0:
                return None
        elif A > 0:
            lo = max(lo, -(B // A))
        else:
            q = B // (-A)
            hi = q if hi is None else min(hi, q)
    return None if hi is not None and lo > hi else (lo, hi)


def value(terms, n, q, slope=False):
    return sum(sign * max(0, min(x * n + y * q + (0 if slope else c)
                                 for x, y, c in widths))
               for sign, widths in terms)


def prove(z, rho, counts):
    terms, walls, domain, H0 = pieces(z, rho)
    targets = set()
    slopes = {}
    work = [(ray, False) for ray in rays(walls)]
    if (H0 + 1) % 3 == rho:
        work.append(((1, 0, 8, (H0 + 1) // 3), True))
    for ray, beyond in work:
        bounds = restrict(ray, domain[:1] if beyond else domain)
        if bounds is None:
            continue
        counts["feasible_rays"] += 1
        lo, hi = bounds
        p, k, a, v = ray
        # Past top, every comparison governing the run counts has its final sign,
        # allowing equality at top. Hence the formula is affine from top onward.
        top = lo
        for x, y, c in walls:
            A = x * p + y * a
            if A:
                top = max(top, -((x * k + y * v + c) // A))
        end = top if hi is None else min(top, hi)
        for u in range(lo, end + 1):
            targets.add((p * u + k, a * u + v, beyond))
        if hi is not None:
            # On a bounded affine tail also test its final integer.
            targets.add((p * hi + k, a * hi + v, beyond))
        else:
            counts["infinite_rays"] += 1
            if (p, a) not in slopes:
                slopes[p, a] = value(terms, p, a, slope=True) - 18 * p
            growth = slopes[p, a]
            require(growth <= 0 if beyond else growth >= 0,
                    ("slope", z, rho, ray, growth))
            if beyond:
                counts["next_lag_rays"] += 1
    counts["distinct_points_within_cases"] += len(targets)
    masks = {}
    for n, q, beyond in sorted(targets):
        e, r = 18 * n + z, 3 * q + rho
        if n not in masks:
            masks[n] = support(e)
        t = matching(masks[n], r)
        require((t <= e) == beyond, ("point", e, r, beyond, t))
        counts["max_e_tested"] = max(counts["max_e_tested"], e)
        if n == FIRST or beyond:
            require(t == value(terms, n, q), ("run formula", e, r, t))
            counts["term_crosschecks"] += 1


def main():
    totals = Counter()
    margins = []
    for z in range(18):
        margins.append(core(z))
        for rho in range(3):
            prove(z, rho, totals)
            totals["residue_cases"] += 1
    print(json.dumps(dict(finite=finite(), symbolic=totals,
                          minimum_core_margins=[min(c) for c in zip(*margins)]),
                     indent=2, sort_keys=True))


if __name__ == "__main__":
    main()
