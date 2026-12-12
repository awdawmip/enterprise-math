"""Finite diagnostics for the rank-two and rank-three truncations. Python 3.10+."""
import json
from math import isqrt


def terms(kind, p, d, nmax):
    m = p**d
    v = 0
    b = 1
    out = []
    for n in range(nmax):
        assert v >= 0
        out.append((b * pow(p, v, m)) % m)
        if kind == "B":
            num, den = (6*n+5)*(3*n+2), 36*(n+1)**2
        elif kind == "A":
            num, den = (6*n+1)*(3*n+1), 36*(n+1)**2
        else:
            num, den = (2*n+1)*(3*n+1)*(3*n+2), 36*(n+1)**3
        while num % p == 0:
            v += 1
            num //= p
        while den % p == 0:
            v -= 1
            den //= p
        b = b * num * pow(den, -1, m) % m
    return out


def moments(b, n, m):
    return sum(b[:n]) % m, sum(j*t for j, t in enumerate(b[:n])) % m


def boundary(b, n, m):
    # Direct high-degree triangle of (1-z)Q_n^2 at z=1/2.
    u = v = t = 0
    half = pow(2, -1, m)
    for i in range(n):
        t += b[i]*((1+6*i)*u+6*v)
        j = n-i-1
        u = (u+b[j]) % m
        v = (v+j*b[j]) % m
        t -= half*b[i]*((7+6*i)*u+6*v)
    return t % m


def descending(p, b):
    # Here b[j] already includes 2^{-j}.
    t = (p-5)//6
    f = -2
    answer = 0
    for j in range(t, -1, -1):
        answer = (answer+(6*j+1)*b[j]*f) % p
        if j:
            u = j*(j-pow(6, -1, p))*f-pow(18*j, -1, p)
            v = (j-pow(2, -1, p))*(j-2*pow(3, -1, p))
            f = u*pow(v, -1, p) % p
    return answer*pow(2, -1, p) % p


def order(r, p, d):
    if not r:
        return d
    ans = 0
    while r % p == 0:
        ans += 1
        r //= p
    return ans


def check(p, top):
    d = 3*top+3
    m = p**d
    size = p**top
    b = terms("B", p, d, size)
    a = terms("A", p, d, size)
    g = terms("G", p, d, size)
    b0 = descending(p, b)
    out = []
    for multiple in (1, 2, 3):
        rows = []
        for j in range(top+1):
            n = multiple*p**j
            if n > size:
                break
            q, y = moments(b, n, m)
            l = (6*y-5*q*pow(2, -1, m)) % m
            z, t = moments(a, n, m)
            r, u = moments(g, n, m)
            w = (r+6*u) % m
            tail = boundary(b, n, m)
            assert (q*l-w-tail) % m == 0
            assert q % p**((j+1)//2) == l % p**(j//2) == 0
            assert tail % p**j == 0
            values = [q, l, z, t, w, tail]
            if j:
                assert (w+p*rows[-1][4]) % p**(3*j) == 0
            if j >= 2:
                for k, x in enumerate(values[:4]):
                    assert (x+p*rows[-2][k]) % p**(2*j-1-k%2) == 0
                assert (tail-p*p*rows[-2][5]) % p**(2*j+(j+1)//2-2) == 0
            if multiple == 1:
                assert order(q, p, d) == (j+1)//2 and order(l, p, d) == j//2
                if j == 1:
                    assert q//p % (p*p) == (-1+p*b0)*pow(l, -1, p*p) % (p*p)
                    assert tail//p**2 % p == b0
                if j % 2:
                    if j > 1:
                        assert tail//p**(j+1) % p**2 == rows[1][5]//p**2 % p**2
                else:
                    assert (2*(tail//p**j)+7) % p == 0
                if top > 1 or j == 1:
                    out.append([j, q//p**((j+1)//2) % p**2,
                                l//p**(j//2) % p**2,
                                tail//p**(j+j%2) % p**2])
            rows.append(values)
    return {"p": p, "depth": top, "digits": d, "B_E": b0, "normalized": out}


if __name__ == "__main__":
    items = []
    for p in range(17, 500, 6):
        if p % 24 not in (17, 23) or not all(p % k for k in range(2, isqrt(p)+1)):
            continue
        top = 4 if p <= 23 else 3 if p <= 47 else 2 if p <= 89 else 1
        items.append(check(p, top))
    print(json.dumps({"cases": len(items), "records": items}, indent=2))
