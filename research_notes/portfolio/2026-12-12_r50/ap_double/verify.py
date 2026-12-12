"""Independent modular checks from the alternating kernel, deleting the last right vertex."""
import json
from math import comb, factorial, prod


def divide(x, d):
    q, r = divmod(x, d)
    assert r == 0
    return q


def split(x, p):
    assert x
    e = 0
    while x % p == 0:
        e += 1
        x //= p
    return e, x


def vp(x, p):
    return split(x, p)[0]


def determinant(A, p, K):
    """Return det(A) mod p^K. At each step remove the common p-power in the pivot column."""
    full = modulus = p**K
    factor = 1
    d = len(A)
    for k in range(d):
        options = [(vp(A[i][k], p), i) for i in range(k, d) if A[i][k]]
        if not options:
            return 0
        v, i = min(options)
        if i != k:
            factor = -factor
            A[k], A[i] = A[i], A[k]
        step = p**v
        factor = factor * A[k][k] % full
        modulus //= step
        pivot = divide(A[k][k], step)
        inv = pow(pivot, -1, modulus)
        for i in range(k+1, d):
            scale = divide(A[i][k], step) * inv % modulus
            for j in range(k+1, d):
                A[i][j] = (A[i][j] - scale*A[k][j]) % modulus
    return factor % full


def coefficients(values, p, K):
    """Recover the monomial coefficients modulo p^(K-v_p(D!))."""
    degree = len(values)-1
    full = p**K
    mod = p**(K-vp(factorial(degree), p))
    falling = []
    for j in range(degree+1):
        e, u = split(factorial(j), p)
        c = divide(values[0], p**e) * pow(u, -1, mod)
        falling.append(c % mod)
        values = [(b-a) % full for a, b in zip(values, values[1:])]
    out = []
    for j in reversed(range(degree+1)):
        out = [falling[j]] + out
        for i in range(len(out)-1):
            out[i] = (out[i]-j*out[i+1]) % mod
    return out, mod


def expected(p):
    assert p >= 5
    e = 16*p*p - 20*p + 1 - vp(factorial(8*p), p)
    u = 256*pow(split(factorial(8), p)[1], -1, p) % p
    return e, u


def verify(p, full):
    m = 2*p
    n, z = m-1, 2*m-1
    D = n*z
    w = [(-1)**i*comb(n, i) for i in range(m)]
    edges = []
    for i in range(m):
        for j in range(m):
            ds = [1+i+m*j+m*m*s for s in range(m)]
            denom = prod(ds)
            poly = [w[i]*w[j]*w[s]*divide(denom, d) for s, d in enumerate(ds)]
            v, unit = split(denom, p)
            base = vp(sum(poly), p)
            edges.append((i, m+j, base-v, p**base, poly, unit))
    low = [min(e for i, j, e, *_ in edges if r in (i, j)) for r in range(z)]
    total = sum(low)
    target = expected(p)[0] if p >= 5 else 100
    K = target-total+1 + (D+vp(factorial(D), p) if full else 0)
    modulus = p**K
    weighted = [(i, j, e, power, poly, pow(unit, -1, modulus))
                for i, j, e, power, poly, unit in edges]

    def sample(h):
        t = 1-p*m*m*h
        A = [[0]*z for _ in range(z)]
        for i, j, e, power, poly, inv in weighted:
            numerator = 0
            for a in reversed(poly):
                numerator = numerator*t + a
            unit = divide(numerator, power)*inv % modulus
            assert unit % p
            for r, s in [(i, j), (j, i)]:
                if r < z:
                    edge = unit * p**(e-low[r]) % modulus
                    A[r][r] = (A[r][r] + edge) % modulus
                    if s < z:
                        A[r][s] = -edge % modulus
        return determinant(A, p, K)

    base = sample(0)
    e, u = split(base, p)
    oracle = expected(p) if p >= 5 else (79, 1)
    assert (total+e, u % p) == oracle
    result = dict(m=m, p=p, valuation=total+e, unit=u % p, scale=total, digits=K)
    if full:
        coeff, mod = coefficients([base]+[sample(i) for i in range(1, D+1)], p, K)
        assert coeff[0] == base % mod
        assert sum(c*(-1)**i for i, c in enumerate(coeff)) % mod == sample(-1) % mod
        form = {}
        for i, c in enumerate(coeff):
            if not c:
                continue
            v, h = split(c, p)
            height = (p-1)*(total+v-target-i)+i
            assert height >= 0
            if height == 0:
                assert i % (p-1) == 0
                form[i] = (-1)**(i//(p-1)) * h % p
        goal = {r*(p-1): comb(2*p-2, r) * u * pow(-3, -r, p) % p
                for r in range(2*p-1)}
        assert form == {i: a for i, a in goal.items() if a}
        result.update(samples=D+2, edge=max(form), residual=form)
    return result


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Do not disable Python assertions")
    print(json.dumps([verify(p, p in (5, 7)) for p in (3, 5, 7, 11, 13, 17, 19)],
                     indent=2, sort_keys=True))
