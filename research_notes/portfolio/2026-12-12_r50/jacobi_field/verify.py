"""Independent polynomial-output checks for fields.py. No external packages."""
import json
from collections import Counter
from hashlib import sha256
from math import isqrt
from fields import Table, check_aux, prime, root_field


# Fixed finite input. Only the entries with valuation greater than one are needed.
POOL = {
    3: {}, 5: {2: 73}, 7: {5: 61}, 11: {}, 13: {2: 73},
    17: {2: 73, 3: 37}, 19: {3: 37, 7: 337, 13: 157}, 23: {13: 157},
    29: {2: 73}, 31: {7: 337}, 37: {2: 97, 3: 73}, 41: {2: 97, 29: 349},
    43: {5: 61}, 47: {}, 53: {2: 73, 3: 37}, 59: {}, 67: {7: 337},
    97: {2: 337, 7: 337}, 101: {2: 73, 5: 241}, 107: {3: 541, 5: 541},
    109: {2: 241, 3: 37}, 113: {2: 73}, 127: {3: 37, 19: 229},
    149: {2: 97, 5: 61}, 163: {3: 37}, 181: {2: 97, 3: 37}, 191: {13: 157},
    241: {2: 73, 11: 397}, 307: {3: 73, 5: 61, 19: 229}, 379: {3: 37},
    541: {2: 73, 3: 181}, 653: {2: 97, 13: 157, 17: 409, 19: 229}
}
LARGER = [(107, 19), (113, 19), (307, 17), (101, 17), (97, 24),
          (109, 27), (379, 27), (181, 45), (191, 48), (107, 53),
          (193, 64), (241, 80), (653, 109)]
POOL[193] = {2: 73, 5: 61}


# Independent arithmetic. Lists rather than the quotient classes in fields.py.
def monomial(n):
    return [0]*n+[1]


def clean(a, p):
    v = [x % p for x in a]
    while v and v[-1] == 0:
        v.pop()
    return v


def sub(a, b, p):
    v = list(a)+[0]*max(0, len(b)-len(a))
    for j, y in enumerate(b):
        v[j] -= y
    return clean(v, p)


def mul(a, b, p):
    v = [0]*(len(a)+len(b)-1)
    for j, y in enumerate(b):
        for i, x in enumerate(a):
            v[i+j] += x*y
    return clean(v, p)


def rem(a, b, p):
    v = list(a)
    reciprocal = pow(b[-1], p-2, p)
    while len(v) >= len(b):
        shift, q = len(v)-len(b), v[-1]*reciprocal % p
        v = sub(v, [0]*shift + [q*x for x in b], p)
    return v


def coprime(a, b, p):
    while b:
        a, b = b, rem(a, b, p)
    return len(a) == 1


def power(x, n, g, p):
    u = [1]
    for bit in bin(n)[2:]:
        u = rem(mul(u, u, p), g, p)
        if bit == "1":
            u = rem(mul(u, x, p), g, p)
    return u


def prime_divisors(d):
    return [r for r in range(2, d+1) if d % r == 0
            and all(r % i for i in range(2, isqrt(r)+1))]


def irreducible(g, p):
    assert g[-1] == 1 and len(g) >= 2
    d = len(g)-1
    x = rem([0, 1], g, p)
    assert power(x, p**d, g, p) == x
    for r in prime_divisors(d):
        h = sub(power(x, p**(d//r), g, p), x, p)
        assert coprime(h, g, p)


def has_order(x, n, g, p):
    assert power(x, n, g, p) == [1]
    assert all(power(x, n//r, g, p) != [1] for r in prime_divisors(n))


def full_primary(x, r, g, p):
    w = p**(len(g)-1) - 1
    t = 1
    while w % r == 0:
        t *= r
        w //= r
    assert power(x, t, g, p) == [1] and power(x, t//r, g, p) != [1]


def run():
    counts = Counter()
    digest = sha256()
    examples = []
    for p, pool in sorted(POOL.items()):
        assert prime(p)
        table = Table(p, pool)
        for r in range(2, min(p, 32)):
            if prime(r):
                K, w = table.entry(r)
                irreducible(K.g, p)
                has_order([0, 1], r, K.g, p)
                full_primary(w, r, K.g, p)
                counts["entries"] += 1
                if p == 107 and r in (3, 5):
                    assert w == ((40, 90) if r == 3 else (17, 85, 14, 9))
                    counts["R49"] += 1
                digest.update(f"entry {p} {r} {K.g} {w}\n".encode())
        assert table.used == set(pool)
        counts["exceptional_entries"] += len(table.used)
        for m in range(2, min(p, 32)):
            table.split(m)
        for a, m in LARGER:
            if a == p:
                table.split(m)
        extensions = set()
        for m, factors in sorted(table.splits.items()):
            # Distinct irreducibles of primitive order m, total degree phi(m).
            assert len(set(factors)) == len(factors)
            totient = m
            for r in prime_divisors(m):
                totient = totient//r*(r-1)
            assert sum(len(g)-1 for g in factors) == totient
            for g in factors:
                irreducible(g, p)
                has_order([0, 1], m, g, p)
                counts["irreducible_factors"] += 1
            digest.update(f"factors {p} {m} {factors}\n".encode())
            trace = table.traces[m]
            counts["inputs"] += 1
            counts["split_inputs"] += int(len(factors) > 1)
            counts["noncyclic"] += int(len({z["r"] for z in trace}) < len(trace))
            for row in trace:
                counts["coordinates"] += 1
                counts["smaller_conductor"] += int(row["conductor"] < m)
                counts["nonzero_offset"] += int(row["digit"] != 0)
                counts["higher_power"] += int(row["r"] < row["R"])
                extensions.add((row["r"], row["R"]))
            if (p, m) in LARGER:
                examples.append(dict(p=p, m=m, first=factors[0], count=len(factors),
                                     trace=trace))
        for r, R in sorted(extensions):
            K, w, _, _ = root_field(*table.entry(r), r, R)
            irreducible(K.g, p)
            full_primary(w, r, K.g, p)
            counts["root_fields"] += 1

    for p, r, ell in [(109, 3, 109), (23, 3, 37), (5, 2, 25), (7, 5, 11),
                      (17, 4, 97), (19, 13, 157*313), (13, 13, 157)]:
        try:
            check_aux(p, r, ell)
        except ValueError:
            counts["invalid_rejected"] += 1
        else:
            raise AssertionError((p, r, ell))

    # A missing exceptional prime must not trigger an uncharged search.
    for p, m in ((101, 17), (107, 19)):
        try:
            Table(p, {}).split(m)
        except KeyError:
            counts["missing_rejected"] += 1
        else:
            raise AssertionError((p, m))
    assert len(examples) == len(LARGER)
    return dict(counts=counts, sha256=digest.hexdigest(), examples=examples)


if __name__ == "__main__":
    print(json.dumps(run(), indent=2, sort_keys=True))
