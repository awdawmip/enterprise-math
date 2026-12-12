"""Independent tests of the Laurent reduction, moving Legendre transfer and actual p^2 cutoff."""
from fractions import Fraction as F
from hashlib import sha256
from math import comb, isqrt
import json


def finite():
    # Direct rational terms at regular inputs, including the terminal x-boundary.
    count = 0
    for y in [F(2,7), F(1,2), F(3,2), F(9,4)]:
        for n in (1,2,4,7):
            def partial(x,v):
                a,total = F(1),F(0)
                for j in range(n):
                    t = v+j
                    total += a*(1+6*x+6*t)
                    a *= (x+t+F(1,2))*(t+F(1,3))*(t+F(2,3))
                    a /= 2*(1+t)*(1+t+x)*(1+t+2*x)
                return total,a

            def move(a,v,x):
                return (a*4*(x+F(1,3))*(x+F(2,3))*(x+v+F(1,2))
                        / ((1+x+v)*(1+2*x+v)*(2+2*x+v)))

            def t_trunc(v,k):
                a,total = F(1),F(0)
                for j in range(k):
                    total += a*2*v*(3*j+3*v+2)/(1+2*j+v)
                    a = move(a,v,j)
                return total,a

            base,bn = partial(0,y)
            for k in (1,2,6,13):
                t,prod = t_trunc(y,k)
                shifted = t_trunc(y+n,k)[0]
                assert base == 2*t-2*bn*shifted+prod*partial(k,y)[0]
                count += 1
    return count


def block(p,n):
    # Keep b_i as a p-adic valuation and a separate unit.
    modulus = p**8
    val,unit,w = 0,1,0
    for i in range(n):
        assert val >= 0
        w = (w+(6*i+1)*unit*p**val) % modulus
        u = (2*i+1)*(3*i+1)*(3*i+2)
        v = 36*(i+1)**3
        while u % p == 0:
            u //= p
            val += 1
        while v % p == 0:
            v //= p
            val -= 1
        unit = unit*u*pow(v,-1,modulus) % modulus
    assert val == 0 and 18*unit % p == 1
    return w,unit


def direct(p):
    e = 1 if p % 3 == 1 else -1
    w1 = block(p,p)[0]
    w2,b = block(p,p*p)
    if p in (5,7,11):
        mod = p**8
        coeff = lambda j: comb(2*j,j)**2*comb(3*j,j)*pow(216,-j,mod) % mod
        assert b == coeff(p*p)
        assert w2 == sum((6*j+1)*coeff(j) for j in range(p*p)) % mod
    d,rem = divmod(w2-e*p*w1,p**6)
    assert rem == 0
    return d*pow(18*b,-1,p*p) % (p*p)


def rising_laurent(p):
    # Product formula. Factor out exactly the two exceptional linear terms
    # p+Y and p+2Y, only when they occur.
    mod = p*p
    h,r = p//2,p//3
    last = p-1-r
    coeff,total = 1,0
    v = [1,-1,1,-1]  # 1/(1+Y)

    def multiply(a,b):
        for i in (3,2,1,0):
            v[i] = (a*v[i]+(b*v[i-1] if i else 0)) % mod

    def divide(a,b):
        for i in (0,1,2,3):
            v[i] = (v[i]-(b*v[i-1] if i else 0))*pow(a,-1,mod) % mod

    for j in range(last+1):
        order = 3 if j == h else 2
        factor = 2 if j > h else 1
        if j >= h:
            assert coeff % p == 0
        total += 2*coeff*factor*((3*j+2)*v[order]+3*v[order-1])
        if j == last:
            break
        coeff = coeff*(3*j+1)*(3*j+2)*pow(9*(j+1)**2,-1,mod) % mod
        if j != h:
            multiply(2*j+1,2)
        multiply(2*(j+1)**2,0)
        divide(j+1,1)
        divide(2*j+2,1)
        if j+1 != h:
            divide(2*j+3,1)
    return total % mod


def legendre(p):
    # Two-state recurrence. Index 0 is degree -1, index 4 is degree 3.
    m = p*p
    def lin(v,a,b):
        return [(a*c+(b*v[i-1] if i else 0)) % m for i,c in enumerate(v)]

    def div(v,a):
        out = []
        for c in v:
            out.append((c-(out[-1] if out else 0))*pow(a,-1,m) % m)
        return out

    def plus(v,w):
        return [(a+b) % m for a,b in zip(v,w)]

    def scale(v,t):
        return [a*t % m for a in v]

    r,h = p//3,p//2
    last = p-1-r
    z = [0,1,0,0,0]
    u,w = z,z
    g = {}
    for n in range(1,last+1):
        if n == h+1:
            assert w[0] == 0
            q = plus(scale(w,-1),scale(w[1:]+[0],2*p))
        else:
            q = div(lin(w,2*n-1,-1),2*n-1)
        v = lin(plus(scale(u,2),scale(q,-1)),0,2*n)
        t = div(div(plus(v,[0,0,0,2,0]),2*n),n)
        u,w = plus(scale(u,-1),t),plus(q,t)
        if n in (r,last):
            g[n] = plus(scale(u,3),div(lin(w,1,3),2*n+1))[3]
    return (2*g[r]+g[last])*pow(3,-1,m) % m


def test(p):
    m,r = p*p,p//3
    e = (-1)**r
    q = (pow(216,p-1,p**3)-1)//p
    sr = sum(pow(i,-2,m) for i in range(1,r+1)) % m
    s = sum(pow(i,-2,m) for i in range(1,p)) % m
    harmonic = sum(pow(i,-2,m) for i in range(1,m//3+1) if i % p) % m
    assert (3*harmonic-e*(3*sr-13*s)) % m == 0
    a = direct(p)
    t = rising_laurent(p)
    assert t == legendre(p)
    predicted = (e*(3*q*q-10*p*q**3*pow(3,-1,m)-10*s)-t)*pow(9,-1,m) % m
    assert a == predicted
    proposed = -5*pow(6,-1,m)*harmonic % m
    return p,t,q,s,sr,a,predicted,proposed


def main():
    primes = [p for p in range(5,202) if all(p % k for k in range(2,isqrt(p)+1))]
    cases = [test(p) for p in primes]
    return dict(rational_identities=finite(), count=len(cases),
                columns=["p","T3","q216","S_pminus1","S_r","direct","Laurent","proposed"],
                mismatches=[p for p,*v in cases if v[-1] != v[-2]],
                samples=cases[:6]+cases[-1:],
                digest=sha256(json.dumps(cases,separators=(',',':')).encode()).hexdigest())


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("run without Python optimization")
    print(json.dumps(main(),sort_keys=True,indent=2))
