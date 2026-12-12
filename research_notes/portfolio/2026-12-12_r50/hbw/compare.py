"""Pointwise and affine-subspace comparisons of the two *unmodified* APIs."""
import json
from dataclasses import replace

from carrier import (Case, F, I, J, S, U, V, block, count, dup, odd, packet, same,
                     split_wl, split_wm, subset, swap, toggle, wl, wm, check, row_oracle)


def aligned():
    return {
        'wl_swap': (Case.paired(swap(), 2, S), 2**35),
        'wl_swap_bias': (Case.paired(swap(True), 2, S), 0),
        'wl_ternary': (Case.paired(odd(), 3), 3**18),
        'wl_ternary_bias': (Case.paired(odd(3, True), 3), 3**17),
        'wl_split_k2_m1': (Case.paired(split_wl(), 2, J), 2**17),
        'wl_split_k2_m2': (Case.paired(split_wl(), 2, J, 2), 0),
        'wm_split_k2_m1': (Case.paired(split_wm(), 2, J), 2**17),
        'wm_split_k2_m2': (Case.paired(split_wm(), 2, J, 2), 0),
        'wm_toggle2': (Case.paired(toggle(), 2), 2**27),
        'wm_toggle2_bias': (Case.paired(toggle(2, True), 2), 2**26),
        'wm_toggle3': (Case.paired(toggle(3), 3), 3**27),
        'duplicate_self': (Case.paired(dup(), 2), 2**35),
        'multiplicity': (Case.paired(packet([(U, F(1, 4), 2), (V, F(1, 2), 1)],
                                             offset=(1, 2, 3, 4, 5, 6)), 2, J), 2**17),
    }


def common(c, expected):
    a, b = c.forests(), c.matchings()
    check(a.verify() and b.verify() and a.is_complete and b.complete, 'unverified')
    check(same(a.repairs, b.space), 'different affine point sets')
    check(count(a.repairs) == count(b.space) == expected, 'count')
    # Restrict *all* equations in the full X6 chart, then compare both small sets.
    small = replace(c, n=2, frame=tuple(row[:2] for row in c.frame[:2]))
    f = small.forests()
    check(f.verify() and f.is_complete, 'forest certificate')
    oracle = row_oracle(f.problem, f.seed_frame, c.m)
    check(set(f.all_frames()) == oracle, 'block / BRC')
    embedded = set()
    for v in oracle:
        big = block(v)
        step = c.prime**(c.m + b.seed.guard)
        x = tuple((big[i][j]-b.seed.frame[i][j]) / step for i in range(6) for j in range(6))
        check(all(t.denominator == 1 for t in x), 'frame chart')
        from carrier import contains
        check(contains(b.space, x), 'block to full')
        embedded.add(big)
    if b.space:
        from carrier import solve_modular_linear
        rows = list(b.space.coefficients)
        rhs = list(b.space.rhs)
        for i in range(6):
            for j in range(6):
                row = [0]*36
                row[6*i+j] += 1
                if i//2 == j//2:
                    row[6*(i % 2)+(j % 2)] -= 1
                rows.append(row)
                rhs.append(0)
        restricted = solve_modular_linear(rows, rhs, c.prime)
        check(restricted.verify() and restricted.count == len(embedded), 'full to block')
    return dict(digest=b.seed.packet_digest, guard=b.seed.guard, p=c.prime, m=c.m,
                atoms=len(a.problem.left), refined_classes=len(b.classes),
                forest_checks=a.support_checks, forest_counts=[p.lift.space.count for p in a.pieces],
                matching_counts=[p.certificate.space.count for p in b.components],
                status=b.status, full=count(b.space), block=len(oracle), block_checked=c.prime**3)


def prefixes():
    c = Case.paired(odd(), 3)
    full = c.matchings().space
    out = {}
    for k in (0, 1, 4, 30, 80):
        a, b = c.forests(k), c.matchings(k)
        check(a.verify() and b.verify(), 'prefix verification')
        check(subset(a.repairs, full) and subset(b.space, full), 'unsafe prefix')
        out[k] = [a.status, a.certified_frame_count, b.status, b.certified_count]
    check(out[4] == ['SUPPORT_LIMIT', 0, 'MATCHING_LIMIT', 3**18], 'prefix boundary')
    return out


def boundary():
    cases = dict(
        zero_duration=packet([(I, 1, 1)], duration=0),
        submass=packet([(I, F(1, 2), 1)]),
        rational_offset=packet([(I, 1, 1)], offset=(F(1, 2), 0, 0, 0, 0, 0)))
    out = {}
    for name, model in cases.items():
        c = Case.paired(model, 2)
        a = c.forests()
        check(a.is_complete and a.verify() and a.certified_frame_count == 2**35, 'WL guard')
        try:
            c.matchings()
        except ValueError as exc:
            out[name] = str(exc)
        else:
            raise ValueError('WM accepted an out-of-domain packet')
    c = Case.paired(dup(), 2, n=2, right=dup(F(1, 4)))
    pair = c.forests()
    check(pair.verify() and pair.is_complete and len(pair.pieces) == 2 and
          sum(s.lift.space.count for s in pair.pieces) == 16 and pair.certified_frame_count == 8,
          'two-packet overlap')
    check(set(pair.all_frames()) == row_oracle(pair.problem, pair.seed_frame, 1), 'pair oracle')
    # Port signatures cannot be pooled even when the masses and the germ set agree.
    from carrier import Affine, ControlPacket, Z
    a, b = (block(x) for x in (U, V))
    port = ControlPacket.from_edges(2, 0, 1, [(0, 0, F(1, 2), Affine(a, Z), 1),
                                             (0, 1, F(1, 2), Affine(b, Z), 1),
                                             (1, 1, 1, Affine.identity(6), 1)])
    p = wl.WeightedLiftProblem.from_control_packets(port, port, 2)
    check(not p.row_certificate(block(J), 1), 'pooling target ports')
    try:
        wm.weighted_lift_seed(port, block(J), 2, 1)
    except ValueError as exc:
        out['port_swapping'] = str(exc)
    else:
        raise ValueError('WM failed to check ports')
    return dict(rejected=out, pair_block_count=8, pair_forest_sum=16)


if __name__ == '__main__':
    print(json.dumps(dict(aligned={k: common(*v) for k, v in aligned().items()},
                          budgets=prefixes(), boundaries=boundary()), sort_keys=True, indent=2))
