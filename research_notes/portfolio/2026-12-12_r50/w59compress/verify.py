"""Exact small systems for the Wallis auxiliary moment problem.

Only auxiliary rational points are used.  Passing --certificates writes the
full signed integer certificate records to stdout, without machine paths.
"""
from fractions import Fraction as Q
from hashlib import sha256
from math import comb, gcd, lcm
import json
import sys

O, I = Q(0), Q(1)
ONE = [1]


def trim(a):
    b = list(a)
    while len(b) > 1 and not b[-1]:
        b.pop()
    return b or [0]


def integers(a):
    den = lcm(*(v.denominator for v in a))
    return [v.numerator*(den//v.denominator) for v in a], den


def primitive(a):
    b = integers(trim(a))[0]
    g = gcd(*b)
    if not g:
        return [0]
    return [v//g for v in b]


def add(a, b, f=1):
    out = list(a) + [0]*max(0, len(b)-len(a))
    for i, q in enumerate(b):
        out[i] += f*q
    return out


def mul(a, b):
    # Karatsuba multiplication for the longer Hankel passes.
    if not a or not b:
        return []
    n = len(a)+len(b)-1
    if min(len(a), len(b)) < 12:
        out = [0]*n
        for i, p in enumerate(a):
            if p:
                for j, q in enumerate(b):
                    out[i+j] += p*q
        return out
    h = (max(len(a), len(b))+1)//2
    u, v = a[:h], a[h:]
    s, t = b[:h], b[h:]
    low, high = mul(u, s), mul(v, t)
    middle = add(add(mul(add(u, v), add(s, t)), low, -1), high, -1)
    return add(add(low, [0]*h+middle), [0]*(2*h)+high)[:n]


def power(a, n):
    out = ONE
    for _ in range(n):
        out = mul(out, a)
    return out


def quotient(a, b):
    assert b[-1]
    out = [0]*max(1, len(a)-len(b)+1)
    r = list(a)
    for i in range(len(a)-len(b), -1, -1):
        u = Q(r[i+len(b)-1], b[-1])
        out[i] = u
        for j, v in enumerate(b):
            r[i+j] -= u*v
    return trim(out), trim(r)


def divide(a, b):
    u, r = quotient(a, b)
    assert r == [0]
    return u


def dot(p, q):
    return sum(a*b for a, b in zip(p, q))


def at(p, x):
    u = 0
    for v in reversed(p):
        u = u*x+v
    return u


def pairing(q, moments, size):
    assert len(moments) >= len(q)+size-1
    a = mul(q[::-1], moments)
    return a[len(q)-1:len(q)-1+size]


def solve(rows):
    # Fraction-free elimination, possibly several right hand sides.
    n = len(rows)
    if not n:
        return []
    a = [integers(r)[0] for r in rows]
    width = len(a[0])
    old = 1
    for j in range(n):
        i = next(i for i in range(j, n) if a[i][j])
        a[i], a[j] = a[j], a[i]
        p = a[j][j]
        for i in range(j+1, n):
            q = a[i][j]
            for h in range(j+1, width):
                t, r = divmod(p*a[i][h]-q*a[j][h], old)
                assert not r
                a[i][h] = t
            a[i][j] = 0
        old = p
    out = []
    for h in range(n, width):
        u = [O]*n
        for j in range(n-1, -1, -1):
            u[j] = (Q(a[j][h])-dot(a[j][j+1:n], u[j+1:]))/a[j][j]
        out.append(u)
    return out


def rise(x, n):
    u = 1
    for j in range(n):
        u *= x+j
    return u


def beta_mom(k, a, n):
    vals = [I]
    for j in range(n):
        vals.append(vals[-1]*(k+j)/(k+j+a+1))
    return vals


def moments(k, n):
    vals = [I]
    for i in range(k, k+n):
        vals.append(vals[-1]*Q(2*i*i, (i+1)*(2*i+1)))
    return vals


def jacobi(j, k, a):
    # Any nonzero scalar multiple is allowed.
    row = [I]
    for i in range(j):
        row.append(-row[-1]*(j-i)*(j+i+k+a)/((i+1)*(k+i)))
    return primitive(row)


def numerator(m):
    # Common numerator in x for the positive rational approximant.
    D, H = ONE, [0]
    Y = [1, -1]
    for j in range(2*m):
        a, b = 1-Q(1, 2**j), 1-Q(1, 2**(j+1))
        C = [1-a*a, a*a]
        U = [0]
        for i in range(m):
            s = sum(comb(i, r)*(-a*a)**(i-r)*(b**(2*r+1)-a**(2*r+1))/(2*r+1)
                    for r in range(i+1))
            assert s > 0
            U = add(U, mul(power(Y, i), power(C, m-i-1)), s)
        E = power(C, m)
        H = add(mul(H, E), mul(U, D))
        D = mul(D, E)
    H, D = trim(H), trim(D)
    assert len(D)-1 == m*(2*m-1)
    assert len(H)-1 <= 2*m*m-1 and at(H, I) == 1-Q(1, 2**(2*m))
    return primitive(H)


def basis(d, k, a, H, r):
    # The beta weight is x**(k-1)*(1-x)**a.
    if d <= r:
        return [[0]*j+[1] for j in range(d+1)], "all", 0
    h = len(H)-1
    t = d-r
    check = beta_mom(k, a, d+t+h-1)
    B = integers(pairing(H, check, d+t))[0]
    if t <= h:
        rows = [B[i:i+t]+[-v for v in B[i+t:i+d+1]] for i in range(t)]
        V = [primitive(p+[0]*j+[1]) for j, p in enumerate(solve(rows))]
        route = "direct"
        order = t
    else:
        # Use only the last h+r+1 Jacobi rows and require divisibility.
        pol = [jacobi(i, k, a) for i in range(t, d+h+1)]
        rem = [quotient(p, H)[1] for p in pol]
        rem = [p+[0]*(h-len(p)) for p in rem]
        rows = [list(q[:h])+[-x for x in q[h:]] for q in zip(*rem)]
        V = []
        for j, p in enumerate(solve(rows)):
            y = pol[h+j][:]
            for c, g in zip(p, pol[:h]):
                y = add(y, g, c)
            V.append(primitive(divide(y, H)))
        route = "remainder"
        order = h
    assert len(V) == r+1
    for i, p in enumerate(V):
        assert len(p)-1 == t+i
        assert not any(pairing(p, B, t))
    return V, route, order


def optimize(V, S, C, A):
    # C(x)=den(z)*(1-z*x).  The unknown multiple of the original
    # Stieltjes transform never enters this matrix.
    d = len(V[-1])-1
    if not d:
        return ONE
    p = V[0]
    assert at(p, A)
    T = []
    for f in V[1:]:
        w = add(f, p, -at(f, A)/at(p, A))
        T.append(primitive(divide(w, C)))
    U = [mul(C, q) for q in T]
    J = [pairing(q, S, d+1) for q in T]
    rows = [[dot(u, j) for u in U]+[-dot(p, j)] for j in J]
    assert all(rows[i][j] == rows[j][i] for i in range(len(T)) for j in range(i))
    ans = p[:]
    for c, u in zip(solve(rows)[0], U):
        ans = add(ans, u, c)
    ans = primitive(ans)
    assert at(ans, A) and all(not dot(ans, j) for j in J)
    return ans


def fractions_jacobi(values, k, g, base):
    # Return L(P_i) and the squared norms for the monic basis.  Each
    # right child is initialized by the left child's transition matrix.
    n = len(values)
    out = []
    norms = [base]

    def total(i):
        return i*(k+i-1)/(2*i+k+g-1)

    def leaf(i):
        v = 2*i+k+g-1
        a = (i*(i+g)*(i+k-1)*(i+k+g-1)/(v*v*(v*v-1))) if i else O
        if i:
            norms.append(a*norms[-1])
        return [[[total(i)-total(i+1), I], [-a]], [ONE, [0]]]

    def blocks(lo, hi, X, Y):
        if hi-lo == 1:
            out.append(X[0])
            return leaf(lo)
        mid = (lo+hi)//2
        size = hi-mid
        A = blocks(lo, mid, X[:mid-lo], Y[:mid-lo])
        cols = [add(pairing(A[i][0], X, size), pairing(A[i][1], Y, size))
                for i in (0, 1)]
        B = blocks(mid, hi, *cols)
        return [[trim(add(mul(B[i][0], A[0][j]), mul(B[i][1], A[1][j])))
                 for j in (0, 1)] for i in (0, 1)]

    if n:
        blocks(0, n, values, [0]*n)
    return out, norms


def dual(p, S, scale, k, b, a, e, d, z):
    if not d:
        return O
    # S = scale times the normalized Z-moments.
    L = pairing(p, S, d)
    if not any(L):
        return O
    vals = []
    for j in range(e+2):
        g = Q(1, 2)+a+j
        total = O
        A = k+b
        base = Q(2*k, 2*k+1)*rise(k, b)*rise(Q(3, 2), a+j)/rise(k+Q(3, 2), a+b+j)
        values, norms = fractions_jacobi(L, A, g, base)
        for v, norm in zip(values, norms, strict=True):
            assert norm > 0
            total += Q(v*v)/norm
        vals.append(total/(1-z)**(e+1-j))
    return min(vals)/(scale*at(p, I/z))**2


def endpoint(k, d, b, a, e, z, m):
    # Z=x**b*(1-x)**a*(1-z*x)**e.  In the square case b=a=0.
    assert (b, a, e) in ((0, 0, 0), (1, 0, 0), (0, 1, 0), (1, 1, 0), (0, 0, 1))
    assert (not e and 2*d+a+b >= 1) or e
    A, C = I/z, [z.denominator, -z.numerator]
    W = mul([0]*b+[1], power([1, -1], a))
    M = moments(k, 2*d+a+b+e-1)
    Z = mul(W, power(C, e))
    S, scale = integers(pairing(Z, M, 2*d)) if d else ([], 1)
    scale *= z.denominator**e
    r = min(d, m*(2*m-1)) if m else d
    H = mul(numerator(m), power(C, e)) if r < d else ONE
    V, mode, order = basis(d, k+b, Q(1, 2)+a, H, r)
    p = optimize(V, S, C, A)
    err = dual(p, S, scale, k, b, a, e, d, z)
    ps = mul(p, p)
    if e:
        assert len(ps) <= len(M)
        val = dot(ps, M)/at(p, A)**2
        assert val > 0
    else:
        u = mul(ps, W)
        h = divide(add(ONE, u, -I/at(u, A)), [I, -z])
        assert len(h) <= len(M)
        val = dot(h, M)
        err /= abs(at(W, A))
    if d <= r:
        assert not err
    return val, err, dict(k=k, d=d, b=b, a=a, e=e, z=str(z),
                          rank=r, method=mode, constraint_order=order, polynomial=p)


def run(k, N, z, m, square=False):
    if square:
        desc = [(N//2, 0, 0, 1)]
        assert N % 2 == 0
    elif N % 2:
        desc = [((N+1)//2, 0, 0, 0), (N//2, 1, 1, 0)]
    else:
        desc = [(N//2, 1, 0, 0), (N//2, 0, 1, 0)]
    w = err = O
    rows = []
    for d, b, a, e in desc:
        u, v, row = endpoint(k, d, b, a, e, z, m)
        w += u if square or a else -u
        err += v
        rows.append(row)
    factor = z/(1-z) if square else I
    return factor*w, factor*err, rows


def bits(q):
    assert q >= 0
    if not q:
        return None
    t = q.denominator.bit_length()-q.numerator.bit_length()
    return t-int(q > Q(2)**(-t))


def hexf(q):
    return [hex(q.numerator), hex(q.denominator)]


def checks():
    # Verify the two numerical bounds used in the proof.
    assert Q(36)**2 < 25*35*Q(15, 16)**4*Q(31, 16)
    assert Q(5*73, 55) < 7
    for a in (Q(1, 2), Q(3, 2)):
        d = Q(4, 9)
        assert 3-a*a+2*d*(3+a)-d*d > Q(9, 2)
    for m in (2, 3, 4):
        assert len(numerator(m)) == 2*m*m
    for j, k, g in ((0, 1, 0), (2, 1, 1), (4, 2, 2), (11, 3, 0), (19, 251, 2)):
        a = Q(1, 2)+g
        p, s = jacobi(j, k, a), beta_mom(k, a, 2*j)
        x = pairing(p, s, j+1)
        assert not any(x[:j])
        t = Q(p[0]*(-1)**j, comb(j+k-1, j))
        assert dot(p, x) == t*p[-1]*rise(k, j)*rise(a+1, j)/rise(k+a+1, 2*j)
        test = [(i-5)**3 for i in range(j+1)]
        v, h = fractions_jacobi(test, k, a, I)
        for i in range(j+1):
            f = jacobi(i, k, a)
            assert v[i]*f[-1] == dot(test, f)
            assert h[i]*f[-1]**2 == dot(s, mul(f, f))
    for m in (3, 11, 12, 23, 54):
        for n in (2, 12, 29, 61, 129):
            p, q = [[(i-5)**3 for i in range(r)] for r in (m, n)]
            row = mul(p, q)
            assert len(row) == m+n-1
            assert all(at(row, v) == at(p, v)*at(q, v) for v in (2, -4, 9))


def test(full):
    checks()
    cases = [
        (1, 0, Q(1, 3), 2, False),
        (3, 1, Q(1, 7), 2, False),
        (1, 6, Q(1, 3), 2, True),
        (1, 14, Q(1, 3), 2, False),
        (1, 17, Q(2, 5), 2, False),
        (1, 36, Q(1, 3), 2, False),
        (1, 36, Q(1, 3), 3, False),
        (1, 57, Q(1, 3), 4, False),
        (8, 35, Q(1, 7), 2, False),
        (5, 33, Q(5, 7), 3, False),
        (251, 32, Q(2, 5), 2, True),
        (1, 48, Q(999, 1000), 2, True),
        (1, 52, Q(1, 1009), 2, False),
    ]
    summaries = []
    for k, n, z, m, square in cases:
        w, debit, certs = run(k, n, z, m, square)
        opt, zero, _ = run(k, n, z, 0, square)
        assert zero == 0 and 0 < w-debit <= opt <= w
        factor = 8 if square else 6
        assert (w-opt)*(2**m-1) <= factor*opt
        loss = bits(w/opt-1)
        guaranteed = bits(debit/(w-debit))
        info = dict(k=k, N=n, z=str(z), m=m, square=square,
                    ranks=[r["rank"] for r in certs],
                    constraints=[r["constraint_order"] for r in certs],
                    methods=[r["method"] for r in certs],
                    excess_bits=loss, certified_bits=guaranteed,
                    max_coefficient_bits=max(x.bit_length() for c in certs
                                             for x in c["polynomial"]))
        assert guaranteed is None or loss is None or guaranteed <= loss
        for c in certs:
            c["polynomial"] = [hex(v) for v in c["polynomial"]]
        exact = dict(polynomials=certs, optimum=hexf(opt), witness=hexf(w), debit=hexf(debit))
        stream = json.dumps(exact, sort_keys=True, separators=(',', ':')).encode('ascii')
        info.update(exact_sha256=sha256(stream).hexdigest())
        if full or n == 14:
            info["integers"] = exact
        summaries.append(info)
    return dict(input="normalized auxiliary moments only", cases=summaries)


if __name__ == "__main__":
    if not __debug__ or sys.argv[1:] not in ([], ["--certificates"]):
        raise SystemExit("use python3 -BI verify.py [--certificates]")
    print(json.dumps(test(len(sys.argv) > 1), indent=2, sort_keys=True))
