"""Separate exact audit of every tested candidate on the complete 61 modes.

The timed production code never calls this module. Only aggregate counts leave
this process. Nonterminal raw packets are inspected before the next draw.
"""
from collections import Counter
from fractions import Fraction as F
import json
from math import isqrt
from pathlib import Path
import sys

from host import CASES, Host, equal


def top(st, key, *values):
    st[key] = max(st[key], *values)


def full_modes(rep, row, e0):
    # Reconstruct all 61 signed integers at one common power of two.
    x = rep.decode(row)
    assert x.e >= e0 and len(x.n) == 61
    return [u << (x.e - e0) for u in x.n]


def check_pair(witness, first, mass, e0, K, limit, g2, st):
    """Reconstruct the four closed corners and the true unscaled distance."""
    i, j, k, z, c = witness
    assert (i, j) in ((0, 1), (0, 13), (1, 13))
    n = first.n
    x, y = abs(n[i]), abs(n[j])
    s = max(abs(v).bit_length() for v in n) - K
    assert s > 0 and k == max(0, s-8)
    p, q = x // 2**s, y // 2**s
    X, Y = x // 2**k, y // 2**k
    if j == 13:
        assert i == int(abs(n[1]) // 2**s > abs(n[0]) // 2**s)
    mult = 6 if j == 13 else 1
    assert c == p*p + mult*q*q and c > 0
    wide = int(k > 0)
    corners = [a*q - b*p for a in (X, X+wide) for b in (Y, Y+wide)]
    assert z == max(0, min(corners), -max(corners)) and z > 0
    off = 2*(first.e-e0)
    L = F(mult * z*z << (off+2*k), c)
    exact_pair = F(mult*(x*q-y*p)**2 << off, c)
    assert limit < L <= exact_pair <= mass*g2
    U = int((limit*65536) / (1 << (off+2*k))) + 1
    assert (mult*z*z << 16) >= U*c
    top(st, 'max_witness_pair_integer_bits', *(
        v.bit_length() for v in (p, q, X, Y, z, c, U*c, mult*z*z << 16)))
    st['pair_witnesses_with_unread_tail'] += bool(k)
    st['pair_witnesses'] += 1


def check_field(h, e, hist, raw, left, supplied, reference, tested, st):
    from rp11_closed.engine import toward
    equal(reference, tested, st)
    out, balance, cert = tested
    assert list(raw) == list(out) == list(reference[0])
    e0 = min(v.e for v in raw.values())
    scale = F(2)**(2*e0)
    xs = [full_modes(h.rep, z, e0) for z in raw.values()]
    prefix = [0]
    for x in xs:
        prefix.append(prefix[-1] + sum(u*u for u in x))
    mass = prefix[-1]
    assert scale*mass == cert['A']
    if supplied is not None:
        assert scale*mass == supplied
    st['fields'] += 1
    st['returned_rows'] += len(raw)
    if len(hist) == e.program.t:
        assert cert['terminal'] and out == raw and balance == left
        st['terminal'] += 1
        return
    assert cert['h'] == hist and cert['before_ticks'] == left
    allow = (left // (e.program.t - len(hist)) if e.policy == 'carry' else
             e.ticks // (e.program.t - 1))
    allow = min(allow, left)
    assert cert['allow_ticks'] == allow
    bound = e.epsilon * allow / e.ticks
    assert bound == cert['allowance']
    limit = bound*bound*mass
    upper = int(65536 * limit) + 1
    top(st, 'max_threshold_integer_bits', upper.bit_length(),
        (mass * (bound*bound).numerator << 16).bit_length(),
        (bound*bound).denominator.bit_length())
    ref_attempts = reference[2]['candidates']
    attempts = cert['candidates']
    assert tuple(t['cap'] for t in attempts) == e.caps[:len(attempts)]
    st['candidates'] += len(attempts)
    expect = None
    for u, (a, old) in enumerate(zip(attempts, ref_attempts, strict=True)):
        K = a['cap']
        quant = {w: toward(z, K) for w, z in raw.items()}
        C = J = 0
        witness = a.get('guard_prefix')
        for m, (x, v) in enumerate(zip(xs, quant.values()), 1):
            y = full_modes(h.rep, v, e0)
            C += sum(t*t for t in y)
            J += sum(b*t for b, t in zip(x, y))
            if witness and m == witness[0]:
                assert witness == (m, len(raw), prefix[m], C, J, mass)
                L = (prefix[m]*C - J*J) << 16
                R = C*upper
                assert L >= R and L > 65536*C*limit
                st['prefix_witnesses'] += 1
                top(st, 'max_witness_prefix_integer_bits',
                    *(v.bit_length() for v in (C, J, mass, prefix[m]*C, J*J, L, R)))
        g2 = 1 - F(J*J, mass*C)
        assert g2 == old['gamma2']
        assert a['passed'] == (g2 <= bound**2)
        st['audited_candidate_rows'] += len(xs)
        if 'guard_pair' in a:
            check_pair(a['guard_pair'], next(iter(raw.values())), mass,
                       e0, K, limit, g2, st)
        if a['passed']:
            assert u+1 == len(attempts) and not cert['fallback']
            expect = K, quant, C, J, g2
            st['threshold_ties'] += g2 == bound**2 and bound > 0
        elif 'gamma2' in a:
            st['complete_failures'] += 1
    if expect is None:
        assert cert['fallback'] and len(attempts) == len(e.caps)
        st['fallbacks'] += 1
        expect = None, raw, mass, mass, F()
    cap, selected, C, J, g2 = expect
    assert cap == cert['cap'] and selected == out
    assert (cert['C'], cert['J'], cert['gamma2']) == (C*scale, J*scale, g2)
    assert cert['error2'] == (mass + C - 2*J)*scale
    n = cert['charge_ticks']
    credit = e.epsilon / e.ticks
    assert 0 <= n <= allow and (credit*n)**2 >= g2
    assert n == 0 or (credit*(n-1))**2 < g2
    assert n*credit == cert['charged_error']
    assert balance == left - n == cert['after_ticks']


def audited(h, st, replace=False):
    class Checked(h.classes['guard']):
        def finish_budget(self, hist, raw, remaining, A=None):
            vals = super().finish_budget(hist, raw, remaining, A)
            ref = self.base.finish_budget(hist, raw, remaining, A)
            check_field(h, self, hist, raw, remaining, A, ref, vals, st)
            if replace:
                # Only inside inherited safety(), which expects exact old keys.
                return vals[0], vals[1], ref[2]
            return vals

        def __init__(self, *a, **kw):
            super().__init__(*a, **kw)
            self.base = h.classes['host'](*a, **kw)
    return Checked


def inherited(h):
    from rp15_fused import verify
    original = verify.make
    count = Counter()
    cls = audited(h, count, replace=True)

    def make(case, method, bank, rep, *a, **kw):
        if method != 'fused':
            return original(case, method, bank, rep, *a, **kw)
        return cls(h.run.make_program(tuple(case), bank), bank, rep, *a, **kw)

    verify.make = make
    try:
        safe = verify.safety(h.bank, h.rep)
    finally:
        verify.make = original
    assert count['fields'] == safe['same_target_interface_fields'] == 256
    count['bad_initializations'] = len(safe['named_safety_checks'])
    count['nonmonotone_core_calls'] = safe['nonmonotone']['positive_core_calls']
    assert count['guard_pair'] == count['pair_witnesses']
    return dict(count)


def stress(h):
    from rp11_closed.engine import canonical
    tally = Counter()
    check = audited(h, tally)
    case = CASES[0]
    for policy in ('carry', 'uniform'):
        e = h.make(case, check, policy=policy, epsilon=F(1, 1000), caps=(4, 6))
        for width in (17, 257, 2049):
            for step in (-769, 0, 769):
                rows = {}
                for w in range(1, 5):
                    lead = (1 << (width - 1))
                    vals = [((-1)**(i+w))*((lead + 3*i + w) if i % 4 != 3
                                           else lead//16 - 1) for i in range(18)]
                    rows[w] = canonical(tuple(vals), (w-2)*step)
                for hist in ((0,), (1,)*15, (0,)*16):
                    for left in (0, 1, e.ticks // 3, e.ticks):
                        e.finish_budget(hist, rows, left)
    # A nonzero rational tie. (1295,72,1297) is a primitive Pythagorean
    # triple, and the smaller coordinate vanishes at K=4.
    for step in (-769, 0, 769):
        rows = {1: canonical((1295, -72)+(0,)*16, 0),
                2: canonical((-1295, 72)+(0,)*16, step)}
        for d in (-1, 0, 1):
            eps = F(72, 1297) + F(d, 1 << 128)
            e = h.make(case, check, policy='carry', epsilon=eps, caps=(4,))
            _, _, cert = e.finish_budget((0,)*15, rows, e.ticks)
            assert cert['fallback'] == (d < 0)
            tally['bracket_fields'] += 1
    assert tally['threshold_ties'] >= 3
    return dict(tally)


def micro(h):
    samples = h.packets()
    tally = Counter()
    cls = audited(h, tally)
    engines = {case: h.make(case, cls) for case in CASES}
    for case, _, hist, rows, left, mass, inherited_ref in samples:
        got = engines[case].finish_budget(hist, rows, left, mass)
        equal(inherited_ref, got, Counter())
    assert tally['guard_pair'] == tally['pair_witnesses']
    assert tally['guard_prefix'] == tally['prefix_witnesses']
    return dict(tally)


def law(h, params):
    N, a, t, policy, eps = params
    tally = Counter()
    e = h.make((N, a, t), audited(h, tally), policy=policy, epsilon=F(eps))
    base = e.base
    probs = [F()] * (1 << t)
    charges = [F()] * (1 << t)
    records = iter(h.load(f'REPLAY_BRANCHES_{N}.json.gz'))

    def walk(hist, field, budget, prob):
        if len(hist) == t:
            leaf = sum(b << k for k, b in enumerate(hist))
            probs[leaf] = prob
            charges[leaf] = e.epsilon * (e.ticks - budget) / e.ticks
            tally['reachable_leaves'] += 1
            return
        arms, weights, total = e.prepare(hist, field)
        ref = base.prepare(hist, field)
        assert ref == (arms, weights, total)
        assert all(list(old) == list(new) for old, new in zip(ref[0], arms))
        assert sum(weights) == total
        for b in (0, 1):
            if not weights[b]:
                continue
            child_hist = hist + (b,)
            p = prob * weights[b] / total
            out, left, cert = e.finish_budget(child_hist, arms[b], budget, weights[b])
            frozen = next(records)
            assert frozen['h'] == list(child_hist) and F(frozen['probability']) == p
            # Only the old complete scores are compared to frozen certificates.
            old = h.classes['host'].finish_budget(
                shadow, child_hist, arms[b], budget, weights[b])[2]
            assert h.run.encode(old) == frozen['certificate']
            equal(old, cert, Counter())
            walk(child_hist, out, left, p)

    shadow = h.make((N, a, t), h.classes['host'], policy=policy, epsilon=F(eps))
    walk((), {1: e.one}, e.ticks, F(1))
    assert e.stats == base.stats and e.counts == base.counts
    assert next(records, None) is None and sum(probs) == 1
    assert h.run.encode(probs) == h.load(f'REPLAY_LAW_{N}.json.gz')
    suffix = '01' if F(eps) == F(1, 100) else '001'
    p14 = h.path.parents[1] / 'rp14_budget' / 'evidence'
    prior = h.run.load(p14 / f'LAW_{N}_{policy}{suffix}.json.gz')
    assert h.run.encode(charges) == prior['leafcharges']
    tally['terminal_slots'] = len(probs)
    assert tally['pair_witnesses'] == tally['guard_pair']
    assert tally['prefix_witnesses'] == tally['guard_prefix']
    return dict(counts=dict(tally), production=dict(e.performance),
                original=dict(base.performance))


def solves(h):
    report = {}
    for i, case in enumerate(CASES):
        frozen = h.load(f'SOLVES_{case[0]}_r0_fused.json.gz')
        for group, seeds in (('inherited', h.seeds(i)[:8]), ('new', h.seeds(i)[8:])):
            tally = Counter()
            cls = audited(h, tally)
            for index, seed in enumerate(seeds):
                ref, _ = h.solve(case, seed, h.classes['host'])
                got, _ = h.solve(case, seed, cls)
                equal(ref, got, Counter())
                if group == 'inherited':
                    assert h.run.encode(ref) == frozen[index]['result']
                assert len(got['outputs']) <= h.run.PLAN['max_outputs']
                tally['solves'] += 1
                tally['successes'] += got['success']
                tally['outputs'] += len(got['outputs'])
                tally['rng_requests'] += len(got['rng_requests'])
            assert tally['pair_witnesses'] == tally['guard_pair']
            assert tally['prefix_witnesses'] == tally['guard_prefix']
            report[str(case[0]) + '_' + group] = dict(tally)
            print(case[0], group, 'checked', file=sys.stderr, flush=True)
    return report


def main(root):
    h = Host(root)
    h.build()
    result = {'checked_files': h.pins, 'build_calls': h.calls_at_build}
    for fn in (inherited, stress, micro):
        result[fn.__name__] = fn(h)
        print(fn.__name__, result[fn.__name__]['fields'], 'checked', file=sys.stderr, flush=True)
    result['solves'] = solves(h)
    for params in h.run.PLAN['diagnostics']:
        result['law_' + str(params[0])] = law(h, params)
        print('law', params[0], 'checked', file=sys.stderr, flush=True)
    result['core_calls'] = len(h.run.CALLS)
    return result


if __name__ == '__main__':
    if len(sys.argv) != 2:
        raise SystemExit('usage: python3 -B -S audit.py /external/verified/RP14_Run')
    print(json.dumps(main(Path(sys.argv[1])), indent=2, sort_keys=True))
