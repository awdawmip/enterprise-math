"""Finite audits of the inequalities, joint panels and exceptional stationary prefixes.

The universal proof is in blocks.md and elimination.md. These checks use projected
forests and supersets of local possibilities. They do not enumerate 13-state machines.
"""
from collections import Counter
from itertools import product
from typing import NamedTuple
import json

if not __debug__:
    raise RuntimeError('Use ordinary Python without -O')


def subsets(universe):
    return [set(x for i, x in enumerate(universe) if (m >> i) & 1) for m in range(1 << len(universe))]


def panel(rows, probes):
    codes = {tuple((bool(m & g), bool(i & g)) for g in probes) for m, i in rows}
    assert len(codes) == len(rows)


def forests(labels):
    """Reflexive ancestor projections after deleting all unnamed vertices."""
    for targets in product([None, *labels], repeat=len(labels)):
        parent = dict(zip(labels, targets))
        paths = {}
        for z in labels:
            acc = set()
            x = z
            while x is not None and x not in acc:
                acc.add(x)
                x = parent[x]
            if x is not None:
                break
            paths[z] = acc
        else:
            yield parent, paths


def sizes():
    histogram = Counter()
    cases = []
    for alpha, beta, gamma, delta in product(range(1, 4), range(1, 4), range(2, 5), range(2, 5)):
        e, d = 5 + alpha + gamma, 5 + beta + delta
        n = 27 - e - d
        if e > 10 or d > 10 or n < 8 or gamma < beta:
            continue
        if alpha <= 2 and beta <= 2:
            section = '2'
        elif beta == 3:
            assert (alpha, gamma, delta, n, e, d) == (1, 3, 2, 8, 9, 10)
            section = '4'
        elif alpha == 3 and beta == 2:
            assert (gamma, delta, n, e, d) == (2, 2, 8, 10, 9)
            section = '3.2'
        else:
            assert (alpha, beta, gamma) == (3, 1, 2)
            section = '3.1'
        histogram[section] += 1
        cases.append(dict(abgd=[alpha, beta, gamma, delta], ned=[n, e, d], section=section))
    assert sum(histogram.values()) == 25
    return dict(per_section=histogram, cases=cases)


def e10(alpha):
    # D01 gives {d}. With three J labels, N11 and D11 give {j} and {k}.
    # Project to J,t,p1. Ancestors of t omit p1. So do all L(j).
    jset = ['d', 'j', 'k'][:alpha]
    masks = subsets(jset + ['t', 'p1'])
    probes = [{'p1', 't'}, {'d'}]
    if alpha == 3:
        probes += [{'j'}, {'k'}]
    count = Counter()
    for par, p in forests(jset + ['t']):
        a = par['t']
        if a not in jset or 'd' not in p['t']:
            continue
        count['forests'] += 1
        possible = []
        for j in jset:
            valid = [m for m in masks if j in m]
            if j == 'd':
                valid = [m for m in valid if 't' in m]
            elif alpha == 2:
                # One-question separability and X_d containing t rule out
                # both t and d from any other physical X_j (section 2).
                valid = [m for m in valid if not m & {'d', 't'}]
            possible.append(valid)
        for ms in product(*possible):
            x = dict(zip(jset, ms))
            rows = [(x[j], p[j]) for j in jset] + [(x[a] | {'t'}, p['t'])]
            panel(rows, probes)
            count['profiles_checked'] += 1
    assert count['profiles_checked']
    return count


def d10():
    count = Counter()
    # Section 1, z*=u. Probes {q,u} and {r} have no exit labels.
    for a, b in product(subsets(['q', 'u']), repeat=2):
        rows = [(set(), a | {'q'}), (set(), b | {'r', 'q'}),
                ({'u'}, b | {'r', 'q', 'u'})]
        panel(rows, [{'q', 'u'}, {'r'}])
        count['u_to_c'] += 1
    # Section 1, z*=p1 and phi(p1)=c.
    for a, b in product(subsets(['t1', 'p1']), repeat=2):
        rows = [({'p1', 't1'}, a | {'q'}), (set(), b | {'q'}),
                ({'p1'}, b | {'q', 'p1'})]
        panel(rows, [{'q', 'p1'}, {'t1'}])
        count['p1_to_c'] += 1
    # Section 1, z*=p1 and phi(p1)=t1.
    for first, other, internal in product(subsets(['t']), subsets(['t']), subsets(['p1', 't', 't1'])):
        phys = first | {'p1', 't1'}
        rows = [(phys, {'t1'}), (phys, {'p1', 't1'}), (other, internal)]
        panel(rows, [{'p1', 't'}, {'t1'}])
        count['p1_to_t1'] += 1
    return count


def one_base():
    # Section 3.1. Check the two binary internal-bit tests for every
    # projection of a possible ancestor forest onto b, x, p1, t1.
    count = Counter()
    for par, p in forests(['b', 'x', 'p1', 't1']):
        if par['t1'] != 'p1' or 'b' not in p['p1']:
            continue
        if 'p1' in p['x']:
            g = {'x', 't1'}
            assert bool(g & p['t1']) != bool(g & p['p1'])
            case = 'shared_E01_E11'
        else:
            y = 'b' if 'b' not in p['x'] else 'x'
            g = {'p1', y}
            # b and x are excluded from Y_t1 by the F-hit argument.
            assert not g & {'t1'} and g & {'p1'}
            case = 'shared_D10_E11'
        assert bool(g & p['b']) != bool(g & p['x'])
        count[case] += 1
    assert min(count.values()) > 0 and len(count) == 2
    return count


class Advance(NamedTuple):
    target: str | None
    prefix: tuple


def prefix(x, rules):
    path = []
    while x != 'q' and x not in path:
        path.append(x)
        move = rules[x]
        if move is None:
            break
        step, x = move
        if step:
            return Advance(x, tuple(path))
    return Advance(None, tuple(path))


def prefixes(unknown, known, tset):
    # Unknown sources lie outside T. A public stay into a T vertex or
    # a public advance into a P vertex makes the source a T vertex.
    moves = [None] + [(0, y) for y in sorted({'q'} | set(unknown) | set(known))]
    moves += [(1, y) for y in sorted(tset | {'q', 'u', 'r'})]
    for choices in product(moves, repeat=len(unknown)):
        rules = {x: (1, v) for x, v in known.items()}
        rules.update(zip(unknown, choices))
        yield {x: prefix(x, rules) for x in unknown}


def first(ar, h, f):
    # Code an undefined continuation as N with equal bits. This is
    # sufficient because F omits q even on a stay ending at the pivot.
    result = h[ar.target] if ar.target is not None else 'N00'
    return result[0] + '11' if f.intersection(ar.prefix) else result


def corner_32(b_in_t):
    known = dict(p0='t0', p1='t1', u='r', r='u', d='t')
    h = dict(q='N11', r='N10', u='N01', t='D01', t0='D00', c='D10', t1='D10')
    ts = {'t0', 't1', 't', 'c'}
    unknown = ['j', 'k']
    if b_in_t:
        ts.add('b')
        h['b'] = 'D11'
    else:
        unknown.append('b')
    count = Counter()
    for public in prefixes(unknown, known, ts):
        count['prefix_choices'] += 1
        groups = {x: first(ar, h, {'b'}) for x, ar in public.items()}
        if list(groups.values()).count('N11') != 1 or not set(groups.values()) <= {'N11', 'D11'}:
            continue
        e, = [x for x in groups if groups[x] == 'N11']
        pair = [public[x] for x in groups if groups[x] == 'D11']
        if b_in_t:
            pair.append(Advance('b', ()))
        one, two = pair
        if one.target != two.target:
            continue
        count['matching_common_base'] += 1
        assert e in ('j', 'k')
        assert public[e] == Advance('q', (e,))
        g, = {'j', 'k'} - {e}
        assert set(one.prefix) ^ set(two.prefix) == {g}
    assert count['matching_common_base']
    return count


def corner_4(b_in_t):
    ws = {'t1', 'c', 'other'}
    ts = ws | {'t0', 't'}
    unknown = ['k']
    h = dict(q='N11', u='N01', r='N10', t0='D00', t='D01', t1='D10', c='D10', other='D10')
    if b_in_t:
        ts.add('b')
        h['b'] = 'D11'
    else:
        unknown.append('b')
    count = Counter()
    for z, w, k_hit in product(['p1', 'u'], sorted(ws), [False, True]):
        known = dict(p0='t0', p1='r', u='r', r='u', d='t')
        known[z] = w
        f = {'b', 'k'} if k_hit else {'b'}
        for public in prefixes(unknown, known, ts):
            count['prefix_choices'] += 1
            if not all(first(ar, h, f) == 'D11' for ar in public.values()):
                continue
            b = Advance('b', ()) if b_in_t else public['b']
            k = public['k']
            if b.target != k.target:
                continue
            count['matching_common_base'] += 1
            diff = set(b.prefix) ^ set(k.prefix)
            if 'k' in diff:
                count['k_difference_outside_forest'] += 1
                continue
            assert not b_in_t and 'b' in diff
            assert b.prefix[b.prefix.index('k'):] == k.prefix
            # A common physical set requires b in L(v), forcing v in W.
            if k.target not in ws:
                count['b_absent_from_F_free_path'] += 1
                continue
            # The rest is the no-pivot argument in section 4.
            count['would_force_q_in_F_free_Y'] += 1
    assert count['matching_common_base']
    assert count['would_force_q_in_F_free_Y'] or b_in_t
    return count


def main():
    return dict(coarse_counts=sizes(), e10={a: e10(a) for a in range(1, 4)}, d10=d10(),
                two_pairs=one_base(), section_32={v: corner_32(v == 'T') for v in 'TP'},
                section_4={v: corner_4(v == 'T') for v in 'TP'},
                scope='Audits of local proof steps only. All numbered sections refer to elimination.md.')


if __name__ == '__main__':
    print(json.dumps(main(), sort_keys=True, indent=2))
