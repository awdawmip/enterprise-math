"""Whole-family BRC continuation in a fixed lower chart, including class refinement."""
from __future__ import annotations

from dataclasses import dataclass
from functools import lru_cache

from carrier import (Case, GermLiftProblem, check, eye, inv, matrix, mm, sm, _mod,
                     reconstruct, wm)
from enterprise_math.brc_feedback import _determinant
from modules import Module, solve_module, zero_level


@dataclass(frozen=True)
class Piece:
    parent: int | None
    matching: tuple
    scalars: tuple
    module: Module


@dataclass(frozen=True)
class Layer:
    depth: int
    left: tuple
    right: tuple
    pieces: tuple
    status: str = 'COMPLETE'
    pending: tuple | None = None
    edge_systems: int = 0
    joint_systems: int = 0
    prefix_systems: int = 0

    @property
    def count(self):
        return sum(v.module.count for v in self.pieces)


@dataclass(frozen=True)
class Tower:
    query: Case
    target: int
    cap: int | None
    layers: tuple

    def verify(self):
        check(continue_family(self.query, self.target, cap=self.cap) == self, 'tower altered')
        problem, base, pivot = self.query.bind()
        for layer in self.layers[1:]:
            a, b = actions(problem, layer)
            p = self.query.prime
            d = layer.depth - self.query.m
            for v in layer.pieces:
                selected = tuple(b[j] for j in v.matching)
                rows, rhs = chart_system(problem, base, pivot, self.query.m, d, a, selected, v.scalars)
                check(v.module.verify(rows, rhs), 'chart verification')
                origin = reconstruct(problem, base, self.query.m, v.module.origin)
                check(problem.row_certificate(origin, layer.depth), 'BRC origin')
                fixed = GermLiftProblem(p, a, selected, problem.guard, self.query.n)
                fixed.seed(origin, v.scalars, layer.depth)
        return True


def actions(problem, layer):
    return (tuple(problem.primitive(problem.left[g.atom_indices[0]]) for g in layer.left),
            tuple(problem.primitive(problem.right[g.atom_indices[0]]) for g in layer.right))


def blank(problem, m):
    return Layer(m, wm.packet_germ_classes(problem.left_packet, problem.prime, m),
                 wm.packet_germ_classes(problem.right_packet, problem.prime, m), ())


def scalar(src, dst, p, m, seed, pivot):
    n = len(src)
    mat = matrix(seed)
    v = mm(mm(inv(dst), mat), src)
    if wm._minimum(v, p) < 0:
        return None
    i, j = divmod(pivot, n)
    c = _mod(v[i][j]/mat[i][j], p**m)
    if not c % p or any(_mod(v[x][y]-c*mat[x][y], p**m)
                        for x in range(n) for y in range(n)):
        return None
    return c


def initial(problem, seed, pivot, m):
    p, n = problem.prime, problem.block_size
    layer = blank(problem, m)
    a, b = actions(problem, layer)
    pi, vals = [], []
    for i, x in enumerate(a):
        choices = []
        for j, y in enumerate(b):
            if layer.left[i].port_masses == layer.right[j].port_masses:
                c = scalar(x, y, p, m, seed, pivot)
                if c is not None:
                    choices.append((j, c))
        check(len(choices) == 1, 'invalid base action on classes')
        j, c = choices[0]
        pi.append(j)
        vals.append(c)
    check(sorted(pi) == list(range(len(b))), 'base not onto')
    piece = Piece(None, tuple(pi), tuple(vals), zero_level(p, n*n))
    return Layer(m, layer.left, layer.right, (piece,))


def refinement(old, new, old_actions, new_actions, p, m):
    """Map child representatives to parents and record the low relative unit."""
    index = {atom: j for j, g in enumerate(old) for atom in g.atom_indices}
    data = []
    for cls, src in zip(new, new_actions):
        j = index[cls.atom_indices[0]]
        check(all(index[i] == j for i in cls.atom_indices), 'non-refinement')
        u = scalar(src, old_actions[j], p, m, eye(len(src)), 0)
        check(u is not None, 'lost representative')
        data.append((j, u))
    return tuple(data)


def determinant_lifts(a, b, p, m, u):
    n = len(a)
    q = p**m
    ratio = _mod(_determinant(a)/_determinant(b), p*q)
    check((ratio-u**n) % q == 0, 'determinant drift')
    rhs = ((ratio-u**n)//q) % p
    derivative = (n*u**(n-1)) % p
    if derivative:
        return (u + q*(rhs*pow(derivative, -1, p) % p),)
    if rhs:
        return ()
    return tuple(u + q*k for k in range(p))


def chart_system(problem, base, pivot, m0, depth, sources, targets, scalars):
    """Equations for X in S_0 + p^(m0+C) X after fixing the target units."""
    p, n, c = problem.prime, problem.block_size, problem.guard
    q, step, seed = p**depth, p**(m0+c), matrix(base)
    rows = [tuple(int(h == pivot) for h in range(n*n))]
    rhs = [0]
    for a, b, u in zip(sources, targets, scalars, strict=True):
        left = sm(p**c, inv(b))
        value = mm(mm(left, seed), a)
        for i in range(n):
            for j in range(n):
                rows.append(tuple(_mod(left[i][k]*a[l][j] -
                                       (p**c*u if i == k and l == j else 0), q)
                                  for k in range(n) for l in range(n)))
                rhs.append(_mod((p**c*u*seed[i][j]-value[i][j])/step, q))
    return tuple(rows), tuple(rhs)


def next_layer(problem, seed, pivot, m0, old, cap):
    check(old.status == 'COMPLETE', 'incomplete parent')
    p, n, m = problem.prime, problem.block_size, old.depth
    q, d = p**m, m+1-m0
    layer = blank(problem, m+1)
    old_a, old_b = actions(problem, old)
    a, b = actions(problem, layer)
    src = refinement(old.left, layer.left, old_a, a, p, m)
    dst = refinement(old.right, layer.right, old_b, b, p, m)
    output = []
    joints = edges = prefixes = 0

    @lru_cache(None)
    def eligible(i, j, u):
        nonlocal edges
        choices = []
        for v in determinant_lifts(a[i], b[j], p, m, u):
            edges += 1
            rows, rhs = chart_system(problem, seed, pivot, m0, d, (a[i],), (b[j],), (v,))
            if solve_module(rows, rhs, p, d) is not None:
                choices.append(v)
        return tuple(choices)

    for k, parent in enumerate(old.pieces):
        if len(a) != len(b):
            break
        possible = {}
        adj = []
        for i, (prev_i, alpha) in enumerate(src):
            candidates = []
            for j, (prev_j, beta) in enumerate(dst):
                if parent.matching[prev_i] != prev_j:
                    continue
                if layer.left[i].port_masses != layer.right[j].port_masses:
                    continue
                u = parent.scalars[prev_i] * alpha * pow(beta, -1, q) % q
                options = eligible(i, j, u)
                if options:
                    possible[i, j] = options
                    candidates.append(j)
            adj.append(tuple(candidates))

        if any(not row for row in adj):
            continue
        # Keep the complete parent in every proper prefix. A prefix point
        # therefore identifies both its parent and all already assigned edges.
        prior = tuple(old_b[j] for j in parent.matching)
        if d > 1:
            old_rows, old_rhs = chart_system(
                problem, seed, pivot, m0, d-1, old_a, prior, parent.scalars)
            prev_rows = tuple(tuple(p*x for x in row) for row in old_rows[1:])
            prev_rhs = tuple(p*x for x in old_rhs[1:])
        else:
            prev_rows, prev_rhs = (), ()

        def options(i, used):
            return ((j, scalar) for j in adj[i] if j not in used
                    for scalar in possible[i, j])

        # The fixed source order makes whole prefixes disjoint. An iterative
        # stack avoids a recursion-depth limit in the number of classes.
        stack = [((), (), options(0, ()))]
        while stack:
            pi0, vals0, choices = stack[-1]
            choice = next(choices, None)
            if choice is None:
                stack.pop()
                continue
            j, u = choice
            pi, vals = pi0+(j,), vals0+(u,)
            last = len(pi) == len(a)
            if last and cap is not None and joints >= cap:
                return Layer(m+1, layer.left, layer.right, tuple(output), 'PIECE_LIMIT',
                             (k, pi, vals), edges, joints, prefixes)
            selected = tuple(b[j] for j in pi)
            rows, rhs = chart_system(problem, seed, pivot, m0, d, a[:len(pi)], selected, vals)
            if last:
                joints += 1
            else:
                prefixes += 1
                rows, rhs = rows + prev_rows, rhs + prev_rhs
            family = solve_module(rows, rhs, p, d)
            if family is None:
                continue
            if not last:
                stack.append((pi, vals, options(len(pi), pi)))
                continue
            # At a leaf the child edges already imply the full parent.
            f = reconstruct(problem, seed, m0, family.origin)
            fixed = GermLiftProblem(p, a, selected, problem.guard, n)
            fixed.seed(f, vals, m+1)
            check(problem.row_certificate(f, m+1), 'BRC refused symbolic origin')
            output.append(Piece(k, pi, vals, family))
    keys = {(v.matching, v.scalars) for v in output}
    check(len(keys) == len(output), 'overlapping child keys')
    return Layer(m+1, layer.left, layer.right, tuple(output),
                 'COMPLETE' if output else 'NO_LIFTS', None, edges, joints, prefixes)


def continue_family(query, target, *, cap=None):
    problem, seed, pivot = query.bind()
    check(type(target) is int and target >= query.m, 'invalid precision')
    check(cap is None or type(cap) is int and cap >= 0, 'invalid cap')
    layers = [initial(problem, seed, pivot, query.m)]
    while layers[-1].status == 'COMPLETE' and layers[-1].depth < target:
        layers.append(next_layer(problem, seed, pivot, query.m, layers[-1], cap))
    return Tower(query, target, cap, tuple(layers))
