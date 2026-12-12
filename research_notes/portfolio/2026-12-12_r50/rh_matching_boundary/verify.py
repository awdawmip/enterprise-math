"""Rational certificate for an actual simple zero and algebraic checks on moving profiles."""
from fractions import Fraction as F
from math import comb, factorial, prod
import json


def add(x,y):
    return x[0]+y[0],x[1]+y[1]


def mul(x,y):
    return x[0]*y[0]-x[1]*y[1],x[0]*y[1]+x[1]*y[0]


def scale(a,x):
    return a*x[0],a*x[1]


def sq(x):
    return x[0]**2+x[1]**2


def inv(x):
    return scale(1/sq(x),(x[0],-x[1]))


def log_floor(n,d):
    assert 0 <= 3*n <= d and d > 0
    return sum((2*S*n**j)//(j*d**j) for j in range(1,80,2))


def power(n,s):
    # Approximation to n^(-s), using floors separately in each coordinate.
    k = n.bit_length()-1
    t = k*log_floor(1,3)+log_floor(n-2**k,n+2**k)
    x = tuple((-v*t)//128 for v in s)
    assert sq(x) <= S*S//4
    term = total = (S,0)
    for j in range(1,37):
        term = tuple(a//(j*S) for a in mul(term,x))
        total = add(total,term)
    for _ in range(7):
        total = tuple(a//S for a in mul(total,total))
    return scale(F(1,S),total)


S = 10**36


def em(s):
    n = 64
    assert F(1,2) <= s[0] <= F(3,4) and sq(s) < 15**2
    value = (F(0),F(0))
    for j in range(1,n):
        value = add(value,power(j,s))
    b = [F(1)]
    for j in range(1,17):
        b.append(-sum(comb(j+1,i)*v for i,v in enumerate(b))/(j+1))
    assert b[2] == F(1,6) and b[16] == -F(3617,510)
    c = add(scale(n,inv(add(s,(-1,0)))),(F(1,2),0))
    rising = (F(1),F(0))
    for j in range(1,17):
        rising = mul(rising,add(s,(j-1,0)))
        if j%2 == 1:
            c = add(c,scale(b[j+1]/(factorial(j+1)*n**j),rising))
    assert sq(c) <= 100**2
    tail = F(4*8,15)*F(32,6*n)**16
    assert tail + F(163*10**7,S) < F(1,10**15)
    return add(value,mul(c,power(n,s)))


def simple():
    assert F(2*9,81*8*3**81) < F(1,S)
    assert F(2,factorial(37)) < F(1,S)
    assert 3**7*(36*84+2) < 10**7
    s = F(1,2),F("14.134725141735")
    h = F(1,10**5)
    r = F(1,10**7)
    center = em(s)
    point = em(add(s,(h,0)))
    assert sq(center) < F(1,10**11)**2
    assert sq(point) > F(78,10**7)**2
    err = F(1,10**15)
    a,b = F(1,10**11)+err, F(78,10**7)-err
    remainder = lambda x: 65*(4*x)**2/(1-4*x)
    assert (b-a-remainder(h))/h > F(3,4)
    assert a+remainder(r) < 3*r/4

    def bounds(z):
        d = 10**15
        return [[v*d//1-1,v*d//1+2] for v in z]
    return dict(center=list(map(str,s)), radius=str(r), shift=str(h),
                scale=10**15,zeta_center=bounds(center),zeta_shift=bounds(point),
                derivative_modulus_lower="3/4", zero_count_with_multiplicity=1)


def profile(z,nodes,m):
    # Complete homogeneous polynomials in the factors z/(z+A_i), including A_0=0.
    c = [F(1)]+[F(0)]*(m-1)
    for a in [F(0)]+nodes:
        for j in range(1,m):
            c[j] += c[j-1]*z/(z+a)
    return sum(c)/z*prod((1+a)/(z+a) for a in nodes)


def packets():
    exact = 0
    endpoints = 0
    for k in range(3,9):
        for m in range(1,17):
            for z in (F(3,5),F(7,3)):
                assert profile(z,[],m) == m/z
                assert profile(z,[F(0)]*k,m) == comb(m+k,k+1)/z**(k+1)
                endpoints += 2
                for t in (1,10**7):
                    for a in ([F(j,11) for j in range(1,k+1)],
                              [F(1)+F(j,10**8) for j in range(1,k+1)],
                              [F(10**j,10**(k//2)) for j in range(1,k+1)]):
                        h = [F(0)]+[u/t for u in a]
                        w = z/t
                        vals = [-m/w]+[((w/(w+x))**m-1)/x for x in h[1:]]
                        for j in range(1,k+1):
                            vals = [(v-u)/(h[i+j]-h[i])
                                    for i,(u,v) in enumerate(zip(vals,vals[1:]))]
                        left = (-1)**(k+1)*prod(x+F(1,t) for x in h[1:])*vals[0]/t
                        assert left == profile(z,a,m)
                        exact += 1
    return dict(moving=exact, compact_endpoints=endpoints)


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("run without Python optimization")
    print(json.dumps(dict(simple=simple(), packets=packets()),sort_keys=True,indent=2))
