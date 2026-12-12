"""Finite Hausdorff identities on rational auxiliary moment inputs, no phase evaluation."""
from fractions import Fraction as Q
from hashlib import sha256
from itertools import product
import json

O = Q(0)
I = Q(1)
X = [O, I]
ONE = [I]
OTHER = [I, -I]
BOTH = [O, I, -I]


def moments(k, n, alpha=None):
    # Divide by the total mass throughout.
    vals = [I]
    for i in range(k, k + n):
        r = Q(2*i*i, (i+1)*(2*i+1)) if alpha is None else Q(i)/(i+alpha+1)
        vals.append(vals[-1]*r)
    return vals


def scalar(c, p):
    return [c*x for x in p]


def add(p, q):
    vals = list(p) + [O] * max(0, len(q)-len(p))
    for i, c in enumerate(q):
        vals[i] += c
    while len(vals) > 1 and not vals[-1]:
        vals.pop()
    return vals


def mul(p, q):
    vals = [O]*(len(p)+len(q)-1)
    for i, a in enumerate(p):
        for j, b in enumerate(q):
            vals[i+j] += a*b
    return vals


def eval_at(p, x):
    s = O
    for c in p[::-1]:
        s = s*x+c
    return s


def der(p):
    return [j*c for j, c in enumerate(p) if j] or [O]


def pairing(m, p):
    assert len(p) <= len(m)
    return sum((a*b for a, b in zip(m, p)), O)


def tilted(m, b):
    return [pairing(m[i:], b) for i in range(len(m)+1-len(b))]


def family(m, n):
    # Monic orthogonalization by the three-term recurrence.
    vals, norms = [], []
    p = ONE
    for j in range(n+1):
        assert all(pairing(m[i:], p) == 0 for i in range(j))
        vals.append(p)
        h = pairing(m[j:], p)
        assert h > 0
        norms.append(h)
        if j < n:
            q = mul(X, p)
            b = pairing(m, mul(p, q))/h
            q = add(q, scalar(-b, p))
            if j:
                q = add(q, scalar(-h/norms[-2], vals[-2]))
            p = q
    return vals, norms


def families(m, n):
    return [family(tilted(m, b), n) for b in (ONE, BOTH, X, OTHER)]


def canonical(fam, n):
    (_, hp), (_, hs), (_, hf), (_, hg) = fam
    out = []
    for j in range(1, n+1):
        i = j//2
        a, b = (hf[i], hg[i]) if j % 2 else (hp[i], hs[i-1])
        out.append(a/(a+b))
    return out


def radau(m, z, factor, p):
    u = mul(factor, mul(p, p))
    u = scalar(-I/eval_at(u, I/z), u)
    u[0] += I
    h = []
    v = O
    for c in u[:-1]:
        v = c+v*z
        h.append(v)
    assert u[-1] == -z*v
    return pairing(m, h)


def optimal(m, fam, N, z):
    (P, hp), (S, hs), (F, hf), (G, hg) = fam
    if N % 2:
        d = (N+1)//2
        b, p, c, q = ONE, P[d], BOTH, S[d-1]
        h = hp[d]+hs[d-1]
    else:
        d = N//2
        b, p, c, q = X, F[d], OTHER, G[d]
        h = hf[d]+hg[d]
    # This sees only moments with indices <= N.
    l = radau(m[:N+1], z, b, p)
    u = radau(m[:N+1], z, c, q)
    assert u-l == z*h/((1-z)*eval_at(p, I/z)*eval_at(q, I/z))
    return l, u


def sq_width(m, fam, N, z):
    i, d = N % 2, N//2
    P, h = fam[2*i]
    # Explicit evaluation kernel and direct moment contraction.
    vals = [eval_at(p, I/z) for p in P[:d+1]]
    kernel = [O]
    norm = O
    for j in range(d+1):
        kernel = add(kernel, scalar(vals[j]/h[j], P[j]))
        norm += vals[j]**2/h[j]
    p = scalar(I/norm, kernel)
    assert eval_at(p, I/z) == 1
    mu = m[i:N+1]
    assert pairing(mu, mul(p, p)) == I/norm
    for j in range(d):
        assert pairing(mu[j:], mul([I, -z], p)) == 0
    return z**(1+i)/((1-z)*norm)


def recurrence(params, z):
    A, r, v = I/z, I, O
    out = [(r, v)]
    for p in params:
        t = p*r/(1-p+p*r)
        r = A/(A-t)
        v = ((A-1)*t+t*(1-t)*v)/(A-t)
        assert 0 <= v < 1
        out.append((r, v))
    return out


def jacobi(k, alpha, n):
    return [Q((i+k if j % 2 else i), j+k+alpha)
            for j in range(1, n+1) for i in [j//2]]


def H(p, b, a, A):
    # Direct verification of the Riccati equation at a rational point.
    d = len(p)-1
    r = eval_at(der(p), A)/eval_at(p, A)
    s = eval_at(der(der(p)), A)/eval_at(p, A)-r*r
    h = (A*r-d)*(A-1)
    dh = (2*A-1)*r + A*(A-1)*s-d
    u = A*(A-1)*dh+h*h + ((2*d+b-1)*(A-1)+a*A)*h
    assert u == d*(d+b-1)*(A-1)
    return h


def test():
    n = 10
    zlist = [Q(1, 1009), Q(1, 7), Q(2, 5), Q(3, 5), Q(999, 1000)]
    sample, count, cases = [], 0, sha256()
    for k in (1, 2, 3, 8, 29, 251, 104729):
        m = moments(k, 2*n+2)
        fam = families(m, n)
        pn = canonical(fam, 2*n)
        lo = [O, O]+jacobi(k, 2, 2*n-2)
        hi = jacobi(k, 0, 2*n)
        for j, p in enumerate(pn, 1):
            assert hi[j-1]-Q(1, 2*(j+k)) <= p < hi[j-1]
            assert lo[j-1] < p
        for alpha in (O, Q(1, 2), Q(2)):
            jf = families(moments(k, 2*n+2, alpha), n)
            assert canonical(jf, 2*n) == jacobi(k, alpha, 2*n)
            for z in zlist:
                vals = recurrence(jacobi(k, alpha, 2*n), z)
                A = I/z
                for d in range(1, n+1):
                    assert vals[2*d][1] == (H(jf[2][0][d], k+1, alpha, A)
                                              - H(jf[3][0][d], k, alpha+1, A))
                    assert vals[2*d-1][1] == (H(jf[0][0][d], k, alpha, A)
                                              - H(jf[1][0][d-1], k+1, alpha+1, A))
        for z in zlist:
            a, b, c = (recurrence(v, z) for v in (lo, pn, hi))
            for N in range(2*n+1):
                l, u = optimal(m, fam, N, z)
                width = sq_width(m, fam, N, z)
                assert 0 < u-l <= width
                assert I-(u-l)/width == b[N][1]
                if N:
                    assert a[N][1] < b[N][1] < c[N][1]
                if k == 1 or N % 2 == 0:
                    assert 2*(u-l) > width
                if k == 251 and N == 1 and z == Q(1, 7):
                    assert width > 100*(u-l)
                row = dict(k=k, N=N, z=str(z), full=str(u-l), square=str(width),
                           delta=str(b[N][1]), lower=str(a[N][1]), upper=str(c[N][1]))
                cases.update((json.dumps(row, sort_keys=True)+'\n').encode('ascii'))
                if (k, N, z) in product((1, 251), (1, 2, 7, 8), (Q(1, 7), Q(999, 1000))):
                    sample.append(row)
                count += 1
    return dict(auxiliary="normalized moments, rational comparison points",
                tested=count, aggregate=cases.hexdigest(), samples=sample)


if __name__ == '__main__':
    print(json.dumps(test(), sort_keys=True, indent=2))
