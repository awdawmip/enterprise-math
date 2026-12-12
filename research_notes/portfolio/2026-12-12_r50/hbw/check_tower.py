"""Exact cross-layer BRC tests and printed certificates, including a non-affine chart."""
from collections import Counter
from dataclasses import replace
from itertools import product
import json
from random import Random

from carrier import (Case, F, I, J, S, check, dup, odd, packet, reconstruct, row_oracle,
                     split_wl, split_wm, swap, toggle, dot)
from modules import solve_module
from tower import continue_family


def involution():
    return packet([(J, 1, 1)])


def rescaled():
    return packet([(((a, a*3*i), (0, 2*a)), F(1, 3), 1)
                   for i, a in enumerate((1, 2, 4))])


def predicted(name, n, m, p):
    t = (n//2)**2
    if m == 1:
        return 1
    if name in ('odd', 'rescaled'):
        return p**(2*t if m == 2 else (t-1)*(m-1)+t)
    if name == 'swap':
        return 2**((t-1)*(m-1)+3*t)
    if name == 'toggle':
        return p**(3*t if m == 2 else (t-1)*(m-1)+3*t)
    if name == 'involution':
        return (2 if m == 2 else 4)*2**((2*t-1)*(m-1))
    if name.startswith('split'):
        return 2**((2*t-1)*(m-1)) if m <= int(name[-1]) else 0
    if name == 'duplicate':
        return p**((n*n-1)*(m-1))
    raise ValueError(name)


def audit(name, query, last, with_basis=False):
    tower = continue_family(query, last)
    check(tower.verify(), 'symbolic tower')
    problem, base, _ = query.bind()
    states = {base}
    out = []
    for layer in tower.layers:
        m, p = layer.depth, query.prime
        check(layer.count == predicted(name, query.n, m, p), 'closed formula')
        row = dict(m=m, classes=[len(layer.left), len(layer.right)], pieces=len(layer.pieces),
                   status=layer.status, count=layer.count, single=layer.edge_systems,
                   simultaneous=layer.joint_systems, prefixes=layer.prefix_systems)
        row['family_keys'] = [
            dict(parent=x.parent, matching=x.matching, units=x.scalars,
                 exponents=dict(sorted(Counter(x.module.exponents).items())),
                 count=x.module.count, reductions=x.module.reduced_count if m > query.m else None)
            for x in layer.pieces]
        if with_basis and m == 3:
            row['correction_charts'] = [dict(origin=x.module.origin, exponents=x.module.exponents,
                                             columns=x.module.columns) for x in layer.pieces]
        if query.n == 2 and m > query.m:
            checked = sum(p**3 for s in states)
            valid = {s: row_oracle(problem, s, m-1) for s in states}
            states = set().union(*valid.values())
            frames = [reconstruct(problem, base, query.m, x)
                      for piece in layer.pieces for x in piece.module.points()]
            check(len(frames) == len(states) == layer.count and states == set(frames),
                  'exhaustive BRC check')
            row.update(exhaustive_candidates=checked, surviving_parents=sum(bool(v) for v in valid.values()))
        out.append(row)
    return dict(problem=problem.digest, p=query.prime, guard=problem.guard, n=query.n,
                initial_atoms=[len(problem.left), len(problem.right)], layers=out)


def limits():
    c = Case.paired(odd(), 3, n=2)
    z = continue_family(c, 4, cap=1)
    part = z.layers[-1]
    check(part.status == 'PIECE_LIMIT' and part.pending is not None and
          part.count == 3 and z.verify(), 'cutoff')
    check(continue_family(c, 4, cap=6).layers[-1].count == 3, 'unlimited continuation')
    try:
        replace(z, layers=z.layers[:-1]).verify()
    except ValueError:
        return dict(prefix_known=part.count, status=part.status, first_pending=part.pending,
                    retained_parent_pieces=len(z.layers[-2].pieces), target=z.target)
    raise ValueError('lost frontier undetected')


def obstruction():
    c = Case.paired(involution(), 2, n=2)
    problem, seed, _ = c.bind()
    x = (0, 1, 1, 0)
    y = (0, 0, 0, 1)
    tests = [(0, 0, 0, 0), x, y, tuple(a+b for a, b in zip(x, y))]
    flags = [problem.row_certificate(reconstruct(problem, seed, 1, z), 3) for z in tests]
    check(flags == [True, True, True, False], 'unexpectedly additive')
    return dict(corrections=tests, brc=flags)


def auxiliary_checks():
    # Structural tests of the finite linear solver only. No independent packet dynamics.
    random = Random(1975)
    total = 0
    for p, d, n in ((2, 3, 3), (3, 2, 3), (2, 2, 3), (2, 4, 2), (5, 2, 2)):
        q = p**d
        for k in range(35):
            rows = tuple(tuple((random.randrange(q)*p**random.randrange(d)) % q for _ in range(n))
                         for _ in range(random.randrange(1, 6)))
            t = tuple(random.randrange(q) for _ in range(n))
            rhs = tuple(random.randrange(q) if k % 2 else dot(row, t, q) for row in rows)
            module = solve_module(rows, rhs, p, d)
            observed = {x for x in product(range(q), repeat=n)
                        if all(dot(a, x, q) == y for a, y in zip(rows, rhs))}
            check((set(module.points()) if module else set()) == observed, 'linear membership')
            if module:
                check(module.verify(rows, rhs), 'linear verification')
            total += 1
    return total


if __name__ == '__main__':
    data = dict(cutoff=limits(), non_affine=obstruction(), linear_checks=auxiliary_checks())
    for n in (2, 6):
        for name, model, p, s, depth in [
            ('odd', odd(), 3, I, 5), ('swap', swap(), 2, S, 5),
            ('toggle', toggle(), 2, I, 4), ('involution', involution(), 2, I, 4),
            ('split_wl3', split_wl(3), 2, J, 4), ('split_wm2', split_wm(), 2, J, 3)]:
            data[f'{name}_{n}'] = audit(name, Case.paired(model, p, s, n=n), depth,
                                          with_basis=(name == 'odd'))
    data['scaled'] = audit('rescaled', Case.paired(rescaled(), 3, n=2), 3)
    data['toggle_ternary'] = audit('toggle', Case.paired(toggle(3), 3), 4)
    data['duplicate'] = audit('duplicate', Case.paired(dup(), 2, n=2, right=dup(F(1, 4))), 3)
    print(json.dumps(data, sort_keys=True, indent=2))
