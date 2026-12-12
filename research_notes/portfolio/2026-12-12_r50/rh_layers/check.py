"""Finite checks of the original divisor sum, normalization and Euler factors."""
from collections import Counter
from fractions import Fraction as Q
from itertools import permutations, product
import json
from math import factorial, prod


def factors(n):
    p = 2
    while n > 1:
        if n % p == 0:
            yield p
            n //= p
        else:
            p += 1


def kernel(x, n):
    if x < n <= 2 * x:
        return 2 - 2 * x / n
    if 2 * x < n < 4 * x:
        return 4 * x / n - 1
    return Q(0)


def demand(condition, data):
    if not condition:
        raise ArithmeticError(data)


def finite():
    bound = 4096
    factors_of = {n: tuple(factors(n)) for n in range(1, bound + 1)}
    max_r = 240
    squarefree = {n: set(factors_of[n]) for n in range(1, max_r + 1)
                  if len(set(factors_of[n])) == len(factors_of[n])}
    phi = {n: prod(p - 1 for p in ps) for n, ps in squarefree.items()}
    counters = Counter()
    results = []
    for R, z in [(1, 1), (2, 2), (6, 3), (11, 3), (30, 5), (70, 5), (210, 7), (240, 7)]:
        small = {n for n in range(2, z + 1) if len(factors_of[n]) == 1}
        W = prod(small)
        demand(W <= R, (R, W))
        coeff = {}
        for d, ds in squarefree.items():
            if d <= R:
                inner = sum(Q(1, phi[m]) for m, ms in squarefree.items()
                            if d * m <= R and not ms & ds)
                coeff[d] = (-1)**len(ds) * Q(d, phi[d]) * inner
        total = sum(v / d for d, v in coeff.items() if not squarefree[d] & small)
        demand(total == Q(W, phi[W]), ("wheel", R, z, total))
        # Compare the inner coprimality directly to an independent k=md expansion.
        direct = [Q(0)] * (bound + 1)
        for d, v in coeff.items():
            for n in range(d, bound + 1, d):
                direct[n] += v
        for n in range(1, bound + 1):
            polynomial = sum(Q(prod(1 - p for p in ps if n % p == 0), phi[k])
                             for k, ps in squarefree.items() if k <= R)
            demand(direct[n] == polynomial, (n, R))
            counters["integers_cutoffs"] += 1
        for x in [Q(256), Q(1025, 2), Q(1024)]:
            demand(kernel(x, x) == 0 and kernel(x, 2*x) == 1 and
                   kernel(x, 4*x) == 0, x)
            exact = Q(0)
            layers = Counter()
            for n in range(1, bound + 1):
                weight = kernel(x, n)
                ps = factors_of[n]
                if weight and not small.intersection(ps):
                    exact += direct[n] * weight
                    layers[len(ps)] += weight * (coeff[1] if len(ps) == 1 else direct[n])
                    counters["rough_nonzero_kernel"] += 1
                    if len(ps) > len(set(ps)):
                        counters["rough_repeated_nonzero_kernel"] += 1
            demand(sum(layers.values()) == exact, (R, x, "prime and composite"))
            results.append(dict(R=R, z=z, x=str(x), total=str(exact),
                                max_rough_layer=max(layers)))
    for ps in product([2, 3, 5], repeat=6):
        if tuple(sorted(ps)) != ps:
            continue
        demand(len(set(permutations(ps))) * prod(factorial(m) for m in Counter(ps).values())
               == factorial(len(ps)), ps)
        counters["ordered_multiplicities"] += 1
    return dict(counts=dict(counters), sums=results)


def local():
    checks = 0
    for p, w, a, b in product([3, 5, 11, 101], [Q(-1), Q(1, 3), Q(0), Q(1), Q(2)],
                               [Q(1), Q(2, 3)], [Q(1), Q(1, 4)]):
        # a=p^-S, b=p^-(T-S). Sum the p-adic valuation exactly.
        inner = w * a / p
        geometric = inner / (1 - inner)
        for rough_prime in (False, True):
            g = geometric if rough_prime else Q(0)
            direct = 1 + g + b / (p - 1) * (1 + (1 - p) * g)
            factored = ((1 + (1 - w*a) * b / (p-1)) / (1 - inner)
                        if rough_prime else 1 + b / (p-1))
            demand(direct == factored, (p, w, a, b, rough_prime))
            if b == 1:
                demand((1 - b/p) * direct == 1, (p, w, a))
            if b == a == 1:
                # derivative of log of the regular local factor, divided by log p
                actual = (1-w)/(p-1) - ((1-w)/(p-w) if rough_prime else Q(1, p))
                expected = ((1-w)**2 / ((p-1)*(p-w)) if rough_prime
                            else Q(1, p*(p-1)) - w/(p-1))
                demand(actual == expected, (p, w, rough_prime))
            checks += 1
    return checks


if __name__ == "__main__":
    print(json.dumps(dict(finite=finite(), local_factor_checks=local()), indent=2, sort_keys=True))
