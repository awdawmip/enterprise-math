"""Finite controls for the global selector, including a nonzero centered-loss experiment."""
from collections import Counter, defaultdict
from fractions import Fraction as F
from importlib.util import module_from_spec, spec_from_file_location
from itertools import islice, product
from math import prod
from pathlib import Path
import json

import sympy as sp

if not __debug__:
    raise RuntimeError("Run without -O.")

spec = spec_from_file_location("x6cm_selector", Path(__file__).with_name("selector.py"))
s = module_from_spec(spec)
spec.loader.exec_module(s)


PRIMES = (5, 11, 17)
STARTS = (65, 68, 78, 80, 85, 88, 90, 96, 99, 102, 104, 110, 117, 120)


def arithmetic():
    for n in range(1, 1025):
        assert s.factors(n) == tuple(sorted(sp.factorint(n).items()))
    assert s.factors(2**95*3**107*23**5) == ((2, 95), (3, 107), (23, 5))
    for p in map(int, sp.primerange(2, 150)):
        assert s.degree(p) == s.c.residue_degree(p)
        assert s.prime_ideal(p) == s.c.prime_ideal(p)
        for r in (0, 1):
            A, B, U, Q, _ = s.flags.block(p, r)
            assert (A, A.inv(), U, Q) == s.block_data(p, r)
            assert B == s.power(p, r+1)
    for p in (2, 3, 5):
        for f in range(1, 7):
            assert list(s.projective(p, f)) == list(s.balls.projective(p, f))
    # A naive cartesian product here can exceed the maximum Python sequence length.
    assert list(islice(s.projective(2**127-1, 6), 3)) == [(1, 0, 0, 0, 0, a) for a in range(3)]


def prefix():
    steps = list(islice(s.selection(), 8))
    assert [e["first_index"] for e in steps] == [5, 11, 17, 19, 23, 31, 37, 41]
    mass = F(1)
    for t, item in enumerate(steps, 1):
        p, r = item["key"]
        g = item["good"]
        assert r == 0 and s.c.residue_degree(p) > 1
        if p in (17, 19, 31):
            reference, _ = s.balls.good_complement(p)
            assert reference == s.forbidden((p, 0))
        mass /= g
        assert mass == F(item["mass"])
        K = item["K"]
        limit = mass*F(1, 2**(t+2))
        assert s.tail(K) <= limit and (K == 1 or s.tail(K-1) > limit)
        assert all(2**(k+1) <= k**120 for k in range(2, K+1))
        assert item["minimum"] == 0
        assert item["seed"] == next(s.choices(item["key"]))
        for field in ("mass", "minimum"):
            item[field] = str(item[field])
    assert all(2**(k+1) <= k**120 for k in range(2, 1231))
    assert 2**1232 > 1231**120
    selected = {n: s.selected_lattice(n) for n in (2, 3, 13, 16, 32, 85, 187, 416, 25194)}
    for n in (2, 3, 13, 16, 32, 416):
        assert selected[n] == s.base.lattice(n)
    assert s.flags.intersect(selected[2], selected[85]) == s.selected_lattice(170)
    assert s.flags.intersect(selected[85], selected[187]) == s.selected_lattice(5*11*17)
    return dict(prefix=steps, initial_zero_through=1230,
                tested_hnfs={n: s.c.imat(A) for n, A in selected.items()})


def axis_mask(p, seed):
    Q = s.flags.block(p, 0)[3]
    return s.balls.mask([int(x) % p for x in sp.Matrix([seed])*Q])


def axis_tables():
    tables, orders = {}, {}
    for p in PRIMES:
        Q = s.flags.block(p, 0)[3]
        if p == 17:
            assert Q == sp.eye(6)
            rejected, _ = s.balls.good_complement(p)
            tables[p] = {b: n for b, n in s.balls.support_table(p, rejected).items() if n}
        else:
            q = s.c.imat(Q)
            rows = [(seed, s.balls.mask([s.balls.dot(seed, col) % p for col in zip(*q)]))
                    for seed in s.balls.projective(p, len(q))]
            tables[p] = Counter(b for _, b in rows)
            orders[p] = rows
        assert sum(tables[p].values()) == s.good_size((p, 0))
    return tables, orders


def rules(u):
    # Every admissible vector in these controls is a signed coordinate vector.
    assert 64*u*3 < 8
    out = []
    for n in STARTS:
        keys = tuple(i for i, p in enumerate(PRIMES) if n % p == 0)
        D = n//prod(PRIMES[i] for i in keys)
        assert all(D % p for p in PRIMES)
        bits = 0
        for b in (1, 2, 3):
            if 1 < 64*u*b:
                inv = s.base.lattice(D*b).inv()
                bits |= sum(1 << j for j in range(6) if s.c.integral(inv[:, j]))
        if bits:
            out.append((n, bits, keys))
    return out


def tables_check(u, tables, orders):
    def observed(masks):
        value = 0
        for _, bits, keys in starts:
            passing = bits
            for j in keys:
                passing &= masks[j]
            value += bool(passing)
        return value

    starts = rules(u)
    complete = prod(sum(t.values()) for t in tables.values())
    assert complete == 783644550570
    selected = {p: next(s.choices((p, 0))) for p in PRIMES}
    selected_masks = {p: axis_mask(p, seed) for p, seed in selected.items()}
    cases = ((), (5,), (5, 11), (5, 11, 17), (11,), (17,))
    frequencies = {case: Counter() for case in cases}
    for mask in product(*(tables[p] for p in PRIMES)):
        value = observed(mask)
        for case in cases:
            if all(mask[PRIMES.index(p)] == selected_masks[p] for p in case):
                weight = prod(tables[p][m] for p, m in zip(PRIMES, mask) if p not in case)
                frequencies[case][mask[:2], value] += weight
    assert sum(frequencies[()].values()) == complete
    C = s.count_poly(6, 3, u, STARTS)
    out = {}
    for y in (5, 11):
        size = 1 if y == 5 else 2
        split = defaultdict(Counter)
        for (mask, value), mass in frequencies[()].items():
            split[mask[:size]][value] += mass
        centers = {h: F(sum(t*n for t, n in counts.items()), sum(counts.values()))
                   for h, counts in split.items()}
        loss = s.square_deviation(C, y)
        checks = []
        for case in cases:
            current = {(p, 0): selected[p] for p in case}
            counts = frequencies[case]
            denominator = sum(counts.values())
            direct_mean = F(sum(t*n for (_, t), n in counts.items()), denominator)
            direct_loss = sum(n*(t-centers[h[:size]])**2 for (h, t), n in counts.items())/denominator
            assert direct_mean == s.mean(C, current)
            assert direct_loss == s.mean(loss, current)
            checks.append(dict(extra_fixed=case, mean=str(direct_mean), loss=str(direct_loss)))
        # Independently optimize over all good p=5 seeds in this finite test.
        vals = defaultdict(F)
        for (h, t), n in frequencies[()].items():
            vals[h[0]] += n*(t-centers[h[:size]])**2
        best_seed, best_mask = min(orders[5], key=lambda pair: vals[pair[1]]/tables[5][pair[1]])
        optimum = vals[best_mask]/tables[5][best_mask]/(complete//s.good_size((5, 0)))
        assert s.best_choice(loss, {}, (5, 0)) == (best_seed, optimum)
        out[y] = dict(center_classes=len(centers), square_terms=len(loss), checks=checks,
                      first_minimizer=best_seed, optimal_test_value=str(optimum))
    return dict(u=str(u), possible_starts=starts, table_count=complete,
                count_terms=len(C), cutoffs=out)


def larger():
    count = s.count_poly(14, 10, F(1, 512), [25194])
    prefix = {(5, 0): (1, 0, 0, 0, 0, 0)}
    p = s.mean(count, prefix)
    reference = s.SOURCE.with_name("verification.json")
    raw = reference.read_bytes()
    assert s.sha256(raw).hexdigest() == "3b47fa42361a2026a9ebb859f83d6eda9a080c47960daca9dac1f19c496f8860"
    assert p == F(json.loads(raw)["actual"]["exact_union"])
    centered = s.square_deviation(count, 13)
    assert s.mean(centered, prefix) == p*(1-p)
    return dict(N=25194, B=10, u="1/512", count_terms=len(count), loss_terms=len(centered),
                mean=str(p), variance=str(p*(1-p)))


def main():
    arithmetic()
    tables, orders = axis_tables()
    report = dict(prior=s.base.PINS,
                  locks=s.base.locks(), controls=prefix(),
                  mixed=[tables_check(u, tables, orders) for u in (F(1, 64), F(1, 32))],
                  starts=STARTS, shared_reference=larger())
    print(json.dumps(report, sort_keys=True, indent=2))


if __name__ == "__main__":
    main()
