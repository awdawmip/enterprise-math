"""Exact exchange for the sharp mass cost per unit of missing H0."""
from fractions import Fraction as Q
from math import comb, gcd, lcm, prod
import json
import sys

if not __debug__:
    raise RuntimeError("Assertions required")


def shifted(row, d):
    return [sum(t*comb(i, j)*d**(i-j) for i, t in enumerate(row) if i >= j)
            for j in range(len(row))]


def polynomial(nodes):
    # Return integers representing d^m P(1/d), with common denominator scale.
    m = len(nodes)-1
    poly = [Q(0)]*(m+1)
    for i, d in enumerate(nodes):
        if (i-m) % 2:
            continue
        g = [Q((d-1)*d**m, prod(d-e for e in nodes if e != d))]
        for e in nodes:
            if e != d:
                g = [a-b*e for a, b in zip([0]+g, g+[0])]
        poly = [a+b for a, b in zip(poly, g)]
    scale = lcm(*(x.denominator for x in poly))
    row = [int(x*scale) for x in poly]
    other = [-x for x in row]
    other[-1] -= scale
    other.append(scale)
    assert row[-1] > 0 and other[-1] > 0
    return scale, row, other


def evaluate(row, d):
    y = 0
    for a in reversed(row):
        y = y*d+a
    return y


def separation(nodes, scale, row, other):
    m = len(nodes)-1
    stop = 4*nodes[-1]
    zero, hit = [], []
    first = 2
    while True:
        best = (0, 1, None, None)
        for d in range(first, stop+1):
            v = evaluate(row, d)
            upper = scale*d**m*(d-1)
            if v == 0:
                zero.append(d)
            if v == upper:
                hit.append(d)
            excess = max(-v, v-upper)
            if excess*best[1] > upper*best[0]:
                best = (excess, upper, d, v > upper)
        if best[0]:
            return best[2], best[3]
        if all(min(shifted(r, stop)) >= 0 for r in (row, other)):
            return None, {"tail_from": stop, "zero_contacts": zero, "upper_contacts": hit}
        first, stop = stop+1, 2*stop


def solve(m):
    assert isinstance(m, int) and m >= 1
    nodes = list(range(2, m+3))
    previous = None
    steps = 0
    while True:
        scale, row, other = polynomial(nodes)
        rate = Q((-1)**m*sum(row), scale)
        assert rate > 0 and (previous is None or rate < previous)
        assert prod(d-1 for d in nodes) <= rate
        d, result = separation(nodes, scale, row, other)
        if d is None:
            break
        assert d not in nodes
        index = sum(e < d for e in nodes)
        if ((m-index) % 2 == 0) != result:
            index -= 1
        assert 0 <= index <= m
        nodes[index] = d
        assert nodes == sorted(set(nodes))
        previous = rate
        steps += 1

    vals = [prod(Q(d*(e-1), e-d) for e in nodes if e != d) for d in nodes]
    assert all(sum(t/d**j for t, d in zip(vals, nodes)) == 1 for j in range(m+1))
    masses = [sum(max(0, s*t)*(d-1) for t, d in zip(vals, nodes)) for s in (1, -1)]
    assert masses[0]-masses[1] == (-1)**m*prod(d-1 for d in nodes)
    assert max(masses) == rate
    den = lcm(*(v.denominator for v in vals))
    ints = [int(v*den) for v in vals]
    assert gcd(*ints) == 1
    for i, x in enumerate(nodes):
        assert evaluate(row, x) == (0 if (i-m) % 2 else scale*x**m*(x-1))
    return {"m": m, "steps": steps, "nodes": nodes, "max_mass_per_gap": str(rate),
            "gap": den, "signed_integer_witness": ints, "masses": [int(a*den) for a in masses],
            "polynomial_scale": scale, "polynomial": row, **result}


if __name__ == "__main__":
    degrees = list(map(int, sys.argv[1:])) or list(range(1, 11))
    print(json.dumps([solve(m) for m in degrees], indent=2))
