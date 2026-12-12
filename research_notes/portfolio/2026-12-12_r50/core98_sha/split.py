"""Deterministic full-rank cut for Legendre symbols, all primes 3 mod 4."""
from math import isqrt, prod

if not __debug__:
    raise RuntimeError("run without -O")


def primes_3mod4(size):
    out, p = [], 3
    while len(out) < size:
        if all(p % j for j in range(2,isqrt(p)+1)):
            out.append(p)
        p += 4
    return out


def rank(rows):
    piv = {}
    for x in rows:
        while x:
            i = x.bit_length()
            if i not in piv:
                piv[i] = x
                break
            x ^= piv[i]
    return len(piv)


def cut(primes):
    n = len(primes)
    assert n > 0 and n % 2 == 0 and len(set(primes)) == n
    assert all(p % 4 == 3 and p >= 3 for p in primes)
    rows = [sum(1 << j for j,q in enumerate(primes) if pow(q,(p-1)//2,p) == p-1)
            for p in primes]
    allbits = (1 << n)-1
    cols = [sum(1 << j for j,r in enumerate(rows) if r >> i & 1) for i in range(n)]
    assert all(rows[i]^cols[i] == allbits^(1 << i) for i in range(n))

    def odd(R,C):
        mat = [(0 if C >> i & 1 else rows[i]&~R) ^ (0 if R >> i & 1 else cols[i]&~C)
               for i in range(n)]
        return rank(mat) == n

    R = C = 0
    assert odd(0,0)
    for i in range(n):
        t = 1 << i
        if odd(R|t,C):
            R |= t
        else:
            C |= t
        assert odd(R,C)
    A = [p for i,p in enumerate(primes) if R >> i & 1]
    B = [p for i,p in enumerate(primes) if C >> i & 1]
    assert len(A) == len(B) == n//2
    assert rank([rows[i]&C for i in range(n) if R >> i & 1]) == n//2
    return A,B


if __name__ == "__main__":
    for m in (1,2,4,8,12,13,14,15,16,18,20,32,64):
        A,B = cut(primes_3mod4(2*m))
        print(m, prod(A),prod(B))
