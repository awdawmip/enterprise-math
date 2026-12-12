"""Finite checks only. No numerical inference about the analytic estimates."""
from collections import deque
from fractions import Fraction as F
from itertools import product
from math import isqrt, prod
import json


def require(ok, detail):
    if not ok:
        raise ArithmeticError(detail)


def plus(x, y):
    return x[0] + y[0], x[1] + y[1]


def times(x, y):
    a, b = x
    c, d = y
    return a * c - b * d, a * d + b * c - b * d


def many(xs):
    z = (1, 0)
    for x in xs:
        z = times(z, x)
    return z


def bar(x):
    return x[0] - x[1], -x[1]


def norm(x):
    return times(x, bar(x))[0]


def trace(x):
    return 2 * x[0] - x[1]


def reps(c):
    n = norm(c)
    q = deque([(0, 0)])
    seen = set()
    while q:
        x = q.popleft()
        key = tuple(a % n for a in times(x, bar(c)))
        if key not in seen:
            seen.add(key)
            yield x
            q.append(plus(x, (1, 0)))
            q.append(plus(x, (0, 1)))
    require(len(seen) == n, ("representatives", c))


PRIMES = ((-2, 0), (1, 3), (-2, -3), (1, -3))
UNITS = ((1, 0), (0, 1), (-1, -1))
THREE_LAMBDA = (3, 6)


def congruent(x, y, c):
    d = (x[0] - y[0], x[1] - y[1])
    return all(a % norm(c) == 0 for a in times(d, bar(c)))


def local(c, x):
    if congruent(x, (0, 0), c):
        return None
    z = many([x] * ((norm(c) - 1) // 3))
    return next(i for i, y in enumerate(UNITS) if congruent(z, y, c))


def character(power, x):
    v = 0
    for p, j in zip(PRIMES, power):
        if j:
            l = local(p, x)
            if l is None:
                return None
            v += j * l
    return v % 3


def finite_fourier():
    cases = pairs = zeros = 0
    for power in product(range(3), repeat=3):
        if not any(power):
            continue
        c = many(p for p, j in zip(PRIMES, power) if j)
        n = norm(c)
        require(character(power, THREE_LAMBDA) == 0, ("cube", power))
        data, bases = [], []
        for s in reps(c):
            a = plus(c, times((3, 0), s))
            data.append((times(a, bar(times(THREE_LAMBDA, c))), character(power, a)))
            bases.append((27 * trace(times(s, bar(c))), character(power, s)))
        for h in reps(c):
            vh = character(power, h)
            hist = {}

            # Compare coefficients by additive index in Z/(27 Nc)Z in Z[omega].
            def record(i, j, sign):
                i %= 27 * n
                a, b = UNITS[j % 3]
                hist[i] = plus(hist.get(i, (0, 0)), (sign * a, sign * b))

            for num, j in data:
                if j is not None:
                    record(trace(times(num, h)), j, 1)
            if vh is None:
                zeros += 1
            else:
                const = n * trace(times(h, bar(THREE_LAMBDA)))
                for i, j in bases:
                    if j is not None:
                        record(i + const, j - vh, -1)
            require(all(z == (0, 0) for z in hist.values()), ("Fourier", power, h))
            pairs += n
            cases += 1
    return dict(transforms=cases, residue_pairs=pairs, nonunit_frequencies=zeros)


def factors():
    # Local powers 0,1,2 label absent, p, q, respectively.
    count = cancellation = crossing = 0
    N = [norm(p) for p in PRIMES]

    def size(m):
        return prod(n for n, t in zip(N, m) if t)

    for x, y in product(product(range(3), repeat=4), repeat=2):
        if x == y:
            continue
        same = [i for i in range(4) if x[i] == y[i] != 0]
        opp = [i for i in range(4) if x[i] and y[i] and x[i] != y[i]]
        power = [(a - b) % 3 for a, b in zip(x, y)]
        K, J = prod(N[i] for i in same), prod(N[i] for i in opp)
        require(size(power) * K * K * J == size(x) * size(y), ("conductor", x, y))
        cancellation += int(bool(same))
        crossing += int(bool(opp))
        for mask in range(16):
            left_zero = any((x[i] or y[i]) and mask >> i & 1 for i in range(4))
            right_zero = any(power[i] and mask >> i & 1 for i in range(4))
            inversion = sum((-1) ** a.bit_count() for a in range(1 << len(same))
                            if all(mask >> i & 1 for t, i in enumerate(same) if a >> t & 1))
            require(int(not left_zero) == inversion * int(not right_zero), ("zeros", x, y))
            count += 1
    return dict(row_pair_masks=count, same_prime_pairs=cancellation, crossed_pairs=crossing)


def probe():
    # Independent prime phase variables. Last coordinate is a cube-root exponent.
    n = len(PRIMES)
    masks = range(1 << n)
    z = [[local(p, q) for q in PRIMES] for p in PRIMES]
    require(all(z[i][j] == z[j][i] for i in range(n) for j in range(n)), "reciprocity")

    def labels(x):
        return [i for i in range(n) if x >> i & 1]

    def char(x, y):
        return sum(z[i][j] for i in labels(x) for j in labels(y)) % 3

    def phase(x):
        return -sum(z[i][j] for i in labels(x) for j in labels(x) if i < j)

    checks = zero = 0
    for p, u, i in product(masks, masks, range(n)):
        if u >> i & 1:
            continue
        level = u | (1 << i)
        if p & level:
            zero += 1
            require(bool((p & u) or (p >> i & 1)), "shared factor")
            continue
        a = -phase(p) + char(level, p)
        b = phase(level) - phase(level | p)
        require((a - b) % 3 == 0, ("orientation", p, u, i))
        for j in range(n):
            require(-int(j in labels(p)) == int(j in labels(level)) - int(j in labels(p | level)),
                    ("prime phase", p, u, i, j))
        checks += 1
    return dict(nonzero_probes=checks, zero_probes=zero)


def selberg(Z):
    # Distinct ideal primes, retaining both labels over a split rational prime.
    sizes = []
    for p in range(2, Z + 1):
        if p == 3 or any(p % d == 0 for d in range(2, isqrt(p) + 1)):
            continue
        if p % 3 == 1:
            sizes.extend([p, p])
        elif p * p <= Z:
            sizes.append(p * p)
    ideals = {0: (1, 1, 1)}
    for i, p in enumerate(sizes):
        ideals.update({m | (1 << i): (r * p, f * (p - 1), -mu)
                       for m, (r, f, mu) in ideals.items() if r * p <= Z})
    G = sum(F(1, f) for _, f, _ in ideals.values())
    lam = {d: n * mu * sum(F(1, t) for k, (_, t, _) in ideals.items() if (k & d) == d) / G
           for d, (n, _, mu) in ideals.items()}
    value = sum(lam[d] * lam[e] * ideals[d & e][0] / (ideals[d][0] * ideals[e][0])
                for d in ideals for e in ideals)
    require(lam[0] == 1 and value * G == 1, ("Selberg", Z))
    require(all(abs(lam[d]) <= ideals[d][0] for d in ideals), ("weights", Z))
    return dict(Z=Z, terms=len(ideals), quadratic_form=str(value))


def exponents():
    h = F(1, 200)
    gap = F(2)
    for x, y in product((-h, h), repeat=2):
        r = F(2, 3) + x + y
        v = F(1, 3) + max(x, y)  # An upper bound for the smaller dyad.
        terms = (F(1), r + F(1, 2), (3 * r + v) / 2, F(1, 6) + 3 * r / 2 + v / 6)
        gap = min(gap, F(5, 4) - max(terms) - (1 + r) / 500)
    loss = F(1, 50) - F(199, 100) / 200
    require(min(gap, loss) > 0, "exponents")
    return dict(gram_gap=str(gap), type_I_gap=str(loss))


if __name__ == "__main__":
    print(json.dumps(dict(fourier=finite_fourier(), conductor=factors(), probe=probe(),
                          selberg=[selberg(z) for z in (20, 50, 100, 200)],
                          gaps=exponents()), sort_keys=True, indent=2))
