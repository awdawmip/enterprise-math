"""Affine congruence modules in the common p-adic BRC correction chart."""
from __future__ import annotations

from dataclasses import dataclass
from itertools import product

from carrier import _mod, check, dot, inv, matrix, solve_modular_linear
from image import independent


def unit(n, j):
    return tuple(int(i == j) for i in range(n))


@dataclass(frozen=True)
class Module:
    p: int
    depth: int
    origin: tuple
    columns: tuple
    exponents: tuple

    @property
    def count(self):
        return self.p**sum(self.exponents)

    @property
    def directions(self):
        q = self.p**self.depth
        return tuple(tuple(self.p**(self.depth-e)*x % q for x in v)
                     for v, e in zip(self.columns, self.exponents) if e)

    @property
    def reduced_count(self):
        """Size after deleting one final digit, for a nonzero depth."""
        check(self.depth > 0, 'no lower layer')
        return self.p**sum(max(e-1, 0) for e in self.exponents)

    def points(self, limit=4096):
        check(self.count <= limit, 'FRAME_LIMIT: symbolic family retained')
        q = self.p**self.depth
        dirs = self.directions
        for u in product(*(range(self.p**e) for e in self.exponents if e)):
            yield tuple((a+sum(k*v[i] for k, v in zip(u, dirs))) % q
                        for i, a in enumerate(self.origin))

    def verify(self, rows, rhs):
        p, q, n = self.p, self.p**self.depth, len(self.origin)
        check(len(self.exponents) == len(self.columns) == n and
              all(0 <= e <= self.depth for e in self.exponents), 'invalid chart')
        check(len(independent(self.columns, p)) == n, 'not an invertible basis')
        check(all(dot(row, self.origin, q) == d % q for row, d in zip(rows, rhs, strict=True)),
              'bad affine origin')
        check(all(dot(row, v, q) == 0 for row in rows for v in self.directions),
              'bad affine generator')
        check(solve_module(rows, rhs, p, self.depth) == self, 'noncanonical module')
        return True


def zero_level(p, n):
    return Module(p, 0, (0,)*n, tuple(unit(n, i) for i in range(n)), (0,)*n)


def solve_module(rows, rhs, p, depth):
    """Lift independent unit pivots. The residual modulus loses one p digit."""
    n = len(rows[0])
    if not depth:
        return zero_level(p, n)
    q = p**depth
    a = tuple(tuple(x % q for x in row) for row in rows)
    d = tuple(y % q for y in rhs)
    test = solve_modular_linear(a, d, p)
    if not test.count:
        return None
    if depth == 1:
        cols = independent(tuple(zip(*a)), p)
        dirs = tuple(unit(n, j) for j in cols) + test.basis
        return Module(p, 1, test.particular, dirs, (0,)*test.rank + (1,)*len(test.basis))

    if not test.rank:
        # A long run of zero ranks consumes one recursive call.
        scale, skipped = 1, 0
        values = [x for row in a for x in row if x] + [x for x in d if x]
        if not values:
            return Module(p, depth, (0,)*n, tuple(unit(n, i) for i in range(n)), (depth,)*n)
        while all(v % (scale*p) == 0 for v in values):
            scale *= p
            skipped += 1
        check(skipped > 0, 'zero rank with unit coefficient')
        sub = solve_module(tuple(tuple(x//scale for x in row) for row in a),
                           tuple(x//scale for x in d), p, depth-skipped)
        if sub is None:
            return None
        return Module(p, depth, sub.origin, sub.columns, tuple(e+skipped for e in sub.exponents))
    cols = independent(tuple(zip(*a)), p)
    keep = independent(a, p)
    check(len(keep) == len(cols) == test.rank, 'pivot rank drift')
    free = tuple(i for i in range(n) if i not in cols)
    y = [0]*n
    maps = [list(unit(n, j)) for j in free]
    if cols:
        pivot = matrix([[a[i][j] for j in cols] for i in keep])
        inverse = tuple(tuple(_mod(x, q) for x in row) for row in inv(pivot))
        for j, row in zip(cols, inverse):
            y[j] = dot(row, tuple(d[i] for i in keep), q)
            for k, f in enumerate(free):
                maps[k][j] = -dot(row, tuple(a[i][f] for i in keep), q) % q
    rem = tuple((v-dot(row, y, q)) % q for row, v in zip(a, d))
    check(all(v % p == 0 for v in rem), 'constant not divisible')
    pivot_cols = tuple(unit(n, i) for i in cols)
    if not free:
        return None if any(rem) else Module(p, depth, tuple(y), pivot_cols, (0,)*n)
    residual = tuple(tuple(dot(row, c, q) for c in maps) for row in a)
    check(all(not x % p for row in residual for x in row), 'matrix not divisible')
    # Only nonzero residual equations carry information.
    sub = [(tuple(x//p for x in row), t//p)
           for row, t in zip(residual, rem) if t or any(row)]
    if sub:
        child = solve_module(tuple(r for r, v in sub), tuple(v for r, v in sub), p, depth-1)
        if child is None:
            return None
    else:
        f = len(free)
        child = Module(p, depth-1, (0,)*f, tuple(unit(f, i) for i in range(f)), (depth-1,)*f)
    transform = tuple(zip(*maps))
    origin = tuple((v + dot(row, child.origin, q)) % q for v, row in zip(y, transform))
    lifted = tuple(tuple(dot(row, v, q) for row in transform) for v in child.columns)
    return Module(p, depth, origin, pivot_cols + lifted,
                  (0,)*len(cols) + tuple(e+1 for e in child.exponents))
