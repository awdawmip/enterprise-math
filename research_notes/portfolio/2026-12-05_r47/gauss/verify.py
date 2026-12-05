"""Squarefree aggregated cubic-phase identities. Run with Python 3 and SymPy."""
from collections import defaultdict
from itertools import combinations, permutations, product
from math import comb, factorial, prod

from sympy import QQ, QQ_I

ZERO, ONE = QQ_I.zero, QQ_I.one


def conj(z):
    return QQ_I(z.x, -z.y)


def sq(z):
    return z * conj(z)


def subsets_of_size(mask, size):
    bits = [1 << j for j in range(mask.bit_length()) if mask >> j & 1]
    return (sum(parts) for parts in combinations(bits, size))


def moments(orbits, weights, calibration):
    k = len(weights)
    full = (1 << k) - 1
    dp = {(0, 0): (ONE,) * 4}
    for n, phases in enumerate(orbits):
        g = len(phases)
        elementary = [ONE] + [ZERO] * min(k, g)
        for phase in phases:
            for t in range(len(elementary) - 1, 0, -1):
                elementary[t] += phase * elementary[t - 1]
        factors = []
        for t, e in enumerate(elementary):
            h, s = comb(g, t), calibration[n] ** t
            factors.append((QQ_I(h), h * sq(s), e * conj(s), sq(e) / h))
        products = {m: prod((weights[j][n] for j in range(k) if m >> j & 1), start=ONE)
                    * factorial(m.bit_count()) for m in range(full + 1)}
        nxt = defaultdict(lambda: [ZERO] * 4)
        for (used, used2), values in dp.items():
            for t, channels in enumerate(factors):
                right_parts = tuple(subsets_of_size(full ^ used2, t))
                for part in subsets_of_size(full ^ used, t):
                    for part2 in right_parts:
                        coeff = products[part] * conj(products[part2])
                        cell = nxt[used | part, used2 | part2]
                        for channel, factor in enumerate(channels):
                            cell[channel] += coeff * factor * values[channel]
        dp = nxt
    return tuple(dp.get((full, full), (ZERO,) * 4))


def label_moments(orbits, weights, calibration):
    k = len(weights)
    full = (1 << k) - 1
    dp = {(0, 0): (ONE,) * 3}
    for n, orbit in enumerate(orbits):
        for phase in orbit:
            factors = (ONE, sq(calibration[n]), phase * conj(calibration[n]))
            nxt = {key: list(value) for key, value in dp.items()}
            for (left, right), values in dp.items():
                for j in range(k):
                    if left >> j & 1:
                        continue
                    for h in range(k):
                        if right >> h & 1:
                            continue
                        weight = weights[j][n] * conj(weights[h][n])
                        key = (left | (1 << j), right | (1 << h))
                        cell = nxt.setdefault(key, [ZERO] * 3)
                        for index, factor in enumerate(factors):
                            cell[index] += weight * factor * values[index]
            dp = nxt
    return tuple(dp.get((full, full), (ZERO,) * 3))


def direct(orbits, weights, calibration):
    labels = [(n, i) for n, orbit in enumerate(orbits) for i in range(len(orbit))]
    groups = defaultdict(list)
    k = len(weights)
    for chosen in combinations(labels, k):
        beta = sum((prod((row[n] for row, (n, _) in zip(weights, ordering)), start=ONE)
                    for ordering in permutations(chosen)), start=ZERO)
        norms = tuple(n for n, _ in chosen)
        phase = prod((orbits[n][i] for n, i in chosen), start=ONE)
        groups[norms].append((beta, phase))
    total = floor = mismatch = ZERO
    for norms, entries in groups.items():
        mean = sum((r for _, r in entries), start=ZERO) / len(entries)
        s = prod((calibration[n] for n in norms), start=ONE)
        assert len({b for b, _ in entries}) == 1
        for b, r in entries:
            total += sq(b * (r - s))
            floor += sq(b * (r - mean))
            mismatch += sq(b * (mean - s))
    return total, floor, mismatch, sum(map(len, groups.values()))


def main():
    i = QQ_I(0, 1)
    z = QQ_I(QQ(3, 5), QQ(4, 5))
    fixtures = [((ONE, -ONE), (i, z), (-i,)), ((z, i, -ONE), (ONE,), (i, -z))]
    cases = sets = 0
    for orbits in fixtures:
        for k, model, variant in product(range(1, 6), range(3), range(2)):
            weights = [[QQ_I(((j + 2) * (n + 1)) % 5 - 2, (j + n) % 3 - 1)
                        if variant == 0 else QQ_I((n - j) % 3 - 1)
                        for n in range(len(orbits))] for j in range(k)]
            options = (lambda n: ONE, lambda n: sum(orbits[n], start=ZERO) / len(orbits[n]),
                       lambda n: (ONE + (-1) ** n * i) / 2)
            calibration = [options[model](n) for n in range(len(orbits))]
            a, b, c, p = moments(orbits, weights, calibration)
            assert (a, b, c) == label_moments(orbits, weights, calibration)
            actual, floor, mismatch, count = direct(orbits, weights, calibration)
            assert a + b - c - conj(c) == actual == floor + mismatch
            assert a - p == floor and b + p - c - conj(c) == mismatch
            cases += 1
            sets += count
    # Different norms have opposite assignment weights: beta=0 at the mixed profile.
    orbits = ((ONE,), (-ONE,))
    weights = [[ONE, ONE], [ONE, -ONE]]
    assert moments(orbits, weights, [ONE, ONE]) == (ZERO,) * 4
    print(f'{cases} fixtures, {sets} weighted label sets, exact residual/floor/mismatch; signed cancellation verified.')


if __name__ == '__main__':
    main()
