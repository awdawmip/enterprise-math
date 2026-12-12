"""Rational checks of auxiliary moment identities, excluding phase/target data."""
from fractions import Fraction as Q
from hashlib import sha256
from pathlib import Path
import json
import runpy

if not __debug__:
    raise RuntimeError("Assertions must be enabled")
path = Path(__file__).resolve().parents[1]/'w59radau'/'verify.py'
digest = sha256(path.read_bytes()).hexdigest()
assert digest == '8dc0ba72d3747f2a94c35c1b8162c7ca3ff2234692d646d00af9cb12e5eec202'
src = runpy.run_path(str(path))
moment, family, canonical, interval, pair, mul, ev = (
    src[s] for s in ('moments', 'families', 'canonical', 'optimal', 'pairing', 'mul', 'eval_at'))
ONE, X, B, C = (src[s] for s in ('ONE', 'X', 'OTHER', 'BOTH'))
I, O = Q(1), Q(0)


def ratio_moments(m, v, first):
    # Linear functional of 1/(x+v).  first is an algebraic placeholder.
    n = [first]
    for x in m:
        n.append(x-v*n[-1])
    return n


def negative_axis(k, m, fam, p, v, dmax):
    (P, hp), (S, hs), (F, hf), (G, hg) = fam
    t = [I]
    for i in range(1, 2*dmax+1):
        c = p[i-1]/(1-p[i-1])
        t.append(v*(1+c*t[-1])/(v+(1+v)*c*t[-1]))
        j = (i+1)//2
        assert 0 < t[-1] < 1
        if i % 2:
            assert t[-1] == -v*ev(S[j-1], -v)/ev(P[j], -v)
            assert t[-1] <= 4*j*v
        else:
            assert t[-1] == ev(G[j], -v)/ev(F[j], -v)
            assert (4*j+1)*t[-1] >= 1

    # Check the affine identities (15) on two formal values of the free mass.
    for first in (O, I):
        L = ratio_moments(m, v, first)
        for j in range(1, dmax+1):
            a, b, f, g = P[j], S[j-1], F[j-1], G[j-1]
            mf = pair(L, mul(X, mul(f, f)))/hf[j-1]
            mg = pair(L, mul(B, mul(g, g)))/hg[j-1]
            mp = pair(L, mul(a, a))/hp[j]
            z = pair(L, mul(C, mul(f, g)))/(hf[j-1]+hg[j-1])
            y = pair(L, mul(C, mul(a, b)))/(hp[j]+hs[j-1])
            assert z == (1-p[2*j-2])*(1-v*mg/t[2*j-2])
            assert z == p[2*j-2]*(-1+(1+v)*t[2*j-2]*mf)
            assert y == p[2*j-1]*(-1+(1+v)*t[2*j-1]*mp)

    # Compress the Jacobi matrix to indices 0,...,dmax.
    pn = [O]+p
    aa = [O]+[pn[2*i]*(1-pn[2*i-1]) for i in range(1, dmax+1)]
    bb = [pn[2*i+1]*(1-pn[2*i]) for i in range(dmax+1)]
    first = -pair(ratio_moments(m, v, O), P[dmax+1])/ev(P[dmax+1], -v)
    L = ratio_moments(m, v, first)
    assert pair(L, P[dmax+1]) == 0
    V = v+bb[-1]
    for i in range(dmax, -1, -1):
        mp = pair(L, mul(P[i], P[i]))/hp[i]
        left = v*ev(F[i], -v)/ev(P[i], -v)
        assert (left+V-v)*mp == 1
        assert bb[i]+left == -ev(P[i+1], -v)/ev(P[i], -v)
        V = v+bb[i-1]*V/(aa[i]+V) if i else 0


def extremal(k, j, sign):
    h = j//2
    return Q(h+k*(j % 2), j+k)-(I if sign == -1 else O)/(2*(j+k))


def coordinates(p, z):
    r, out = I, []
    for x in p:
        u = x*r/(1-x)
        a, b = (1-z)*u/(1+(1-z)*u), u/(1+u)
        r = (1+u)/(1+(1-z)*u)
        assert 0 < a < b < 1
        out.append((a, b, r))
    return out


def pull(coords, initial):
    for a, b, _ in reversed(coords):
        initial = a+(b-a)*initial
    return initial


def interval_widths(p, k, M, z):
    L, scale = 1, 5
    while scale < 5*M:
        L, scale = L+1, scale*5
    assert M-1+L <= len(p)
    a, b = [], []
    for sign in (-1, 1):
        x = p[:M-1]+[extremal(k, j, sign) for j in range(M, M+L)]
        a.append(pull(coordinates(x, z)[M-1:], int(sign == 1)))
        b.append(pull(coordinates(p[:M-1+L], z)[M-1:], int(sign == 1)))
    assert a[0] < b[0] < b[1] < a[1]
    assert (1-z)/Q(2*(M+k)) <= a[1]-a[0] < I/M
    return L, a[1]-a[0]


def signs(p, k, M, z):
    bounds = coordinates(p, z)[M-1:]
    a, b = pull(bounds, O), pull(bounds, I)
    assert 0 < a < b < 1
    return "above" if 2*a > 1 else "below" if 2*b < 1 else "unresolved"


def catalytic(n, t):
    s, z = (1-t)/(1+t), 4*t/(1+t)**2
    m = [I]
    for i in range(2*n+2):
        m.append(m[-1]*(i+Q(1, 2))/(i+2))
    fam = family(m, n)
    D = O
    for M in range(1, 2*n+1):
        j = M+1
        low, high = interval(m, fam, M-1, z)
        core = (1-t*t)*t**M
        d = j*s-1+(j*s+1)*t**j
        assert d-D == s*(1-t)**2*sum((i+1)*t**i for i in range(j-1))
        if M > 1:
            assert d*(M-1) <= (M+2)*D
        D = d
        assert 1+t-low == core/(1-t**j)
        assert high-1-t == core*(1+j*s)/d
        assert (1+t-low)/(high-low) == d/(2*j*s)


def test():
    n, dmax = 14, 8
    targets, counts, codes = [], [], []
    tlist = [Q(1, 91), Q(1, 7), Q(2, 3), Q(49, 50)]
    vlist = [Q(1, 10**8), Q(1, 100), I, Q(111)]
    klist = [1, 2, 3, 17]
    for t in tlist:
        catalytic(7, t)

    for k in klist:
        m = moment(k, 2*n+2)
        fam = family(m, n)
        p = canonical(fam, 2*n)
        for j, v in enumerate(p, 1):
            assert extremal(k, j, -1) < v < extremal(k, j, 1)
        for v in vlist:
            negative_axis(k, m, fam, p, v, dmax)

        for t in tlist:
            s = (1-t)/(1+t)
            z = 1-s*s
            frames = coordinates(p, z)
            h = I
            low, high = interval(m, fam, 0, z)
            for M in range(1, 2*dmax+1):
                q = 1-2*p[M-1]
                a, b, r = frames[M-1]
                h = (q+t*h)/(1+q*t*h)
                assert (1-s*r)/(1+s*r) == t*h
                assert b-a == t*(1-h*h)/(1-t*t*h*h)
                assert a+b-1 == -(1-t*t)*h/(1-t*t*h*h)
                l, u = interval(m, fam, M, z)
                assert (l-low)/(high-low) == a
                assert (u-low)/(high-low) == b
                if k == 1:
                    assert h > 0 and a+b < 1 and b-a < t
                if t <= Q(1, 7):
                    stages, width = interval_widths(p, k, M, z)
                    counts.append((k, M, str(t), stages, str(width)))
                    if M in (4, 15):
                        codes.append(dict(k=k, M=M, t=str(t), stages=stages,
                                          relative_width=str(width)))
                low, high = l, u
        for M in (8, 9, 16, 17):
            for z in (Q(1, 100), Q(1, 2)):
                verdict = signs(p, k, M, z)
                assert verdict != "unresolved"
                targets.append(dict(k=k, M=M, z=str(z), position=verdict))
                if k == 1:
                    assert verdict == 'below'
    return dict(source_sha256=digest, k=klist, M_max=2*dmax,
                t_points=list(map(str, tlist)), v_points=list(map(str, vlist)),
                contraction_checks=len(klist)*len(tlist)*2*dmax,
                negative_axis_states=len(klist)*len(vlist)*dmax,
                auxiliary_endpoint_sets=len(tlist)*14,
                box_checks=len(counts), samples=codes,
                box_sha256=sha256(json.dumps(counts).encode()).hexdigest(),
                midpoint=targets)


if __name__ == '__main__':
    print(json.dumps(test(), sort_keys=True, indent=2))
