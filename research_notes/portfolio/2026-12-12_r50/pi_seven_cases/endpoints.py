"""Link the signed tail slopes to finite truncations at ranks five and nine."""
import json
from hashlib import sha256
from moments import primes, slope


def weight(f, n):
    if f == "A":
        return (120*n+34)*n+3
    if f == "B":
        return (20*n+8)*n+1
    return (((43680*n+20632)*n+4340)*n+466)*n+21


def central(c, n):
    u, r = divmod(c*(4*n+2), n+1)
    assert not r
    return u


def finite(p, a, f):
    # Measure at truncation length P=p^a.
    assert f == "C" or p >= 5
    P, m = p**a, p**(a-1)
    if f == "C":
        D, main, e = 2**32, 4, 9*a-int(p == 5)
    elif f == "A":
        D, main, e = 2**16, 2, 5*a
    else:
        D, main, e = 2**12, 2, 5*a
    # b_P has valuation one only in family C at 3.
    ve = int(p == 3)
    mod = p**(a+e+ve)
    c, h, large = 1, 0, 1
    for n in range(P+1):
        if f == "C":
            b = pow(c, 8, mod)*large % mod
        elif f == "A":
            b = pow(c, 4, mod)*large % mod
        else:
            b = pow(-c if n % 2 else c, 5, mod)
        if n == P:
            break
        if n == m:
            save = h
        h = D*(h + b*weight(f, n)) % mod
        c = central(c, n)
        large = central(central(large, 2*n), 2*n+1)
    num = (h-p**main*pow(D, P-m, mod)*save) % mod
    assert num % p**(e+ve) == 0 and b % p**ve == 0
    return num//p**(e+ve)*pow(b//p**ve, -1, P) % P


def check(p, a):
    q = p**a
    expected = 2**28*31*slope(p, a, 4) * (1 if p == 5 else pow(5, -1, q))
    value = finite(p, a, "C")
    assert (value-expected) % q == 0, (p, a, "C", value, expected % q)
    row = [p, a, value]
    if p >= 5:
        d2 = slope(p, a, 2)
        for f, kappa in [("A", 256), ("B", 16)]:
            v = finite(p, a, f)
            assert (3*v - 448*kappa*d2) % q == 0, (p, a, f)
            row.append(v)
    return row


def main():
    assert __debug__
    rows = []
    for p in primes(1601):
        a = 1
        while p**a <= 8005:
            rows.append(check(p, a))
            a += 1
    print(json.dumps({
        "count": len(rows),
        "columns": ["p", "a", "Cullen", "A_if_p_ge_5", "B_if_p_ge_5"],
        "Cullen_nonunits": [p for p, a, c, *_ in rows if a == 1 and c == 0],
        "sample": [r for r in rows if r[0] < 40 or r[1] > 1],
        "digest": sha256(json.dumps(rows, separators=(",", ":")).encode()).hexdigest(),
    }, indent=2))


if __name__ == "__main__":
    main()
