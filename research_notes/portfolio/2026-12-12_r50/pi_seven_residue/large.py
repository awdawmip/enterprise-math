"""A large prime with one extra root for the Gourevitch weight. No imports from the main certificate."""
from hashlib import sha256
from pathlib import Path
from math import isqrt
import json


def check():
    p = 233759
    assert all(p % j for j in range(2, isqrt(p)+1))
    assert p % 4 == 3

    # 4 A_1(-3) from formula (22), using the four character values.
    s = 0
    for j in range(1, p):
        lift = sum(t*(1 if (j+t*p) % 4 == 1 else -1)
                   for t in range(4) if (j+t*p) % 2)
        s = (s+lift*pow(j, -4, p)) % p
    assert s == 0

    # Numerator, denominator and last term with no inversions inside the loop.
    depth = 4
    size = depth+1
    modulus = p**(7*size+7+size)
    a, b, d = 0, 1, 1
    numerators = {}
    values = []
    for n in range(size*p):
        w = 1+n*(14+n*(76+168*n))
        u = 8192*(n+1)**7
        a = (a+b*w)*u % modulus
        b = b*(2*n+1)**7 % modulus
        d = d*u % modulus
        if n+1 <= size:
            numerators[n+1] = (a, d)
        if (n+1) % p == 0:
            m = (n+1)//p
            v, t = numerators[m]
            power = p**(7*m)
            assert b % power == d % power == 0
            assert (b//power) % p and (d//power) % p
            delta = (a*t + d*p**3*v) % modulus
            assert delta % (power*p**7) == 0
            unit = t*m**7*(b//power)
            val = (delta//(power*p**7))*pow(unit, -1, p**size) % (p**size)
            assert val % p == 0
            values.append(val)
    slope = (values[1]-values[0])//p % p
    offset = (values[0]//p-slope) % p
    root = -offset*pow(slope, -1, p) % p
    # L/p has degree <=depth modulo p^depth. Consecutive nodes are distinct mod p.
    def evaluate(x):
        total = 0
        for i, y in enumerate(values, 1):
            num, den = y//p, 1
            for j in range(1, size+1):
                if i != j:
                    num *= x-j
                    den *= i-j
            total += num*pow(den, -1, p**depth)
        return total % p**depth

    digits = [root]
    for r in range(1, depth):
        assert evaluate(root) % p**r == 0
        digit = -evaluate(root)//(p**r)*pow(slope, -1, p) % p
        digits.append(digit)
        root += digit*p**r
    assert evaluate(root) == 0
    return dict(p=p, L_mod_p5=values, slope=slope, offset=offset,
                digits_base_p=digits, root_mod_p4=root,
                source_sha256_hex=sha256(Path(__file__).read_bytes()).hexdigest())


if __name__ == "__main__":
    print(json.dumps(check(), indent=2))
