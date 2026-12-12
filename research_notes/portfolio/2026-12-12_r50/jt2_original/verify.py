"""Independent finite reconstruction of W216 and the frozen divided second digit."""
from fractions import Fraction as F
from hashlib import sha256
from math import gcd, isqrt, prod
import json


def exact():
    # Both sides, after clearing the displayed denominator, have degree <=4
    # separately in h and i. Check on a full 5 x 5 grid with regular endpoints.
    for h in range(6,11):
        for i in range(5):
            w = 6*i-6*h-2
            coeff = F((i-h)*(3*i+1)*(3*i+2), 9*(i+1)*(2*i+1-2*h)*(i-2*h))
            ratio = F(2*(h-i)*(36*h*h-1), 9*(2*h-2*i-1)*(i-2*h)*(i-2*h+1))
            g = lambda j: F(j*(12*h-12*j-2), j-2*h)
            assert w-ratio*(w+6) == coeff*g(i+1)-g(i)

    rows = []
    for r in range(7):
        x = F(-2*r-1, 2)
        weights = [F(1)]
        for i in range(r):
            weights.append(weights[-1]*(i-r)*(3*i+1)*(3*i+2)
                           /(9*(i+1)*(2*i+1-2*r)*(i-2*r)))
        basis = [(0,0), (1,0), (0,1), (2,0), (1,1), (0,2)]
        rows.append([sum(w*x**i*q**j for q,w in enumerate(weights)) for i,j in basis])
        assert sum(v*(6*j-6*r-2) for j,v in enumerate(weights)) == -2*prod(
            F(36*i*i-1,(6*i-3)**2) for i in range(1,r+1))
    det = []
    for r in (5,6):
        a = [row[:] for row in rows[:5]+[rows[r]]]
        d = 1
        for j in range(6):
            pivot = next(i for i in range(j,6) if a[i][j])
            if j != pivot:
                d = -d
                a[pivot],a[j] = a[j],a[pivot]
            d *= a[j][j]
            for i in range(j+1,6):
                f = a[i][j]/a[j][j]
                a[i] = [v-f*w for v,w in zip(a[i],a[j])]
        det.append(d)
    assert gcd(*(d.numerator for d in det)) == 2**16
    assert [d.denominator for d in det] == [3**25*5*7**3, 3**26*7**2*11**2]
    return dict(grid=25, short_sums=7, minors=list(map(str,det)))


def block(p):
    modulus = p**3
    red = lambda c: c.numerator*pow(c.denominator,-1,modulus) % modulus
    sign = 1 if p % 3 == 1 else -1
    half = p//2
    u = sign*(-1)**half*pow(3,-3*half,modulus) % modulus

    def unit(a):
        a = red(a)
        value = 1
        for j in range(p):
            if (a+j) % p:
                value = value*(a+j) % modulus
        return value

    k = (pow(2,1-p,modulus)*unit(F(1,2))*unit(F(1,3))*unit(F(2,3))
         * pow(unit(1),-3,modulus)) % modulus
    assert u % p == k % p == 1

    def evaluate(x,y):
        s,t = red(p*x),red(p*y)
        b = 1
        out = 1+6*s+6*t
        for i in range(p-1):
            top = (2*i+1+2*s+2*t)*(3*i+1+3*t)*(3*i+2+3*t)
            bottom = 36*(1+i+t)*(1+i+t+s)*(1+i+t+2*s)
            b = b*top*pow(bottom,-1,modulus) % modulus
            out += b*(1+6*i+6+6*s+6*t)
        return out % modulus

    assert evaluate(0,0) == sign*p % modulus
    if p >= 13:
        for x,y in ((F(-13,2),6), (F(-5,6),F(2,3)), (F(5,7),F(13,11))):
            target = sign*p*(1+6*red(x)+6*red(y))*(1-2*(u-1)*red(x)-(k-1)*red(y))
            assert evaluate(x,y) == target % modulus


def ports(p):
    m = (p-1)//6
    n = 2*m
    modulus = p**3
    half = pow(2,-1,modulus)

    # A pair (a,b) means a+b*t, with t^2=1/2, before reducing mod p.
    def mul(x,y):
        u,v = x
        a,b = y
        return (u*a+v*b*half) % modulus, (u*b+v*a) % modulus

    def add(x,y):
        return (x[0]+y[0]) % modulus, (x[1]+y[1]) % modulus

    def scale(a,x):
        return x[0]*a % modulus,x[1]*a % modulus

    t = (0,1)
    leg = [(1,0),t]
    for j in range(1,2*n):
        a = add(scale(2*j+1,mul(t,leg[j])), scale(-j,leg[j-1]))
        leg.append(scale(pow(j+1,-1,modulus),a))
    deriv = scale(2*n,add(leg[n-1],scale(-1,mul(t,leg[n]))))
    slope = deriv[1]  # P_n'(t)/t
    assert deriv[0] == leg[n][1] == 0
    assert leg[n][0] % p == 0 and slope % p

    # Generalized B from the full hypergeometric polynomial at (1-t)/2.
    bary = 0,0
    coeff = 1,0
    for i in range(p):
        bary = add(bary,coeff)
        if i < p-1:
            c = (3*i+1)*(3*i+2)*pow(18*(i+1)**2,-1,modulus)
            coeff = scale(c,mul((1,-1),coeff))
    assert bary[1] % (p*p) == 0
    assert (3*bary[0]-leg[2*n][0]-2*leg[n][0]) % (p*p) == 0
    assert (3*bary[0]*slope+p) % (p*p) == 0

    def phi(x):
        v = [1]
        for i in range(1,p):
            v.append(v[-1]*(i-1-x)*(i-1-2*x)*pow(2*i*i,-1,modulus) % modulus)
        return sum(v) % modulus, sum((12*j+1)*w for j,w in enumerate(v)) % modulus

    # Central interpolation at t=-1/6 in x=m+p*t. The cutoff is always p-1.
    g,h = [(v0-(v1-v2)*pow(12,-1,modulus)+(v1+v2-2*v0)*pow(72,-1,modulus))
           % modulus for v0,v1,v2 in zip(phi(m),phi(m+p),phi(m-p))]
    raw = [1]
    for j in range(1,p):
        raw.append(raw[-1]*(6*j-5)*(3*j-2)*pow(36*j*j,-1,modulus) % modulus)
    assert sum(raw) % modulus == g
    assert sum((12*j+1)*v for j,v in enumerate(raw)) % modulus == h
    assert g % p == 0 and (h+3*slope) % p == 0
    assert (bary[0]-g) % (p*p) == 0

    # Direct finite factorial products, no recurrence for C_j.
    reflected = [None]
    for j in range(1,m+1):
        numerator = pow(36,j-1,p)*prod(i*i for i in range(1,j))
        denominator = prod((6*i-1)*(3*i-1) for i in range(1,j+1))
        val = numerator*pow(denominator,-1,p) % p
        assert raw[p-j] == p*p*val
        reflected.append(val)
    r = 2*sum(raw[i]*sum((1+6*(i-j))*reflected[j] for j in range(1,i+1))
              for i in range(1,m+1)) % p
    assert (g*h-p-p*p*r) % modulus == 0
    assert (g//p*h-1)//p % p == r

    # Norm integral from the antiderivative of (1-t^2/2)^j.
    integral = [1]
    for i in range(1,n+1):
        integral.append((pow(2,-i,p)+2*i*integral[-1])*pow(2*i+1,-1,p) % p)
    a = [1]
    for i in range(m):
        a.append(a[-1]*(i-m)*(2*m+1+2*i)*pow(2*(i+1)**2,-1,p) % p)
    norm = sum(x*y*integral[i+j] for i,x in enumerate(a) for j,y in enumerate(a)) % p
    assert (9*(leg[n][0]//p)*slope-2*norm-3) % p == 0
    return p,g//p,h % (p*p),r,norm


def main():
    limit = 1800
    primes = [p for p in range(5,limit+1) if all(p % j for j in range(2,isqrt(p)+1))]
    answers = []
    for p in primes:
        block(p)
        if p % 24 in (13,19):
            answers.append(ports(p))
    assert len(primes) == 276 and len(answers) == 73
    assert [p for p,g,h,r,n in answers if r == 0] == [13,1171]
    return dict(exact=exact(), limit=limit, primes=len(primes),
                shifted_trials=3*sum(p>=13 for p in primes),
                plus_13=sum(x[0] % 24 == 13 for x in answers),
                plus_19=sum(x[0] % 24 == 19 for x in answers),
                columns=["p","G_mod_p2","h_mod_p2","R_mod_p","I_div_t_mod_p"],
                sha256=sha256(repr(answers).encode("ascii")).hexdigest(),
                rows=answers)


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("run without Python optimization")
    print(json.dumps(main(),sort_keys=True,indent=2))
