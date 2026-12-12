"""Deterministic checks directly from finite sums, with standard-library arithmetic."""
from fractions import Fraction as Q
from functools import lru_cache
from hashlib import sha256
from math import comb
import json


def unit(n,p):
    assert n
    v = 0
    while n % p == 0:
        n //= p
        v += 1
    return n,v


def residues(row,mod):
    return [x.numerator*pow(x.denominator,-1,mod) % mod for x in row]


def jet(n,i,b,k):
    # Exact Taylor coefficients of C_n(-i+bT), S_{n,+}, S_{n,-}.
    z = [Q(0)]*(k+1)
    c = z.copy()
    c[0] = Q(1)
    u,v = z.copy(),z.copy()
    for j in range(n):
        for t in range(k+1):
            u[t] += c[t]
            v[t] += c[t]/(2*j+1)
        for t in range(k,-1,-1):
            x = c[t]*(j-i)*(j+1+i)
            if t:
                x += c[t-1]*b*(1+2*i)
            if t >= 2:
                x -= c[t-2]*b*b
            c[t] = x/(j+1)**2
    return c,u,v


def linear(row,a,b):
    return [a*x+(b*row[j-1] if j else 0) for j,x in enumerate(row)]


def ratio_vanishing(u,v,m):
    assert u[0] == v[0] == 0 and v[1] != 0
    out = []
    for j in range(1,len(u)):
        z = u[j] - sum(x*v[j-t] for t,x in enumerate(out))
        out.append(z/v[1])
    return residues(out,m)


@lru_cache(None)
def averages(p,s,c2,k):
    # I_r(c) with c=c2/2. The uniform error is in p^(s-1) Z_p.
    length = p**s
    mod = p**(2*s)
    sums = [0]*k
    for j in range(1,length+1):
        a = 2*j+c2
        if a % p:
            u = 2*pow(a,-1,mod) % mod
            x = 1
            for r in range(k):
                x = x*u % mod
                sums[r] += x
    return [Q(x % mod,length) for x in sums]


def boundary(p,d,m,i,k=3):
    assert m % p
    N = p**d*m
    c,u,v = jet(N,i,p,k+1)
    _,a,b = jet(N//p,0,1,k+1)
    scale = [x*N**2 for x in c]
    plus = ratio_vanishing([x-(-1)**i*y for x,y in zip(u,a)],scale,p**d)
    nv = [x-y for x,y in zip(linear(v,1+2*i,-2*p),linear(b,1,-2))]
    minus = ratio_vanishing(nv,linear(scale,1+2*i,-2*p),p**d)

    # Expand both closed limits independently at A=0. The possible division
    # by p at i=(p-1)/2 is covered by the extra average digit.
    s = d+2
    z = averages(p,s,2*i,k+1)
    x = averages(p,s,-i-2,k+1)
    y = averages(p,s,i-1,k+1)
    pos,neg = [],[]
    for t in range(k+1):
        pos.append(-Q(p,2)**t*((-1)**t*x[t]+y[t])/2)
        neg.append((2*p**t*z[t]+(2*p*neg[-1] if t else 0))/(1+2*i))
    assert plus == residues(pos,p**d)
    assert minus == residues(neg,p**d)
    return [p,d,m,i,plus,minus]


def center_block(n,p,h,mod,k,step):
    # Variable Y=(T/p^h)^2. C_j(1/2+step*T) = p^v u D(Y), D(0)=1.
    # Return scaled sums p^h S and a separately factored endpoint.
    D = [1]+[0]*k
    plus = [0]*(k+1)
    minus = [0]*(k+1)
    u,v = 1,0
    for j in range(n):
        a,e = unit(2*j+1,p)
        b,f = unit(2*j+2,p)
        assert h >= e and v >= 0
        c = u*pow(p,h+v,mod) % mod
        d = u*pow(p,h+v-e,mod)*pow(a,-1,mod) % mod
        for t,x in enumerate(D):
            plus[t] = (plus[t]+c*x) % mod
            minus[t] = (minus[t]+d*x) % mod
        w = (2*step*pow(p,h-e,mod)*pow(a,-1,mod))**2 % mod
        for t in range(k,0,-1):
            D[t] = (D[t]-w*D[t-1]) % mod
        u = u*(a*pow(b,-1,mod))**2 % mod
        v += 2*(e-f)
    return plus,minus,D,u,v


def center(p,d,m,k=3):
    assert m % p
    n = p**d*m
    h = 0
    while p**(h+1) <= 2*n:
        h += 1
    # C_n(1/2) is the square of the middle binomial divided by 16^n.
    # Its valuation is at most 2h by the factorial formula.
    mod = p**(3*d+1+3*h+2*h*k)
    a,b,D,u,v = center_block(n,p,h,mod,k,p)
    x,y,*_ = center_block(n//p,p,h,mod,k,1)
    assert 0 <= v <= 2*h
    if n <= 1000:
        assert u*p**v % mod == comb(2*n,n)**2*pow(16,-n,mod) % mod

    def read(top):
        out,scaled = [],[]
        for j,z in enumerate(top):
            t = (z-sum(w*D[j-r] for r,w in enumerate(scaled))) % mod
            scaled.append(t)
            q,rem = divmod(t,p**(1+h+2*d+2*h*j+v))
            assert rem == 0
            out.append(q*pow(u*m*m,-1,p**d) % (p**d))
        return out

    plus = read([p*(z-(-1)**((p-1)//2)*t) for z,t in zip(a,x)])
    minus = read([p*z-t for z,t in zip(b,y)])
    want1,want2 = special(p,d,k)
    assert plus == want1 and minus == want2
    return [p,d,m,v,plus,minus]


@lru_cache(None)
def special(p,d,k):
    # Average integer inverses with the trivial and odd mod-4 characters.
    s = d+1
    D = p**s
    mod = D*p**d
    a,b = [0]*(k+1),[0]*(k+1)
    for j in range(1,4*D+1):
        if j % p == 0 or (j > D and j % 2 == 0):
            continue
        chi = (0,1,0,-1)[j % 4]
        u = pow(j,-1,mod)
        v = u*u % mod
        x = 1
        for r in range(k+1):
            a[r] += chi*x*u % mod
            x = x*v % mod
            if j <= D:
                b[r] += x
    plus,minus = [],[]
    for r in range(k+1):
        t = 2**(2*r+3)
        x = -p**(2*r)*t*a[r]*pow(4,-1,mod) % mod
        y = -p**(2*r)*(t-1)*b[r] % mod
        assert x % D == y % D == 0
        plus.append(x//D)
        minus.append(y//D)
    return plus,minus


def report(cases,labels):
    data = json.dumps(cases,separators=(',',':')).encode()
    return dict(columns=labels, count=len(cases), sha256=sha256(data).hexdigest(),
                samples=cases[:2]+cases[-2:])


def main():
    ends = [boundary(p,d,m,i)
            for p,d,m in [(5,1,1),(5,1,13),(5,2,3),(7,1,4),(7,2,1),
                          (11,1,6),(13,1,7),(5,3,3)] for i in range(p)]
    half = [center(p,d,m)
            for p,d,m in [(5,1,1),(5,1,313),(5,2,13),(5,4,1),(5,6,1),
                          (7,1,25),(7,2,4),(7,4,1),(11,2,6),(11,3,1),(13,2,1)]]
    return dict(boundary=report(ends,["p","d","m","i","plus","minus"]),
                center=report(half,["p","d","m","v_p(C_N)","plus","minus"]),
                deep_center=[half[4],half[7]])


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("run with assertions enabled")
    print(json.dumps(main(),sort_keys=True,indent=2))
