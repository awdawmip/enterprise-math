"""Count binary multiplicative agreement by a height cutoff and floor sums.

Exact integer arithmetic. No list of the K representatives is needed.
Coordinates use omega = exp(i*pi/3), so omega**2 = omega - 1.
"""
from math import isqrt
from sys import argv

UNITS = ((1, 0), (0, 1), (-1, 1), (-1, 0), (0, -1), (1, -1))
NORMALS = ((2, 1), (1, 2), (1, -1))


def mul(z, w):
    a, b = z
    x, y = w
    return a*x-b*y, b*x+(a+b)*y


def star(z):
    x, y = z
    return x+y, -y


def norm(z):
    x, y = z
    return x*x+x*y+y*y


def height(z):
    x, y = z
    return max(abs(2*x+y), abs(x+2*y), abs(x-y))


def points(s):
    t = 2*s//3
    for x in range(-t, t+1):
        lo = max(-s-2*x, -((s+x)//2), x-s)
        hi = min(s-2*x, (s-x)//2, x+s)
        for y in range(lo, hi+1):
            yield x, y


def floor_sum(n, a, b, m):
    """sum_{0<=i<n} floor((a*i+b)/m), n>=0, m>0."""
    if n < 0 or m <= 0:
        raise ValueError("invalid interval or denominator")
    acc = 0
    while n:
        q, a = divmod(a, m)
        r, b = divmod(b, m)
        acc += n*(n-1)//2*q+n*r
        n, b = divmod(a*n+b, m)
        a, m = m, a
    return acc


def strips(z, s, cutoff):
    """Pairs of half-planes |a*x+b*y| <= c, normalized to b>=0."""
    u, v = z
    for i, j in NORMALS:
        a, b = i*u+j*v, -i*v+j*(u+v)
        if b < 0:
            a, b = -a, -b
        yield a, b, s
    if cutoff is not None:
        for i, j in NORMALS:
            yield (i, j, cutoff) if j > 0 else (-i, -j, cutoff)


def count_polygon(z, s, cutoff=None):
    """Number of nonzero w with h(zw)<=s and optionally h(w)<=cutoff."""
    if z == (0, 0) or s < 0 or (cutoff is not None and cutoff < 0):
        raise ValueError("need a nonzero multiplier and nonnegative bounds")
    lines = []
    # Q(w) <= s^2/(3 Q(z)) gives |x| <= 2s/3.
    bound = 2*s//3
    for a, b, c in strips(z, s, cutoff):
        if b:
            lines.append((a, b, c))
        else:
            bound = min(bound, c//abs(a))
    # u_i(x) = (c_i-a_i*x)/b_i. Projection is the symmetric interval
    # where u_i(x) >= -u_j(-x) for every i,j.
    for i, (a, b, c) in enumerate(lines):
        for u, v, w in lines[:i]:
            d = abs(a*v-u*b)
            if d:
                bound = min(bound, (c*v+w*b)//d)
    # Opposite columns have heights with reversed endpoints. Subtract zero.
    total = 2*bound
    for i, (a, b, c) in enumerate(lines):
        lo, hi = -bound, bound
        for j, (u, v, w) in enumerate(lines):
            if i == j:
                continue
            # u_i(x) <= u_j(x), strict for j<i to break ties.
            slope, rhs = u*b-a*v, w*b-c*v-int(j < i)
            if slope > 0:
                hi = min(hi, rhs//slope)
            elif slope < 0:
                lo = max(lo, -((-rhs)//slope))
            elif rhs < 0:
                lo, hi = 1, 0
            if lo > hi:
                break
        if lo <= hi:
            total += 2*floor_sum(hi-lo+1, -a, c-a*lo, b)
    return total


def count(s):
    if s < 3 or s % 3:
        raise ValueError("s must be a positive multiple of three")
    k = s*s+s+1
    # Largest b with 3*b^4 <= 16*s^2. If both heights exceed b
    # then |z*w| > s/sqrt(3). A half-open sextant represents unit orbits.
    b = isqrt(isqrt(16*s*s//3))
    single = overlap = orbits = 0
    for z in points(b):
        if z[0] <= 0 or z[1] < 0:
            continue
        single += 6*count_polygon(z, s)
        overlap += 6*count_polygon(z, s, b)
        orbits += 1
    nonzero = 2*single-overlap
    return dict(m=s+1, K=k, cutoff=b, orbits=orbits, first_small=single,
                both_small=overlap, nonzero_pairs=nonzero,
                all_pairs=nonzero+2*k-1, total=k*k)


if __name__ == "__main__":
    import json
    for m in argv[1:]:
        print(json.dumps(count(int(m)-1), sort_keys=True))
