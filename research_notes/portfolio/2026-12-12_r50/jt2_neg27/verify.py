"""Deterministic WZ and rank certificates plus finite tests of both cutoffs."""
from fractions import Fraction as Q
from hashlib import sha256
from math import comb, factorial, gcd, prod
import json


def split(n,p):
    assert n
    k = 0
    while n % p == 0:
        n //= p
        k += 1
    return n,k


def nu(x,p):
    if x == 0:
        return 10**9
    return split(x.numerator,p)[1]-split(x.denominator,p)[1]


def modq(x,m):
    return x.numerator*pow(x.denominator,-1,m) % m


def check_wz():
    def w(x,y):
        return 6*x+15*y+4

    def g(x,y):
        return Q(-y*(12*x+3*y+5),1+2*x+y)

    pairs = 0
    for x in range(5):
        for y in range(5):
            a = Q(2*(3*x+1)*(3*x+2)*(2*x+2*y+1),
                  9*(1+x+y)*(1+2*x+y)*(2+2*x+y))
            b = Q(-2*(2*x+2*y+1)*(3*y+1)*(3*y+2),
                  9*(1+y)*(1+x+y)*(1+2*x+y))
            assert w(x,y)-a*w(x+1,y) == b*g(x,y+1)-g(x,y)
            pairs += 1
    return pairs


def row(r):
    # Use exact rational values before scaling an entire functional.
    x = Q(-2*r-1,2)
    b = [Q(1)]
    for j in range(r):
        b.append(b[-1]*Q(-8*(j-r)*(3*j+1)*(3*j+2),
                         9*(j+1)*(2*j+1-2*r)*(j-2*r)))
    target = prod(Q((6*j-1)*(6*j+1),(6*j-3)**2) for j in range(1,r+1))
    assert sum(v*(6*x+15*j+4) for j,v in enumerate(b)) == target
    mu = [sum(v*j**k for j,v in enumerate(b)) for k in range(4)]
    a = [x**(d-k)*mu[k] for d in range(4) for k in range(d+1)]
    return a,b


def det(rows):
    r = [list(line) for line in rows]
    out = Q(1)
    for k in range(len(r)):
        z = next(j for j in range(k,len(r)) if r[j][k])
        if z != k:
            r[z],r[k] = r[k],r[z]
            out = -out
        out *= r[k][k]
        for j in range(k+1,len(r)):
            t = r[j][k]/r[k][k]
            r[j] = [x-t*y for x,y in zip(r[j],r[k])]
    return out


def rank():
    data = [row(r) for r in range(25)]

    def matrix(indices,skip,p=None):
        mat,exps = [],[]
        for r in indices:
            a,b = data[r]
            a = a[:skip]+a[skip+1:]
            if p:
                e = max(0,-min(nu(x,p) for x in b))
                exps.append(e)
                assert all(nu(x*p**e,p) >= 0 for x in b)
                a = [x*p**e for x in a]
            mat.append(a)
        return det(mat),exps

    d8,d9 = [matrix(list(range(8))+[r],9)[0] for r in (8,9)]
    u = gcd(d8.numerator,d9.numerator)
    assert u == 2**57*5**2
    rows = []
    for p,indices in [(5,[0,1,2,3,5,8,9,10,19]),(7,list(range(8))+[13]),
                      (11,list(range(9))),(13,list(range(8))+[9]),(17,list(range(9)))]:
        skip = 8 if p == 5 else 9
        d,exps = matrix(indices,skip,p)
        assert nu(d,p) == 0
        rows.append(dict(p=p,rows=indices,exponents=exps,deleted_index=skip,
                         determinant_mod_p=modq(d,p)))
    return dict(d8=str(d8),d9=str(d9),numerator_gcd=u,small_primes=rows,
                terminal_rows=len(data))


def singular():
    """Project two exact interpolation polynomials in the z=1 gauge at p=5."""
    def coefficient(j):
        return Q(comb(2*j,j)**2*comb(3*j,j),108**j)

    def interpolate(values):
        coeffs = [Q(0)]*len(values)
        basis = [Q(1)]
        for k in range(len(values)):
            c = values[0]/factorial(k)
            for i,v in enumerate(basis):
                coeffs[i] += c*v
            basis = [(basis[i-1] if i else 0)-(k*basis[i] if i<len(basis) else 0)
                     for i in range(len(basis)+1)]
            values = [y-x for x,y in zip(values,values[1:])]
        return coeffs

    def project(coeffs):
        a = [Q(1,9),Q(13,18),Q(3,2),Q(1)]
        for n in range(len(coeffs)-1,1,-1):
            j = n-2
            q = coeffs[n]/(j+Q(3,2))
            # The degree j+3 term cancels before this subtraction.
            for k in range(j+1):
                for i,t in enumerate(a):
                    if k+i <= n:
                        coeffs[k+i] -= q*t*comb(j,k)
            assert coeffs[n] == 0
        return coeffs[:2]

    cols = []
    for k in range(2):
        values = [sum(coefficient(5*s+i)*(5*s+i)**k for i in range(5))
                  /coefficient(s) for s in range(32)]
        cols.append(project(interpolate(values)))
    mat = [[modq(x,5**9) for x in line] for line in zip(*cols)]
    assert nu(det(cols),5) == 2
    assert min(nu(x,5) for row in cols for x in row) == 0
    return dict(modulus=5**9, matrix=mat, determinant_valuation=2, samples_per_column=32)


def harmonic(p,d):
    P = p**d
    return (-1)**(d*(p//3))*sum(pow(x,-2,P) for x in range(1,P//3+1) if x % p) % P


def exact_cases():
    # Independent binomial inputs for W216 and the negative argument.
    out = []
    for p in (5,7,11,13,17,19):
        for m in (1,2,3,4,8,13,24):
            for d in range(1,5):
                n = p**d*m
                if m % p == 0 or n > 650:
                    continue
                eps = (-1)**(p//3)
                H = harmonic(p,d)

                def integer(j):
                    return comb(2*j,j)**2*comb(3*j,j)

                last = integer(n)
                v = nu(last,p)
                modulus = p**(4*d+v)
                s,t = 0,0
                for j in range(n):
                    a = integer(j)*(1-p*eps*(j < n//p))
                    s = (s+a*(6*j+1)*pow(216,-j,modulus)) % modulus
                    t = (t+a*(15*j+4)*pow(-27,-j,modulus)) % modulus
                assert (s+15*n**3*last*pow(216,-n,modulus)*H) % modulus == 0
                assert (t+6*n**3*last*pow(-27,-n,modulus)*H) % modulus == 0
                assert (5*t-2*pow(-8,n,modulus)*s) % modulus == 0
                out.append([p,d,m,v,s,t])
    return out


def shifted():
    # Direct two-variable remainder at a positive integer, and dual value at Y=0.
    def V(n,x):
        z,total = Q(1),Q(0)
        for j in range(n):
            total += z*(6*x+15*j+4)
            z *= Q(-2*(2*x+2*j+1)*(3*j+1)*(3*j+2),
                   9*(j+1)*(j+x+1)*(j+2*x+1))
        return total,z

    def C(n):
        return Q(comb(2*n,n)*comb(3*n,n),27**n)

    def S(n):
        return sum(C(j)*Q(12*j+5,2*j+1) for j in range(n))

    rows = []
    for p,depth in [(5,2),(7,2),(11,1),(13,1)]:
        eps = (-1)**(p//3)
        for x in (1,2,3,5,7):
            target = (S(p*x)-eps*S(x))/(2*(p*x)**2*C(p*x))
            assert nu(target,p) >= 0
            for e in range(depth+1):
                n = p**e
                t,b = V(p*n,p*x)
                s,_ = V(n,x)
                got = (t-eps*p*C(x)*s/C(p*x))/(p**3*n*(n+x)*(n+2*x)*b)
                assert nu(got-target,p) >= e+1
                rows.append([p,x,n,modq(got,p**(e+1)),modq(target,p**(e+1))])
    return rows


def many(p,cap):
    # Long sums, with valuation separate from the running unit.
    eps = (-1)**(p//3)
    endpoints = [(d,m) for d in range(1,9)
                 for m in (1,2,3,4,8,13,24,31,63,124,313)
                 if m % p and m*p**d <= cap]
    stops = {p**j*m for d,m in endpoints for j in (d-1,d)}
    top = max(stops)
    h = 0
    while p**(h+1) <= 3*top:
        h += 1
    mod = p**(4*max(d for d,m in endpoints)+3*h)
    val,u,total = 0,1,0
    records = {}
    for j in range(top+1):
        if j in stops:
            records[j] = total,val,u
        if j == top:
            break
        total = (total+(15*j+4)*u*p**val) % mod
        a,i = split(-2*(2*j+1)*(3*j+1)*(3*j+2),p)
        b,k = split(9*(j+1)**3,p)
        u = u*a*pow(b,-1,mod) % mod
        val += i-k
        assert 0 <= val <= 3*h
    H = {d:harmonic(p,d) for d in sorted(set(d for d,m in endpoints))}
    out = []
    for d,m in endpoints:
        n = m*p**d
        a,v,u = records[n]
        diff = a-eps*p*records[n//p][0]
        predicted = -6*n**3*u*p**v*H[d]
        assert (diff-predicted) % p**(4*d) == 0
        extra_match = (diff-predicted) % p**(4*d+v) == 0
        assert extra_match
        out.append([p,d,m,v,H[d],diff % p**(4*d+v),int(extra_match)])
    return out


def summary(rows,labels):
    digest = sha256(json.dumps(rows,separators=(',',':')).encode()).hexdigest()
    return dict(count=len(rows),columns=labels,sha256=digest,
                samples=rows[:2]+[max(rows,key=lambda r:r[3])]+rows[-2:])


def main():
    direct = exact_cases()
    fast = [row for p,cap in [(5,78125),(7,16807),(11,14641),(13,28561),
                              (17,4913),(19,6859),(43,1849),(389,389),(1999,1999)]
            for row in many(p,cap)]
    return dict(WZ_grid=check_wz(),rank=rank(),singular=singular(),
                direct=summary(direct,["p","d","m","v","W216_diff","neg27_diff"]),
                shifted=summary(shifted(),["p","X","n","L_Xn","L_X0"]),
                recurrence=summary(fast,["p","d","m","v","harmonic","neg27_diff","extra_match"]),
                unmatched_extra=[r for r in fast if not r[-1]],
                prime_power_samples=[r for r in fast if r[2] == 1 and (r[0]==5 or r[1]>=4)])


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("run with assertions enabled")
    print(json.dumps(main(),sort_keys=True,indent=2))
