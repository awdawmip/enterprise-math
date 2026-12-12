"""Finite arithmetic behind the cubic dispersion note. Standard library only."""

from fractions import Fraction as Q
from itertools import product
from math import floor, isqrt
import json


ZERO, ONE, OMEGA = (0, 0), (1, 0), (0, 1)
ROOTS = (ONE, OMEGA, (-1, -1))


def check(ok):
    if not ok:
        raise ArithmeticError("exact check failed")


def add(x, y):
    return x[0] + y[0], x[1] + y[1]


def scale(n, x):
    return n * x[0], n * x[1]


def mul(x, y):
    a, b = x
    c, d = y
    return a * c - b * d, a * d + b * c - b * d


def conj(x):
    a, b = x
    return a - b, -b


def norm(x):
    a, b = x
    return a * a - a * b + b * b


def total(elements):
    z = ZERO
    for u in elements:
        z = add(z, u)
    return z


def prod(elements):
    z = ONE
    for u in elements:
        z = mul(z, u)
    return z


def labels():
    yield -2, 0
    yield -5, 0
    for p in (7, 13, 19, 31):
        radius = 2 * isqrt(p) + 2
        pair = [(a, b) for a, b in product(range(-radius, radius + 1), repeat=2)
                if a % 3 == 1 and b % 3 == 0 and norm((a, b)) == p]
        check(len(pair) == 2 and conj(pair[0]) == pair[1])
        yield from pair


class Field:
    def __init__(self, pi):
        self.pi = pi
        self.q = norm(pi)
        a, b = pi
        if b == 0:
            self.p = abs(a)
            self.omega = None
            self.reps = list(product(range(self.p), repeat=2))
        else:
            self.p = self.q
            self.omega = -a * pow(b, -1, self.p) % self.p
            check((self.omega**2 + self.omega + 1) % self.p == 0)
            self.reps = [(t, 0) for t in range(self.p)]
        self.lift = {self.red(w): w for w in ROOTS + (ZERO,)}
        check(len(self.lift) == 4 and self.red(pi) == ZERO)

    def red(self, x):
        a, b = x
        if self.omega is None:
            return a % self.p, b % self.p
        return (a + b * self.omega) % self.p, 0

    def chi(self, x):
        y = self.red(x)
        v = ONE
        for _ in range((self.q - 1) // 3):
            v = self.red(mul(v, y))
        return self.lift[v]

    def additive_index(self, x):
        a, b = mul(x, conj(self.pi))
        # Tr(x/pi)=(2a-b)/q. Its denominator divides p.
        num = (2 * a - b) * self.p
        check(num % self.q == 0)
        return (num // self.q) % self.p

    def verify(self):
        jacobi = total(mul(self.chi(x), self.chi(add(ONE, scale(-1, x))))
                       for x in self.reps)
        check(jacobi == scale(-1, self.pi))
        # The coefficients of the unnormalized Gauss sum lie in Z[omega].
        # Cube cyclically, subtract qJ, then check divisibility by Phi_p.
        coeff = [ZERO] * self.p
        for x in self.reps:
            i = self.additive_index(x)
            coeff[i] = add(coeff[i], self.chi(x))
        out = [ONE] + [ZERO] * (self.p - 1)
        for _ in range(3):
            out = [total(mul(out[j], coeff[(i - j) % self.p])
                         for j in range(self.p)) for i in range(self.p)]
        out[0] = add(out[0], scale(-self.q, jacobi))
        check(len(set(out)) == 1)
        return {"primary": self.pi, "norm": self.q, "jacobi": jacobi}


def subsets(mask):
    x = mask
    while True:
        yield x
        if not x:
            break
        x = (x - 1) & mask


def indices(mask):
    while mask:
        bit = mask & -mask
        yield bit.bit_length() - 1
        mask ^= bit


def row_checks(fields):
    n = len(fields)
    all_masks = range(1 << n)
    short = [i for i in all_masks if i.bit_count() <= 2]
    medium = [i for i in all_masks if i.bit_count() <= 4]
    single = [i for i in all_masks if i.bit_count() <= 1]
    factors = [prod(fields[j].pi for j in indices(s)) for s in all_masks]
    twists = [prod(ROOTS[(2 * j + 2) % 3] for j in indices(s)) for s in all_masks]
    alpha = {s: (s % 9 - 4, (s + 1) % 7 - 3) for s in short}
    nu = {s: ((2 * s + 3) % 11 - 5, (3 * s + 2) % 13 - 6) for s in short}
    mu = {s: (-1)**s.bit_count() for s in short}

    def symbol(s, x):
        return prod(fields[j].chi(x) for j in indices(s))

    def conv(s, left, right):
        return total(mul(left.get(x, ZERO), right.get(s ^ x, ZERO))
                     for x in subsets(s))

    coeff = {b: conv(b, alpha, nu) for b in medium}
    residual = {b: mul(coeff[b], add(twists[b], scale(-1, ONE))) for b in medium}
    direct = {b: ZERO for b in medium}
    split_count = 0
    for x, y in product(short, repeat=2):
        if not x & y:
            b = x | y
            diff = add(mul(add(twists[x], scale(-1, ONE)), twists[y]),
                       add(twists[y], scale(-1, ONE)))
            direct[b] = add(direct[b], mul(mul(alpha[x], nu[y]), diff))
    check(direct == residual)
    for b in medium:
        for r in subsets(b):
            n_mask = b ^ r
            rhs = total(mul(alpha.get(r1 | u, ZERO),
                            nu.get((r ^ r1) | (n_mask ^ u), ZERO))
                        for r1 in subsets(r) for u in subsets(n_mask))
            check(rhs == coeff[b])
            split_count += 1
    rows = reciprocity = zeros = 0
    for p, q in product(single, repeat=2):
        if p & q:
            continue
        target = mul(factors[p], mul(factors[q], factors[q]))
        local = [field.chi(target) for field in fields]
        psi = {b: prod(local[j] for j in indices(b)) for b in medium}
        for b in short:
            check(psi[b] == mul(symbol(p, factors[b]), conj(symbol(q, factors[b]))))
            zero = bool(b & (p | q))
            check((psi[b] == ZERO) == zero)
            zeros += int(zero)
            reciprocity += 1
        lhs = total(mul(coeff[b], psi[b]) for b in medium)

        def block(seq, d):
            return total(mul(seq[x], psi[x ^ d]) for x in short if x & d == d)

        rhs = total(scale(mu[d], prod((psi[d], psi[d], block(alpha, d), block(nu, d))))
                    for d in short)
        check(lhs == rhs)
        rows += 1
    return {
        "row_count": rows, "reciprocity_pairs": reciprocity,
        "non_coprime_pairs": zeros, "gcd_inversions": rows,
        "squarefree_products": len(medium), "fixed_part_splits": split_count,
        "aggregated_residual_energy": sum(norm(z) for z in residual.values())
    }


def profile_checks(fields):
    norms = tuple(field.q for field in fields)
    orbits = {n: [i for i, q in enumerate(norms) if q == n] for n in sorted(set(norms))}
    phases = [ROOTS[(2 * j + 1) % 3] for j in range(len(fields))]
    # Force a zero one-label mean and a nonzero two-label product.
    a, b = orbits[7]
    phases[a], phases[b] = ONE, scale(-1, ONE)
    means = {n: scale(Q(1, len(o)), total(phases[i] for i in o)) for n, o in orbits.items()}
    pairs = {n: prod(phases[i] for i in o) for n, o in orbits.items()}
    check(means[7] == ZERO)

    def count(mask, n):
        return sum((mask >> i) & 1 for i in orbits[n])

    def profile(mask):
        return tuple(count(mask, n) for n in orbits)

    def projected(mask):
        return prod((ONE, means[n], pairs[n])[count(mask, n)] for n in orbits)

    def dist(u, v):
        return norm(add(u, scale(-1, v)))

    splits = collisions = zero_mean = 0
    groups = {}
    for mask in range(1 << len(norms)):
        if not 2 <= mask.bit_count() <= 5:
            continue
        p = projected(mask)
        groups.setdefault(profile(mask), []).append((p, prod(phases[i] for i in indices(mask))))
        for i in indices(mask):
            rest = mask ^ (1 << i)
            rhs = mul(means[norms[i]], projected(rest))
            for j in indices(rest):
                n = norms[j]
                if count(rest, n) == 1 and norms[i] == n:
                    diff = add(pairs[n], scale(-1, mul(means[n], means[n])))
                    rhs = add(rhs, mul(diff, projected(rest ^ (1 << j))))
                    collisions += 1
                    zero_mean += int(means[n] == ZERO)
            check(rhs == p)
            splits += 1
    d_min = 0
    for d, values in groups.items():
        p = values[0][0]
        check(all(p == v[0] for v in values))
        check(scale(len(values), p) == total(v[1] for v in values))
        weight = (3 + sum(i * d_i for i, d_i in enumerate(d)))**2
        err = sum(dist(r, p) for _, r in values)
        check(sum(dist(r, ONE) for _, r in values) == err + len(values) * dist(p, ONE))
        d_min += weight * err
    check(zero_mean > 0)
    return {"profiles": len(groups), "first_prime_splits": splits,
            "conjugate_collisions": collisions, "zero_mean_collisions": zero_mean,
            "weighted_minimum": str(d_min)}


def conductor_checks():
    # Formal X_i=(N pi_i)^(-1/3). The weight from the triple sum and the
    # Euler product must agree coefficient by coefficient.
    cases = monomials = 0
    for k in range(7):
        b = (1 << k) - 1
        exponents = set()
        count = 0
        for f in subsets(b):
            for l in subsets(b ^ f):
                for m in subsets(f):
                    exponent = tuple(2 * ((f >> i) & 1) + 3 * ((l >> i) & 1)
                                     + 2 * ((m >> i) & 1) for i in range(k))
                    exponents.add(exponent)
                    count += 1
        check(len(exponents) == count and exponents == set(product((0, 2, 4, 3), repeat=k)))
        cases += 1
        monomials += count
    # Compare the exponents in (6) on the basis A,B,F,V,M,J.
    for i in range(6):
        a, b, f, v, m, j = [Q(i == t) for t in range(6)]
        h = 2 * b - a
        k = j - h - m + 2 * f
        lhs = (a + f - m - b) + j / 3 + 2 * (b - f - v) - (a + b + h / 3)
        rhs = k / 3 - 5 * f / 3 - 2 * m / 3 - 2 * v
        check(lhs == rhs)
    return {"euler_cases": cases, "formal_monomials": monomials,
            "benchmark_exponents": 6}


def compare_checks():
    cases = 0
    for h in (1, 2, 3, 5, 6, 8, 9, 11):
        modulus = 2 * h + 1
        check(all(modulus % d for d in range(2, isqrt(modulus) + 1)))
        for a, b, strict in product(range(1, h + 1), range(1, h + 1), (0, 1)):
            # Exact inversion in Z[T]/(1+...+T^(modulus-1)); no rounding.
            coeff = [0] * modulus
            for j, v in product(range(modulus), range(strict, h)):
                coeff[j * (b - a - v) % modulus] += 1
            coeff[0] -= modulus * int(a + strict <= b)
            check(len(set(coeff)) == 1)
            cases += 1
    return cases


def quantization_checks():
    ties = trials = 0
    for m in range(1, 25):
        for j in range(-4 * m, 4 * m + 1):
            arg = Q(j, 4 * m)
            s0 = m * (arg + Q(1, 2))
            d0 = floor(s0 + Q(1, 2)) - s0
            for branch in (-1, 0, 1):
                true = (arg + Q(1, 2) + branch) / 3
                rounded = Q(floor(3 * m * true + Q(1, 2)), 3 * m)
                check(rounded - true == d0 / (3 * m))
                check(abs(rounded - true) <= Q(1, 6 * m))
                if abs(rounded - true) == Q(1, 6 * m):
                    check(rounded > true)
                    ties += 1
                trials += 1
    return {"rounding_cases": trials, "ties": ties}


def gap_checks():
    grid = (Q(17, 12), Q(3, 2), Q(23, 12))
    # Each affine constituent is checked at all breakpoints of the maximum.
    gaps = [2 * z / 3 - max(z - Q(2, 3),
                            (z + max(1, 2 - 2 * z / 3) - Q(2, 3)) / 2)
            for z in grid]
    check(min(gaps) == Q(1, 36))
    maximum_drift = Q(6 + 8 * Q(1, 2), 1000)
    check(maximum_drift < min(gaps))
    check(Q(12, 1000) < Q(1, 3))
    # In units t=c/10^6, maximize the normalized drift at c=1/2.
    check(Q(21, 1) / (1 - Q(1, 100000)) < 500)
    savings = (500 - 20, Q(40, 3) - Q(5, 3), 20 - 1)
    check(min(savings) > 5)
    return {"gram_min_gap": str(min(gaps)), "gram_max_drift": str(maximum_drift),
            "minimum_tail_saving_in_units_t": str(min(savings))}


def main():
    fields = [Field(pi) for pi in labels()]
    result = {
        "gauss_cube_and_jacobi": [field.verify() for field in fields],
        "orientation_and_inversion": row_checks(fields),
        "profile_projection": profile_checks(fields),
        "small_conductors": conductor_checks(),
        "fourier_comparisons": compare_checks(),
        "quantization": quantization_checks(),
        "exponents": gap_checks()
    }
    print(json.dumps(result, indent=2, sort_keys=True))


if __name__ == "__main__":
    main()
