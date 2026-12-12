"""Small arithmetic checks for the four-question obstruction. Python 3.9+."""
from itertools import combinations_with_replacement, product


def order(n, p):
    assert n
    e = 0
    while n % p == 0:
        e += 1
        n //= p
    return e


def qr(n, p):
    e = order(n, p)
    return e % 2 == 0 and pow(n // p**e, (p - 1) // 2, p) == 1


def inputs(p, rho, w):
    # Changing w this far out preserves every specified prefix here.
    if (w - rho) % 2:
        w += p**20
    v = (w - rho) // 2
    d = -rho * w
    assert (v*v - d) % p
    return v, d


def units(p):
    # All unordered lists of five reflected shifts through the first
    # three digits, up to their common prescribed nonzero first digit.
    n = 0
    for tails in combinations_with_replacement(range(p*p), 5):
        # Give the shifts varied fourth digits. Only a singleton
        # second-digit bucket can need a fourth-digit choice.
        roots = [2 + p*a + p**3*j for j, a in enumerate(tails)]
        seconds = [a % p for a in tails]
        for k in range(p):
            if k not in seconds:
                w = 2 + p*k
                break
        else:
            k = next(i for i in range(p) if seconds.count(i) == 1)
            w = roots[seconds.index(k)] + p**3
        rho = p
        v, d = inputs(p, rho, w)
        for a in roots:
            assert order(d - a*(2*v - a), p) in (1, 3)
        n += 1
    return n


def free_pairs():
    p = 3
    total = 0
    for sigma, e in product((1, 2), (2, 4)):
        probes = [(sigma + 3*i) * p**e for i in range(27)]
        outcomes = []
        for j in range(81):
            rho = (sigma + 3*j) * p**e
            v, d = inputs(p, rho, 2*sigma)
            assert qr(d, p)
            outcomes.append([None if t == rho else qr(d + t*(2*v+t), p)
                             for t in probes])
        for i, j in product(range(27), repeat=2):
            support = {(a[i], a[j]) for a in outcomes
                       if a[i] is not None and a[j] is not None}
            assert any((not x, not y) in support for x, y in support)
            total += 1
    return total


def traps(p):
    total = 0
    for sigma, z, e, digit in product(range(1, p), range(1, p), range(1, 7), range(p)):
        t = (z + p*digit) * p**e
        for r in range(1, p):
            if r == z:
                h = e + (1 if e % 2 else 2)
                rho = t - 2*sigma*p**h
            else:
                rho = r*p**e
            v, d = inputs(p, rho, 2*sigma)
            if not qr(d, p) and qr(d + t*(2*v+t), p):
                assert order(d, p) == e
                total += 1
                break
        else:
            raise AssertionError((sigma, z, e, digit))
        if e % 2 and z == 1:
            v, d = inputs(p, t + p**(e+2), 2*sigma)
            assert not qr(d, p) and not qr(d + t*(2*v+t), p)
    return total


def strict_tables():
    total = 0
    for a, b, delta in product(range(65), range(15), (-1, 0, 1)):
        triple = 3**(a+1) * 5**b + delta
        if triple <= 3*5**5:
            continue
        rows = []
        for j in reversed(range(6)):
            x = 0
            while 3**(x+2)*5**j < triple:
                x += 1
            rows.append(x)
        rows.append(rows[-1] + 2)
        assert all(x < y for x, y in zip(rows, rows[1:]))
        for i, x in enumerate(rows):
            for j in range(7):
                diff = 3**(x+1) * 5**j - triple
                assert diff > 0 if i+j >= 6 else diff < 0
        total += 1
    return total


if __name__ == "__main__":
    print("unit_multisets", units(3), units(5))
    print("ordered_free_pairs", free_pairs())
    print("traps", traps(3), traps(5))
    print("strict_tables", strict_tables())
