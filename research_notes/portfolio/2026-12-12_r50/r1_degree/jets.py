"""Taylor coefficients of Lambda_d, followed by exact interpolation in d."""
from math import factorial

if not __debug__:
    raise RuntimeError("run without -O")

J = 80
BASE_BITS = 1536
G = factorial(2*J+6) * 4**J


def packed(d):
    """Evaluate t = 2^BASE_BITS modulo t^(J+1), holding odd denominators."""
    a = BASE_BITS
    base = 1 << a
    mask = (1 << (a*(J+1)))-1

    def times(x,b):
        return (x+((x*b)<<a)) & mask

    def pair(x,b,c):
        return times(times(x,b),c)

    def branch(h):
        # A common denominator for h=d is D_u(d) D_m(d).
        # The backward factors of the m branch are indexed in reverse.
        N, D = 1, 1
        val = wgt = 0
        for k in range(h+1):
            if k:
                i = k-1
                b,c = 4*(d+i+3), 2*(d-h+i+1)
                val = pair(val,b,c)
                wgt = pair(wgt,b,c)
                N = pair(N,4*(d-i),2*(d+h+2-i))
                if h == d:
                    D = pair(D,4*(d+i+3),2*(d+i+3))
            v = N * ((k+1)*(h-k+1))
            val = (val+v) & mask
            wgt = (wgt+pair(v,4*(d-k),4*(d+k+2))) & mask
        if h < d:
            val = pair(val,4*(2*d+2),2*(2*d+2))
            wgt = pair(wgt,4*(2*d+2),2*(2*d+2))
        return val,wgt,N,D

    V,Av,N,D = branch(d)
    Q,Aq,_,_ = branch(d-1)
    A4 = times(Av+Aq,2*d+1)
    E16 = (2*d+3)*pair(N,2*(d+2),4*d)
    def common(x):
        return times(pair(x,4*d,4*d+2),2*d+1)
    V,Q,D = common(V),common(Q),common(D)
    L = times(4*A4+E16,3*d+1)
    R = times(Q,3*d+1)
    Z = (A4+((Q+V)<<(a+4))) & mask
    numerator = (3*L*R-2*(3*Z+((4*(d+1)*Z)<<a))*Z) & mask
    den = D*D & mask
    inv = 1
    for k in range(1,J.bit_length()+1):
        sub = (1 << (a*min(2**k,J+1)))-1
        inv = inv * (2-((den & sub)*inv & sub)) & sub
    assert den*inv & mask == 1
    y = numerator*inv & mask
    values = []
    for j in range(J+1):
        c = y & (base-1)
        if 2*c >= base:
            c -= base
        assert abs(c) < 1 << (18*j+60)
        values.append(c)
        y = (y-c) >> a
    assert 2*values[0] == -(d+1)*(d+2)*(2*d+3)*(d*d+2*d+2)
    return values


def interpolate():
    tab = [packed(d) for d in range(1,2*J+8)]
    out = []
    for j in range(J+1):
        m = 2*j+5
        vals = [row[j] for row in tab]
        p = [0]*(m+1)
        basis = [1]
        for i in range(m+1):
            a,b = divmod(G,4**j * factorial(i))
            assert b == 0
            z = vals[0]*a
            for t,c in enumerate(basis):
                p[m-t] += z*c
            basis = [u-(i+1)*v for u,v in zip([0]+basis,basis+[0])]
            vals = [y-x for x,y in zip(vals,vals[1:])]
        assert not any(vals)
        out.append(p)
    return out
