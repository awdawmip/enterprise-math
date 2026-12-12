"""Positive BRC translation packets and a permutation-equivariant readout.

The prefix keeps even and odd counts separately. Differences are taken
only in terminal observers. All branch and coefficient arithmetic is exact.
"""
from collections import defaultdict
from fractions import Fraction as F
from hashlib import sha256
from itertools import combinations
import json
from pathlib import Path
import sys

if not __debug__:
    raise RuntimeError("Run with assertions enabled")

HERE = Path(__file__).resolve().parent
SRC = HERE.parents[3] / "src"
PIN = {
    "brc_transport.py": "386f9b955a65aba938b08bf76f21330c612a7e7a396d0c3dd83523bfaaa9d4e7",
    "brc_histogram.py": "256ef167e2aee651c042195522a0013ba619f265f9e4d8fa24f07d3399695a67",
}
for file, expected in PIN.items():
    assert sha256((SRC / "enterprise_math" / file).read_bytes()).hexdigest() == expected
sys.path.insert(0, str(SRC))

from enterprise_math.brc_transport import Affine, EffectHistogram

ZERO = (0,) * 6
IDENTITY = Affine.identity(6)
UNIT = EffectHistogram.unit(6)


def packet(sign):
    return EffectHistogram.from_terms(6, [
        (F(1, 6), Affine(IDENTITY.a, tuple(sign * (k == j) for k in range(6))), 1)
        for j in range(6)])


STEPS = {s: packet(s) for s in (-1, 1)}


def axes(s):
    action = {}
    for weight, affine, count in STEPS[s].entries:
        assert weight == F(1, 6) and count == 1 and affine.a == IDENTITY.a
        i, = [i for i, v in enumerate(affine.b) if v]
        assert affine.b[i] == s and i not in action
        action[i] = int(affine.b[i])
    assert set(action) == set(range(6))
    return tuple(sorted(action.items()))


AXES = {s: axes(s) for s in STEPS}


def advance(table, s):
    """Translation-only, equal-weight specialization of EffectHistogram.then."""
    out = {}
    for x, (even, odd) in table.items():
        for i, dx in AXES[s]:
            y = tuple(sorted((*x[:i], x[i] + dx, *x[i + 1:])))
            v = out.get(y)
            if v is None:
                out[y] = [even, odd]
            else:
                v[0] += even
                v[1] += odd
    return out


def triple(table):
    minus = plus = table
    for _ in range(3):
        minus = advance(minus, -1)
        plus = advance(plus, 1)
    # Y = X - b * (1,...,1), b = number of +++ blocks.
    for x, (even, odd) in plus.items():
        y = tuple(v - 1 for v in x)
        v = minus.get(y)
        if v is None:
            minus[y] = [odd, even]
        else:
            v[0] += odd
            v[1] += even
    return minus


def direct():
    """Exercise the full carrier and verify every pair readout through n=3."""
    count = words = 0
    triples = {}
    for n in range(1, 4):
        for a in range(n + 1):
            r, b = a % 3, a // 3
            E = UNIT
            compressed = {ZERO: [1, 0]}
            signs = [1] * a + [-1] * (n - a)
            for s in signs:
                E = E.then(STEPS[s])
                compressed = advance(compressed, s)
            full = E.evaluate(ZERO)
            observed = defaultdict(int)
            assert sum(z.total_mass for z in full.values()) == 1
            for x, z in full.items():
                assert sum(x) == 2 * a - n and all(t.denominator == 1 for t in x)
                assert z.entries == ((F(1, 6**n), z.count),)
                observed[tuple(sorted(map(int, x)))] += z.count
            assert dict(observed) == {x: c for x, (c, other) in compressed.items() if not other}
            for i, j in combinations(range(6), 2):
                pairs = defaultdict(int)
                for x, z in full.items():
                    y = [int(t) - b for t in x]
                    assert sum(y) == 2 * r - n
                    assert all(6 * v - (2 * a - n) == 6 * u + n - 2 * r for v, u in zip(x, y))
                    pairs[y[i] + y[j]] += (-1 if y[i] % 2 else 1) * z.count
                assert {u: z for u, z in pairs.items() if z} == {-2 * b: (-1)**b * 4**n}
                count += 1
            if n == 3 and a in (0, 3):
                triples[a] = E
            words += 1
    # Keep the latent positive/negative block marker separately.
    half = EffectHistogram.from_terms(6, [(F(1, 2), IDENTITY, 1)])
    mixture = half.then(triples[0].alternatives(triples[3]))
    assert mixture.forget_effects().total_mass == 1
    first = triple({ZERO: [1, 0]})
    scalar = defaultdict(int)
    average = defaultdict(int)
    for a, E in triples.items():
        expected = defaultdict(int)
        for x, z in E.evaluate(ZERO).items():
            y = tuple(sorted(int(u) - a // 3 for u in x))
            expected[y] += z.count
            k = int(x[0]) - a // 3
            scalar[k] += (1 if a == 0 else -1) * z.count
            average[k] += z.count
        assert expected == {y: coeff[a // 3] for y, coeff in first.items() if coeff[a // 3]}
    assert [scalar[k] for k in range(-3, 3)] == [1, 15, -50, 50, -15, -1]
    assert [average[k] for k in range(-3, 3)] == [1, 15, 200, 200, 15, 1]
    return dict(words=words, pair_checks=count, positive_mixture_terms=len(mixture.entries))


def certify(table, m, extra):
    n = 3 * m + extra
    denominator = 432**m * 6**extra
    ev = od = joint = error = 0
    marginal = defaultdict(int)
    parity = [0] * 7
    scale = 2**180
    for y, (even, odd) in table.items():
        assert min(even, odd) >= 0 and even + odd and sum(y) == -n
        ev += even
        od += odd
        diff = even - odd
        joint += abs(diff)
        parity[sum(t % 2 for t in y)] += diff
        for coordinate in y:
            marginal[coordinate] += diff
        error += (diff**2 * scale + even + odd - 1) // (even + odd)
    assert ev == od == denominator // 2
    scalar = sum(map(abs, marginal.values()))
    rho = F(2, 3)**n
    joint_ratio = F(joint, denominator) / rho
    scalar_ratio = F(scalar, 6 * denominator) / rho
    parity_ratio = F(sum(map(abs, parity)), denominator) / rho
    assert parity_ratio == (F(3, 2) if n % 2 else F(9, 4))
    assert joint_ratio >= parity_ratio and 1 <= scalar_ratio <= joint_ratio
    chi_upper = F(error, denominator * scale)
    assert 0 < chi_upper < 1
    lo, hi = 1000, 2251
    while hi - lo > 1:
        mid = (lo + hi) // 2
        if F(mid, 1000)**n * chi_upper < 1:
            lo = mid
        else:
            hi = mid
    assert F(lo, 1000)**n * chi_upper < 1 <= F(lo + 1, 1000)**n * chi_upper
    return dict(n=n, orbits=len(table), denominator=denominator,
                scalar_tv_over_rho=str(scalar_ratio), joint_tv_over_rho=str(joint_ratio),
                parity_tv_over_rho=str(parity_ratio), chi_upper=str(chi_upper),
                certified_testing_base_numerator=lo)


def run():
    receipt = direct()
    table = {ZERO: [1, 0]}
    rows = []
    for m in range(1, 25):
        table = triple(table)
        if m <= 4 or m in (5, 6, 7, 8, 10, 12, 14, 15, 16, 20, 23, 24):
            rows.append(certify(table, m, 0))
            if m <= 3:
                extended = table
                for extra in (1, 2):
                    extended = advance(extended, -1)
                    rows.append(certify(extended, m, extra))
            print("completed", 3 * m, rows[-1]["certified_testing_base_numerator"], file=sys.stderr, flush=True)
    return dict(source_sha256=PIN, checker_sha256=sha256(Path(__file__).read_bytes()).hexdigest(),
                direct=receipt, measurements=rows)


if __name__ == "__main__":
    print(json.dumps(run(), sort_keys=True, indent=2))
