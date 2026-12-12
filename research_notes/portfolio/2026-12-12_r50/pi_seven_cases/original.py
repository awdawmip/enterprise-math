"""Independent finite tests of the printed rank-seven correction.

Use Python >=3.10 without -O. No sibling code or saved residues are used.
"""
from hashlib import sha256
from math import comb, isqrt
import json

D = 1 << 20


def chi(x):
    return (0, 1, 0, -1)[x % 4]


def weight(n):
    return ((168*n + 76)*n + 14)*n + 1


def val(n, p):
    assert n != 0
    k = 0
    while n % p == 0:
        n //= p
        k += 1
    return k


def hash_array(rows):
    return sha256(json.dumps(rows, separators=(",", ":")).encode()).hexdigest()


def integer_euler(last):
    table = {0: 1}
    for n in range(2, last+1, 2):
        table[n] = -sum(comb(n, k)*table[k] for k in range(0, n, 2))
    return table


def euler(p):
    # E_(p-5) mod p by the alternating finite sum for sech.
    return 2*sum((-1 if j & 1 else 1)*pow(2*j+1, -4, p)
                 for j in range((p-1)//2)) % p


def unit_average(p, d):
    q = p**d
    total = sum(chi(j)*pow(j, -3, q*q) for j in range(1, 4*q, 2) if j % p)
    assert total % q == 0
    return total//q * pow(4, -1, q) % q


def targets(p):
    ms = {1, 2, 3, 4, 5}
    if p < 128:
        ms.update([(p-1)//2, (p+1)//2, p-1, p, p+1])
    for u in (1, 2, 3, 4, 5, 7, 8, 13, 19):
        while u*p <= 8005:
            ms.add(u)
            u *= p
    if p == 3:
        ms.update(range(1, 2049))
    if p == 5:
        ms.update(range(1, 256))
    return sorted(ms)


def needs(p, m):
    t = val(m, p)
    k = 7*(1+t+val(comb(2*m, m), p))
    return k + (3+val(2*m+1, 3) if p == 3 else 1+t)


def snapshots(indices, mod):
    # C_n is always an integer here. H_n = D^n W_n.
    out = {}
    c, h = 1, 0
    for n in range(max(indices)+1):
        if n in indices:
            out[n] = (h, c % mod)
        h = D*(h + pow(c, 7, mod)*weight(n)) % mod
        c, rem = divmod(2*(2*n+1)*c, n+1)
        assert rem == 0
    return out


def test(p, small):
    ms = targets(p)
    prec = max(needs(p, m) for m in ms)
    modulus = p**prec
    values = snapshots(set(ms) | {p*m for m in ms}, modulus)
    records, averages = [], {}
    for m in ms:
        h, c = values[p*m]
        h0, c0 = values[m]
        assert (c - c0) % p == 0 and val(c, p) == val(c0, p)
        top = (h - chi(p)*p**3*h0*pow(D, (p-1)*m, modulus)) % modulus
        bot = (p*m*c)**7
        if p == 3:
            top = 2*top % modulus
            bot *= 3*(2*m+1)
            q = 9
            prediction = (4-3*m) % q
        else:
            d = 1 + val(m, p)
            q = p**d
            if d not in averages:
                averages[d] = unit_average(p, d)
            prediction = (-16384*averages[d] + (3*m if p == 5 else 0)) % q
        scale = p**val(bot, p)
        assert modulus % (scale*q) == 0 and top % scale == 0
        got = top//scale * pow(bot//scale, -1, q) % q
        assert got == prediction, (p, m, q, got, prediction)
        if p == 3:
            assert got % p
        records.append([m, q, got])
    entry = [p, len(ms), prec, hash_array(records)]
    if p >= 7:
        e = euler(p)
        if p-5 in small:
            assert small[p-5] % p == e
        assert (2*averages[1]-3*e) % p == 0
        h = values[p][0]
        raw = (h*pow(D, -p, p**8) - chi(p)*p**3) % (p**8)
        assert raw % p**7 == 0
        actual = raw//p**7
        printed = 3*e*pow(32, -1, p) % p
        assert (actual+3*e) % p == 0
        assert (printed == actual) == (p == 11 or e == 0)
        entry += [e, actual, printed]
    return entry


def large(p):
    # Compute W_p directly modulo p^9. All needed successive lower indices
    # 1,...,p-1 are units here. No q-adic interpolation or giant integers.
    mod = p**9
    h, c = 0, 1
    for n in range(p):
        h = D*(h + pow(c, 7, mod)*weight(n)) % mod
        if n+1 < p:
            c = c*(4*n+2)*pow(n+1, -1, mod) % mod
    w = h*pow(D, -p, mod) % mod
    r = (w - chi(p)*p**3) % mod
    assert euler(p) == 0 and val(r, p) == 8
    return [p, w, r//p**8]


def main():
    assert __debug__

    def prime(p):
        return p > 1 and all(p % d for d in range(2, isqrt(p)+1))

    small = integer_euler(100)
    primes = [p for p in range(3, 1602, 2) if prime(p)]
    rows = [test(p, small) for p in primes]
    matches = [r[0] for r in rows if r[0] >= 7 and r[-1] == r[-2]]
    assert matches == [11] and prime(233759)
    print(json.dumps({
        "columns": ["p", "lengths", "working_exponent", "digest_of_lengths",
                    "Euler_mod_p", "observed_div_p7", "printed_div_p7"],
        "primes": len(primes),
        "lengths": sum(r[1] for r in rows),
        "agreements_from_7": matches,
        "large_p_Wp_mod_p9_and_next_digit": large(233759),
        "rows": rows,
    }, indent=2))


if __name__ == "__main__":
    main()
