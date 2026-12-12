"""One guarded digit via orbit quotients. No support or matching enumeration."""
from __future__ import annotations

from dataclasses import dataclass
from carrier import (Case, GermLiftCertificate, GermLiftProblem, LinearLiftSpace,
                     check, contains, dot, generators, inv, matrix, mm, _mod,
                     lift_germ_seed, reconstruct, solve_modular_linear, translated,
                     wl, wm)


def minus(x, y, p):
    return tuple((a-b) % p for a, b in zip(x, y, strict=True))


def quotient(x, rows, p):
    return tuple(dot(row, x, p) for row in rows)


def independent(vectors, p):
    """Indices of a basis in order, avoiding a quadratic number of auxiliary rows."""
    pivots = {}
    selected = []
    for k, x in enumerate(vectors):
        for h, row in pivots.items():
            if x[h]:
                x = minus(x, tuple(x[h]*a for a in row), p)
        h = next((i for i, a in enumerate(x) if a % p), None)
        if h is not None:
            selected.append(k)
            pivots[h] = tuple(a*pow(x[h], -1, p) % p for a in x)
    return tuple(selected)


def hull(origin, directions, p):
    n = len(origin)
    rows = [directions[i] for i in independent(directions, p)] or [(0,)*n]
    orth = solve_modular_linear(rows, (0,)*len(rows), p).basis or ((0,)*n,)
    return solve_modular_linear(orth, quotient(origin, orth, p), p)


@dataclass(frozen=True)
class Probe:
    left: int
    right: int
    lift: GermLiftCertificate | None

    @property
    def solution(self):
        if self.lift and self.lift.space.count:
            return self.lift.space.particular[:-1]
        return None


def probe(problem, seed, pivot, m, a, b, i, j):
    # The *global* guard applies. Geometry is tested before masses and ports.
    p, n = problem.prime, problem.block_size
    src = problem.primitive(problem.left[a.atom_indices[0]])
    dst = problem.primitive(problem.right[b.atom_indices[0]])
    s = matrix(seed)
    v = mm(mm(inv(dst), s), src)
    row, col = divmod(pivot, n)
    if wm._minimum(v, p) < 0:
        return Probe(i, j, None)
    u = _mod(v[row][col] / s[row][col], p**m)
    if not u % p or any(_mod(v[r][c]-u*s[r][c], p**m)
                        for r in range(n) for c in range(n)):
        return Probe(i, j, None)
    fixed = GermLiftProblem(p, (src,), (dst,), problem.guard, n)
    cert = lift_germ_seed(fixed, fixed.seed(seed, (u,), m))
    return Probe(i, j, cert)


@dataclass(frozen=True)
class Band:
    rows: tuple
    left: tuple
    right: tuple
    good: tuple
    space: LinearLiftSpace | None

    def matches(self, x, p):
        shift = quotient(x, self.rows, p)
        table = {v: j for j, v in self.right}
        return tuple((i, table[minus(shift, r, p)]) for i, r in self.left)


def analyze(p, a, b, incoming, outgoing):
    # incoming[i] fixes i -> anchor target. outgoing[j] fixes anchor source -> j.
    base = next(iter(outgoing.values()))
    x0 = base.solution
    basis = tuple(v[:-1] for v in base.lift.space.basis)
    rows = hull(x0, basis, p).coefficients
    left = tuple((i, quotient(z.solution, rows, p)) for i, z in incoming.items())
    right = tuple((j, quotient(minus(z.solution, x0, p), rows, p)) for j, z in outgoing.items())
    check(len(set(r for _, r in left)) == len(left), 'left classes did not separate')
    table = {v: j for j, v in right}
    check(len(table) == len(right), 'right classes did not separate')
    good = []
    if len(left) == len(right):
        for j, z in outgoing.items():
            shift = quotient(z.solution, rows, p)
            for i, r in left:
                target = table.get(minus(shift, r, p))
                if target is None or a[i].port_masses != b[target].port_masses:
                    break
            else:
                good.append(j)
    family = None
    if good:
        x = outgoing[good[0]].solution
        differences = tuple(minus(outgoing[j].solution, x, p) for j in good[1:])
        family = hull(x, basis + differences, p)
        check(family.count == len(good)*p**len(basis), 'non-affine local transport')
    return Band(rows, left, right, tuple(good), family)


def matching(bands, x, p):
    pairs = sorted(pair for band in bands for pair in band.matches(x, p))
    check([i for i, j in pairs] == list(range(len(pairs))), 'uncovered source')
    pi = tuple(j for i, j in pairs)
    check(sorted(pi) == list(range(len(pi))), 'not a permutation')
    return pi


def relative(pi, base):
    sigma = [None] * len(base)
    for i, j in enumerate(base):
        sigma[j] = pi[i]
    return tuple(sigma)


def witness(problem, frame, m, a, b, pi):
    edges = []
    scalars = []
    for k, h in enumerate(pi):
        masses = {(s, t): w for s, t, w in a[k].port_masses}
        check(a[k].port_masses == b[h].port_masses, 'lost mass signature')
        for i in a[k].atom_indices:
            src = problem.left[i]
            for j in b[h].atom_indices:
                dst = problem.right[j]
                if (src.source, src.target) != (dst.source, dst.target):
                    continue
                weight = src.mass * dst.mass / masses[src.source, src.target]
                edges.append((i, j, weight))
                scalar = problem.edge_scalar(i, j, frame, m)
                check(scalar is not None, 'failed BRC germ scalar')
                scalars.append(scalar)
    coupling = wl.PositiveTransport(tuple(t.mass for t in problem.left),
                                    tuple(t.mass for t in problem.right), tuple(edges))
    check(coupling.verify([(i, j) for i, j, _ in edges]), 'bad marginal')
    return coupling, tuple(scalars)


@dataclass(frozen=True)
class Certificate:
    query: Case
    pair_limit: int | None
    supplied: tuple | None
    status: str
    reason: str
    probes: tuple
    bands: tuple
    pending: tuple | None = None
    family: LinearLiftSpace | None = None
    kernel: LinearLiftSpace | None = None
    origin: tuple | None = None
    baseline: tuple | None = None
    image: tuple = ()
    transport: tuple | None = None

    def verify(self):
        check(self == solve(self.query, pair_limit=self.pair_limit, supplied=self.supplied),
              'certificate drift')
        for z in self.probes:
            if z.lift is not None:
                check(z.lift.verify(), 'single-edge certificate')
        for band in self.bands:
            if band.space is not None:
                check(band.space.verify(), 'orbit certificate')
        if self.family is not None:
            check(self.family.verify(), 'intersection certificate')
        if self.status == 'COMPLETE':
            problem, seed, _ = self.query.bind()
            check(self.kernel.verify(), 'kernel certificate')
            for x in generators(self.family):
                f = reconstruct(problem, seed, self.query.m, x)
                check(problem.row_certificate(f, self.query.m+1), 'BRC row')
            check(self.family.count == self.kernel.count * problem.prime**len(self.image),
                  'image coverage')
        return True


def solve(query, *, pair_limit=None, supplied=None):
    """A supplied normalized correction is verified before it is used as the origin."""
    problem, seed, pivot = query.bind()
    p, m, n = query.prime, query.m, query.n
    if pair_limit is not None:
        check(type(pair_limit) is int and pair_limit >= 0, 'bad pair budget')
    if supplied is not None:
        check(type(supplied) is tuple and len(supplied) == n*n and supplied[pivot] == 0
              and all(type(t) is int and 0 <= t < p for t in supplied), 'bad correction chart')
        frame = reconstruct(problem, seed, m, supplied)
        check(problem.row_certificate(frame, m+1), 'invalid supplied repair')
    a = wm.packet_germ_classes(query.left, p, m+1)
    b = wm.packet_germ_classes(query.right, p, m+1)
    left, right = set(range(len(a))), set(range(len(b)))
    probes, bands = [], []

    def finish(status, reason, **details):
        check(status != 'NO_LIFTS' or supplied is None, 'lost known repair')
        return Certificate(query, pair_limit, supplied, status, reason,
                           tuple(probes), tuple(bands), **details)

    class Exhausted(Exception):
        pass

    def test(i, j):
        if pair_limit is not None and len(probes) >= pair_limit:
            raise Exhausted((i, j))
        z = probe(problem, seed, pivot, m, a[i], b[j], i, j)
        probes.append(z)
        return z

    try:
        while left:
            u = min(left)
            out = {j: z for j in sorted(right) if (z := test(u, j)).solution is not None}
            if not out:
                return finish('NO_LIFTS', 'isolated source')
            v = min(out)
            incoming = {u: out[v]}
            for i in sorted(left - {u}):
                z = test(i, v)
                if z.solution is not None:
                    incoming[i] = z
            band = analyze(p, a, b, incoming, out)
            bands.append(band)
            if not band.good:
                return finish('NO_LIFTS', 'orbit has no signature-preserving shift')
            left.difference_update(incoming)
            right.difference_update(out)
    except Exhausted as cutoff:
        return finish('PAIR_LIMIT', 'prefix only', pending=cutoff.args[0])
    if right:
        return finish('NO_LIFTS', 'isolated target')
    rows = [r for band in bands for r in band.space.coefficients]
    rhs = [v for band in bands for v in band.space.rhs]
    family = solve_modular_linear(rows, rhs, p)
    if not family.count:
        return finish('NO_LIFTS', 'joint affine obstruction', family=family)
    rows = [r for band in bands for r in band.rows]
    kernel = solve_modular_linear(rows, (0,)*len(rows), p)
    x = supplied if supplied is not None else family.particular
    check(contains(family, x), 'known repair lost in intersection')
    frame = reconstruct(problem, seed, m, x)
    check(problem.row_certificate(frame, m+1), 'origin BRC row')
    base = matching(bands, x, p)
    flow = witness(problem, frame, m+1, a, b, base)
    vectors = kernel.basis + family.basis
    chosen = independent(vectors, p)
    check(len(chosen) == len(family.basis), 'kernel not contained')
    image = []
    for idx in chosen[len(kernel.basis):]:
        y = vectors[idx]
        pi = matching(bands, translated(x, y, p), p)
        image.append((y, relative(pi, base)))
    return finish('COMPLETE', 'all orbit shifts intersected', family=family,
                  kernel=kernel, origin=x, baseline=base, image=tuple(image), transport=flow)
