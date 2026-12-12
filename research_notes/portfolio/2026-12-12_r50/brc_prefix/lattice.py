"""Exact interval verification of the compact case of the lattice lemma.

Uses rational arithmetic and outward rounding of square roots only.
"""
from collections import Counter
from fractions import Fraction as Q
from math import isqrt

SCALE = 1 << 24


def sqrt_up(x):
    p, q = x.numerator, x.denominator
    n = isqrt((p * SCALE * SCALE) // q)
    if n * n * q < p * SCALE * SCALE:
        n += 1
    assert n * n * q >= p * SCALE * SCALE
    return Q(n, SCALE)


def project(l, h, t, u, vertical):
    """Enclose rows over lambda in [l,h] and tau in [t,u]."""
    pieces = []

    def add(j, a, b):
        left, right = max(Q(-1), a), min(Q(1), b)
        if left <= right:
            pieces.append((right - left) / (1 if j % 2 else 2))

    for j in range(1, int(h * (1 + u)) + 1):
        c, C = j / h, j / l
        if vertical:
            low = (t - sqrt_up(t*t + 4*C)) / 2
            high = (u + sqrt_up(u*u + 4*C)) / 2
            if c > 1:
                if u == 0:
                    continue
                high = min(high, (1 - c) / u)
            elif t:
                high = min(high, (1 - c) / t)
            add(j, low, high)
            if u*u >= 4*c:
                r = sqrt_up(u*u - 4*c)
                add(j, (-u - r) / 2, (-u + r) / 2)
        else:
            # Use z=|x|. Solve (c + v*z)^2 <= z for 0 <= z <= 1.
            for v in (t, -u):
                if 4*v*c > 1:
                    continue
                if not v:
                    add(j, c*c, Q(1))
                else:
                    r = sqrt_up(1 - 4*v*c)
                    add(j, max(Q(0), (1-2*v*c-r)/(2*v*v)), (1-2*v*c+r)/(2*v*v))
    return pieces


def certify(l, h, t, u, vertical):
    pieces = project(l, h, t, u, vertical)
    e = len(pieces)
    if e == 0:
        return "empty"
    A, w = min(h / 2, 1 / l), sum(pieces)
    overhead = max(e * min(A, u), (e - 1) * A) if vertical else e * A
    if w + overhead <= 2*l:
        return "lengths"
    a0 = (2*l - w) / e
    if a0 < Q(1, 32):
        return None
    points = {A}
    if vertical and a0 <= u <= A:
        points.add(u)
    for length in pieces:
        for k in range(1, int(length / a0) + 1):
            a = length / k
            if a0 <= a <= A:
                points.add(a)
    for a in sorted(points):
        count = sum(1 + int(length / a) for length in pieces)
        if vertical and a > u:
            count -= 1
        if a * count > 2*l:
            return None
    return "floors"


def check(vertical):
    counters, top = Counter(), 0
    todo = [(Q(k), Q(k + 1), Q(0), Q(1), 0) for k in range(1, 6)]
    while todo:
        l, h, t, u, depth = todo.pop()
        if h * (1 + u) < 2:
            counters["one-row"] += 1
            continue
        kind = certify(l, h, t, u, vertical)
        if kind:
            counters[kind] += 1
            top = max(top, depth)
            continue
        if depth >= 28:
            raise ArithmeticError((vertical, l, h, t, u))
        if h-l >= u-t:
            mid = (l+h)/2
            todo.extend([(l, mid, t, u, depth+1), (mid, h, t, u, depth+1)])
        else:
            mid = (t+u)/2
            todo.extend([(l, h, t, mid, depth+1), (l, h, mid, u, depth+1)])
    print("vertical" if vertical else "horizontal", sorted(counters.items()), "depth", top)


if __name__ == "__main__":
    for mode in (False, True):
        check(mode)
