"""Exact projected-row counts, extremum certificate and rational limiting moments."""
from fractions import Fraction as F
from functools import lru_cache
from math import gcd, comb, factorial
import json
from collections import Counter


def divs(d):
    return [i for i in range(1,d+1) if d%i==0]


@lru_cache(None)
def phi(d):
    a=[-1]+[0]*(d-1)+[1]
    for e in divs(d)[:-1]:
        b=phi(e)
        q=[0]*(len(a)+1-len(b))
        for i in reversed(range(len(q))):
            q[i]=a[i+len(b)-1]
            if q[i]:
                for j,z in enumerate(b):
                    a[i+j]-=q[i]*z
        assert not any(a)
        a=q
    return tuple(a)


@lru_cache(None)
def rows(d):
    p=phi(d)
    v=[1]+[0]*(len(p)-2)
    cols=[]
    for _ in range(d):
        cols.append(v)
        v=[z-v[-1]*w for z,w in zip([0]+v[:-1],p[:-1])]
    assert v==cols[0]
    return tuple(zip(*cols))


def key(v):
    v=tuple(v)
    g=gcd(*v)
    if not g:
        return ()
    if next(i for i in v if i)<0:
        g=-g
    return tuple(i//g for i in v)


def flip(row,t):
    return [row[(t-i)%len(row)] for i in range(len(row))]


@lru_cache(None)
def uv(d):
    a=rows(d)
    assert max(abs(x) for row in a for x in row)==1
    u,v=[],[]
    for t in range(d):
        b=[flip(row,t) for row in a]
        u.append(len(set(map(key,a))|set(map(key,b))))
        v.append(len({key(i+j for i,j in zip(x,y)) for x,y in zip(a,b)}-{()}))
    return u,v


def direct(r,t):
    seen=set()
    def collect(w):
        z=key(i+j for i,j in zip(w,flip(w,t)))
        if z:
            seen.add(z)
    for d in divs(r):
        for j in range(d):
            collect([int(i%d==j) for i in range(r)])
    q=len(seen)
    for d in divs(r):
        for w in rows(d):
            collect(w*(r//d))
    return q,len(seen)


def formula(r,t):
    ds=divs(r)
    n=sum(d%2 for d in ds)
    a=(sum(ds)+(1 if r%2 else (-1 if t%2 else 3))*n)//2
    full=a-1
    for d in ds:
        s=gcd(d,30)
        h=d//s
        u,v=uv(s)
        for i in range(h):
            j=(t-i)%h
            m=((t-i-j)//h)%s
            if i==j:
                full+=v[m]
            if i<j:
                full+=u[m]
    return a,full


S=[sum(uv(d)[0][m%d] for d in [2,6,10,30]) for m in range(30)]
assert S[:15]==S[15:]
S=S[:15]


def L(j):
    return S[(j-1)%15]


def cert():
    # L is linear between knots, H is bounded below by retaining 7 terms.
    def lower(j):
        total=18
        for i in range(7):
            k,r=divmod(j,2**i)
            total+=2**i*L(k)+r*(L(k+1)-L(k))
        return F(total,128)
    return min((lower(j),F(j,64)) for j in range(960) if abs(j-512)>=8)


def solve(r,s,rhs):
    # The same (r,s) block of the moment system.
    a=[]
    for j in range(15):
        row=[F(int(i==j)) for i in range(15)]
        for b in range(2):
            row[(2*j+b)%15]-=F(1,2**(r+s+1))
        a.append(row+[rhs[j]])
    for j in range(15):
        assert a[j][j]
        a[j]=[v/a[j][j] for v in a[j]]
        for i in range(15):
            if i!=j and a[i][j]:
                a[i]=[v-a[i][j]*w for v,w in zip(a[i],a[j])]
    return [row[-1] for row in a]


def moments(n):
    table={(r,0):[F(1,r+1)]*15 for r in range(n+1)}
    for s in range(1,n+1):
        for r in range(n+1-s):
            rhs=[F(0)]*15
            for j in range(15):
                for b in (0,1):
                    h=(2*j+b)%15
                    y=F(L(j+1)-L(j),120)
                    x=F(4,5)+F(L(j),60)+b*y
                    for k in range(s+1):
                        for i in range(r+1):
                            if k==s and i==r or i<r and b==0:
                                continue
                            v=F(comb(s,k)*comb(r,i),2**(1+r+k))
                            for l in range(s-k+1):
                                rhs[j]+=v*comb(s-k,l)*x**(s-k-l)*y**l*table[i+l,k][h]
            table[r,s]=solve(r,s,rhs)
    return [sum(table[0,s])/15 for s in range(n+1)]


def cutoff(m):
    n=len(m)-1
    assert n%2==0
    low=sum(F(2,(2*k+1)*3**(2*k+1)) for k in range(24))
    up=low+F(9,4*49*3**49)
    def rate(c,extent):
        total=0
        for k in range(1,n+1-extent):
            z=(up if ((k%2==1)==bool(extent)) else low)
            p=[F(1),z]+[F(1, j-1)*(1-F(1,2**(j-1))) for j in range(2,k+1)]
            y=sum(comb(k,i)*p[i]*p[k-i] for i in range(k+1))
            total+=(-1)**(k+1)*m[k]*c**k*y/factorial(k)
        return total
    d=10**9
    lo,hi=0,d
    while hi-lo>1:
        j=(lo+hi)//2
        if rate(F(j,d),0)>F(3,10):
            hi=j
        else:
            lo=j
    while rate(F(lo,d),1)>=F(3,10):
        lo-=1
    assert rate(F(lo,d),1)<F(3,10)<rate(F(hi,d),0)
    return [lo,hi,d]


if __name__=='__main__':
    assert __debug__
    rs=[r for r in range(1,61) if 7680%r==0 or 180%r==0]
    cases=[(r,t) for r in rs for t in range(r)]+[(r,t) for r in (120,180,240,256) for t in (1,2,23,46)]
    for r,t in cases:
        assert direct(r,t)==formula(r,t),(r,t)
    m=moments(12)
    assert m[1]==F(1087,450)
    assert cert()==(F(2793,128),F(17,2))
    out={'cases':len(cases),'S':S,'min_exterior':list(map(str,cert())),
         'moments':list(map(str,m)),
         'D_C_30_cutoff':[cutoff([F(8,5)**k for k in range(13)]), cutoff(m)],
         'R240':{str(s):sorted(Counter(formula(240,s*t) for t in range(240) if gcd(t,240)==1).items()) for s in (1,2)}}
    print(json.dumps(out,separators=(',',':')))
