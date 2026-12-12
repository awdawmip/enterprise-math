"""Replay the exact orbit-quotient comparisons without writing either source path."""
from dataclasses import replace
import json
from math import comb, factorial

from carrier import (Case, F, U, V, Z, Affine, ControlPacket, check, count, dup,
                     odd, packet, points, row_oracle, same)
from compare import aligned
from image import solve


def record(c, expected, *, supplied=None, compare=True, detail=False):
    z = solve(c, supplied=supplied)
    check(z.verify() and count(z.family) == expected, 'wrong repair count')
    problem, seed, _ = c.bind()
    a = dict(p=c.prime, m=c.m, guard=problem.guard, b=c.n, problem=problem.digest,
             atoms=[len(problem.left), len(problem.right)], status=z.status, reason=z.reason,
             geometric_pairs=len(z.probes), fixed_systems=sum(t.lift is not None for t in z.probes),
             orbit_counts=[count(b.space) for b in z.bands], count=expected)
    if z.status == 'COMPLETE':
        a.update(kernel=z.kernel.count, image_rank=len(z.image),
                 orbit_images=[pi for y, pi in z.image], baseline=z.baseline,
                 verified_rows_at_least=1+len(z.family.basis))
        if detail:
            coupling, scalars = z.transport
            a.update(origin=z.origin, raw_transport=[(i, j, str(w), u)
                     for (i, j, w), u in zip(coupling.entries, scalars, strict=True)],
                     kernel_basis=z.kernel.basis, image_lifts=[y for y, pi in z.image])
    elif z.family is not None:
        a.update(obstruction=z.family.obstruction)
    if compare:
        forest = c.forests()
        check(forest.is_complete and same(z.family, forest.repairs), 'forest mismatch')
        a.update(forest_checks=forest.support_checks, forest_pieces=len(forest.pieces))
        if c.n == 6 and c.left == c.right:
            matched = c.matchings()
            check(matched.complete and same(z.family, matched.space), 'class matching mismatch')
            check(sum(s.certificate.space.count != 0 for s in matched.components)
                  == (c.prime**len(z.image) if expected else 0), 'image size mismatch')
            a.update(matching_checks=len(matched.components))
    if c.n == 2:
        oracle = row_oracle(problem, seed, c.m)
        check(set(points(problem, seed, c.m, z.family)) == oracle, 'BRC row mismatch')
        a.update(brc_candidates=c.prime**3)
    return a


def grid():
    # A genuinely six-axis example, not identical repeated 2 by 2 blocks.
    terms = []
    for t in range(3):
        for s in range(3):
            raw = [[int(i == j)*(1+i % 2) for j in range(6)] for i in range(6)]
            raw[0][1] = 3*t
            raw[2][3] = 3*s
            terms.append((0, 0, F(1, 9), Affine(raw, Z), 1))
    c = Case.paired(ControlPacket.from_edges(1, 0, 1, terms), 3)
    x = tuple(int(i == 1) for i in range(36))
    a = record(c, 3**19, supplied=x, compare=False, detail=True)
    check(a['geometric_pairs'] == 17 and a['image_rank'] == 2 and a['kernel'] == 3**17,
          'bad grid image')
    a.update(unrun_matching_candidates=factorial(9),
             unrun_forest_checks=sum(comb(81, j) for j in range(9, 18)))
    return a


def incompatible(n):
    a, b, d = V, U, ((2, 3), (0, 1))
    src, dst = (packet([(a, F(1, 2), 1), (x, F(1, 2), 1)]) for x in (b, d))
    c = Case.paired(src, 3, n=n, right=dst)
    r = record(c, 0)
    check(r['reason'] == 'joint affine obstruction' and all(r['orbit_counts']),
          'failed obstruction')
    return r


def limits():
    c = Case.paired(odd(), 3, n=2)
    x = (0, 1, 0, 0)
    z = solve(c, pair_limit=4, supplied=x)
    check(z.verify() and z.pending is not None and z.status == 'PAIR_LIMIT', 'lost prefix')
    full = solve(c, pair_limit=5, supplied=x)
    check(full.status == 'COMPLETE' and full.verify() and full.origin == x, 'repair anchor')
    for bad in (lambda: replace(z, pending=None).verify(),
                lambda: replace(full, image=()).verify(),
                lambda: solve(c, supplied=(0, 0, 1, 0))):
        try:
            bad()
        except ValueError:
            pass
        else:
            raise ValueError('altered proof or invalid repair')
    return dict(limit=z.pair_limit, tested=len(z.probes), pending=z.pending, retained=z.supplied,
                resumed_with_5=count(full.family), rejected_mutations=3)


if __name__ == '__main__':
    outcomes = {name: record(c, expected, detail=(name == 'wl_ternary'))
                for name, (c, expected) in aligned().items()}
    for name, c, size in (('pair_duplicate', Case.paired(dup(), 2, n=2, right=dup(F(1, 4))), 8),
                          ('odd5', Case.paired(odd(5), 5, n=2), 25)):
        outcomes[name] = record(c, size, compare=name != 'odd5')
    outcomes.update(incompatible_6=incompatible(6), incompatible_2=incompatible(2),
                    grid=grid(), limits=limits())
    print(json.dumps(outcomes, indent=2, sort_keys=True))
