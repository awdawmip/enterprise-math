"""Effective BRC continuation and reduction counts on a fixed weighted carrier."""
from __future__ import annotations

from dataclasses import dataclass
from math import factorial, lcm
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from carrier import (Case, F, check, inv, matrix, mm, sm, _mod, wm, wl,
                     threshold_action_equivalent)
from tower import actions, blank, chart_system, continue_family, _determinant
from modules import solve_module


def separated(problem):
    """First depth where no two *distinct* projective actions still coalesce."""
    p = problem.prime
    m = 1
    for atoms in (problem.left, problem.right):
        reps = [wl._embed(x.action) for x in atoms]
        for i, x in enumerate(reps):
            for y in reps[:i]:
                if threshold_action_equivalent(x, y, p, 2, mode='exact'):
                    continue
                while threshold_action_equivalent(x, y, p, m+1):
                    m += 1
    return m


def rational_height(problem, right):
    # At the identity, the simultaneous homogeneous map is rational. Clear
    # each row by a p-adic unit before applying the determinant size bound.
    n, p, c = problem.block_size, problem.prime, problem.guard
    height = 1
    for b in right:
        left = sm(p**c, inv(b))
        for i in range(n):
            for j in range(n):
                row = [left[i][k]*b[l][j] - (p**c if (i, j) == (k, l) else 0)
                       for k in range(n) for l in range(n)]
                clear = lcm(*(x.denominator for x in row))
                check(clear % p, 'nonintegral centralizer row')
                height = max(height, max(abs(int(clear*x)) for x in row))
    return height


def bound(problem, seed, m0, a, b):
    """A height bound for every exact-root augmented minor, with no root search."""
    n, p, c = problem.block_size, problem.prime, problem.guard
    s = n*n
    scale = p**(m0+c)
    h = 1
    for x in a:
        for y in b:
            ratio = _determinant(x) / _determinant(y)
            if ratio.numerator % p == 0 or ratio.denominator % p == 0:
                continue
            left = sm(p**c, inv(y))
            fixed = mm(mm(left, matrix(seed)), x)
            # Each pair is constant term, coefficient of the projective unit.
            coeff = [(left[i][k]*x[l][j], p**c if (i, j) == (k, l) else 0)
                     for i in range(n) for j in range(n)
                     for k in range(n) for l in range(n)]
            coeff.extend((fixed[i][j], p**c*seed[i][j])
                         for i in range(n) for j in range(n))
            q = lcm(ratio.denominator, *(x0.denominator for x0, _ in coeff))
            check(q % p, 'nonintegral cleared coefficient')
            largest = max(abs(x0) + abs(x1)*max(1, abs(ratio)) for x0, x1 in coeff)
            cap = scale*q*largest
            check(cap.denominator == 1, 'height rounding')
            h = max(h, int(cap))
    return h, n**min(s, len(a))*(factorial(s)*h**s).bit_length()


def centralizer(problem, right):
    p, n = problem.prime, problem.block_size
    k, s = len(right), n*n
    h = rational_height(problem, right)
    # Strictly exceeds the valuation of every nonzero rational minor.
    cut = (factorial(s)*h**s).bit_length()

    def homogeneous(r, with_units=False):
        rows, rhs = chart_system(problem, wm.matrix([[int(i == j) for j in range(n)]
                                                     for i in range(n)]),
                                 0, 1, r, right, right, (1,)*k)
        if with_units:
            rows = [rows[0]+(0,)*k] + [
                row + tuple(-p**(r-1) if i//s == j and (i % s) % (n+1) == 0 else 0
                            for j in range(k)) for i, row in enumerate(rows[1:])]
        module = solve_module(rows, rhs, p, r)
        check(module is not None, 'homogeneous contradiction')
        return module

    chart = homogeneous(cut)
    free = chart.exponents.count(cut)
    exps = sorted(e for e in chart.exponents if e < cut)
    exps.remove(0)  # remove the normalization row
    check(free+len(exps) == s-1, 'centralizer dimension')
    maximum = max(exps, default=0)
    g = [0]
    for j in range(1, maximum+2):
        dim = 0
        if n % p == 0:
            both = homogeneous(j, True)
            imposed = free*j+sum(min(j, e) for e in exps)
            dim = sum(both.exponents)-imposed-(j-1)*k
        check(g[-1] <= dim <= k, 'auxiliary image filtration')
        g.append(dim)
    return free, tuple(exps), tuple(g[-1]-x for x in g)


@dataclass(frozen=True)
class Invariants:
    query: Case
    sep: int
    guard: int
    classes: tuple
    height: int
    minor_bound: int
    free: int
    exps: tuple
    delta: tuple

    @property
    def maximum(self):
        return max(self.exps, default=0)

    @property
    def first(self):
        v = int(self.query.n % self.query.prime == 0)
        return max(self.sep, 2*v+1, self.query.m+self.maximum+1)

    @property
    def universal(self):
        return max(self.first, self.query.m+self.minor_bound+2)

    @property
    def lookahead(self):
        return self.maximum+int(self.delta[self.maximum] > 0)

    def size(self, roots, depth, extra=0):
        check(depth >= self.first and extra >= 0, 'outside stable chart')
        r = depth-self.query.m
        exponent = (self.free*r + sum(max(0, e-extra) for e in self.exps)
                    + self.delta[min(extra, self.maximum+1)])
        return roots*self.query.prime**exponent

    def id_witness(self, frame, depth):
        """Key of an exact rational transporter, checked in the original chart."""
        problem, seed, pivot = self.query.bind()
        p, n = self.query.prime, self.query.n
        check(depth >= self.first, 'witness depth')
        check(problem.normalize_seed(frame, self.query.m)[0] == seed, 'wrong seed')
        layer = blank(problem, depth)
        a, b = actions(problem, layer)
        f = matrix(frame)
        i, j = divmod(pivot, n)
        ids = []
        for h, x in enumerate(a):
            choices = []
            for l, y in enumerate(b):
                if layer.left[h].port_masses != layer.right[l].port_masses:
                    continue
                z = mm(mm(inv(y), f), x)
                u = z[i][j]/f[i][j]
                if u and z == sm(u, f):
                    reduced = _mod(u, p**(depth-int(n % p == 0)))
                    check(reduced % p, 'nonunit')
                    choices.append((l, reduced))
            check(len(choices) == 1, 'not an exact transporter')
            ids.append(choices[0])
        check(sorted(l for l, u in ids) == list(range(len(b))), 'not a bijection')
        check(problem.row_certificate(frame, depth), 'BRC witness check')
        return tuple(ids)

    def certify(self, depth=None, witnesses=None):
        """Return (proof depth, number of exact keys). No high frames materialized."""
        if depth is None:
            depth = self.universal
        check(depth >= self.first, 'too shallow for the uniform counts')
        result = continue_family(self.query, depth)
        end = result.layers[-1]
        if end.status == 'NO_LIFTS':
            return end.depth, 0
        check(end.status == 'COMPLETE' and end.depth == depth, 'unproved frontier')
        if witnesses is not None:
            keys = {self.id_witness(f, depth) for f in witnesses}
            check(end.count == self.size(len(keys), depth), 'uncovered finite descendants')
            return depth, len(keys)
        check(depth >= self.universal, 'unconditional cutoff not reached')
        keys, rem = divmod(end.count, self.size(1, depth))
        check(not rem, 'nonintegral exact key count')
        return depth, keys


def profile(query):
    problem, base, pivot = query.bind()
    m = separated(problem)
    a, b = actions(problem, blank(problem, m))
    h, upper = bound(problem, base, query.m, a, b)
    free, exps, delta = centralizer(problem, b)
    return Invariants(query, m, problem.guard, (len(a), len(b)), h, upper, free, exps, delta)
