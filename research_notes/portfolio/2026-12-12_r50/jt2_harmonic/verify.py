"""Regression of the independent W216, coefficient, harmonic and divided-limit paths."""
from fractions import Fraction as Q
from hashlib import sha256
from math import comb, isqrt
import json


def prefix(p,n,digits):
    # Generate actual b_i by storing valuation and unit separately.
    # Return (W_n,b_n) modulo p^digits, including the first excluded coefficient.
    modulus = p**digits
    valuation,unit,total = 0,1,0
    for i in range(n):
        assert valuation >= 0
        total = (total+(6*i+1)*unit*p**valuation) % modulus
        u = (2*i+1)*(3*i+1)*(3*i+2)
        v = 36*(i+1)**3
        while u % p == 0:
            u //= p
            valuation += 1
        while v % p == 0:
            v //= p
            valuation -= 1
        unit = unit*u*pow(v,-1,modulus) % modulus
    assert valuation >= 0
    return total,unit*p**valuation % modulus


def c_value(p,a,digits):
    eps = 1 if p % 3 == 1 else -1
    n = p**a
    w,b = prefix(p,n,3*a+digits)
    prev = prefix(p,n//p,3*a+digits)[0]
    diff = w-eps*p*prev
    q,r = divmod(diff,p**(3*a))
    assert r == 0 and 18*b % p == 1
    modulus = p**digits
    return q*pow(18*b,-1,modulus) % modulus


def cubic(p):
    # [Y^3] of the original moving finite sum, as a series at 0.
    coeff = [1,0,0,0]
    ans = 0
    for j in range(p):
        ans += (6*j+1)*coeff[3]+6*coeff[2]
        if j == p-1:
            break
        for a,b in ((2*j+1,2),(3*j+1,3),(3*j+2,3)):
            coeff = [(a*c+(b*coeff[i-1] if i else 0)) % p
                     for i,c in enumerate(coeff)]
        v = pow(j+1,-1,p)
        for _ in range(3):
            for i in range(4):
                coeff[i] = v*(coeff[i]-(coeff[i-1] if i else 0)) % p
        coeff = [x*pow(36,-1,p) % p for x in coeff]
    return ans % p


def sums(n,p):
    h = [0]
    s = [0]
    for i in range(1,n+1):
        inv = pow(i,-1,p)
        h.append((h[-1]+inv) % p)
        s.append((s[-1]+inv*inv) % p)
    return h,s


def prime(p):
    h,r,s = p//2,p//3,p//6
    eps = (-1)**r
    w,b = prefix(p,p,4)
    if p <= 127:
        coeff = lambda j: comb(2*j,j)**2*comb(3*j,j)*pow(216,-j,p**4) % (p**4)
        assert w == sum((6*j+1)*coeff(j) for j in range(p)) % (p**4)
        assert b == coeff(p)
    q,t = divmod(w-eps*p,p**3)
    assert t == 0 and 18*b % p == 1
    delta = q % p
    a3 = cubic(p)
    fermat = (pow(216,p-1,p*p)-1)//p
    assert a3 == (3*eps*fermat**2-9*delta) % p

    H,S = sums(p-1,p)
    val = 0
    for j in range(r+1):
        inv = pow(2*j+1,-1,p)
        L = (H[2*j]-2*H[j]-inv) % p
        M = (-3*S[2*j]+2*S[j]+inv**2) % p
        val += ((-1)**j*comb(r,j)*comb(r+j,j)
                * ((3*j+2)*(L*L+M)+6*L)*inv)
    assert val % p == a3

    B = sum(H[4*i]*pow(i,-1,p) for i in range(1,s+1)) % p
    assert (8*B-4*H[r]**2-H[h]**2-S[s]) % p == 0
    assert (S[s]-5*S[r]) % p == 0
    assert (H[s]-H[h]-H[r]) % p == 0
    assert (2*fermat-H[h]+4*H[s]) % p == 0
    assert (2*a3-3*eps*(-4*B+10*H[s]**2-8*H[s]*H[h]+3*H[h]**2
                         +15*S[r]*pow(2,-1,p))) % p == 0
    assert (6*delta+5*eps*S[r]) % p == 0
    return [p,w,b % p,eps,S[r],B,fermat,a3,delta]


def recurrence():
    H,S = [Q(0)],[Q(0)]
    for i in range(1,98):
        H.append(H[-1]+Q(1,i))
        S.append(S[-1]+Q(1,i*i))

    u,v = 0,0
    for r in range(49):
        d,e = 2*r+1,(-1)**r
        f = H[2*r]+H[r//2]-H[r]
        c = H[r]+H[r//2]
        T = W = Z = U = V = 0
        for j in range(r+1):
            a = (-1)**j*comb(r,j)*comb(r+j,j)
            z = 2*j+1
            L = H[2*j]-2*H[j]-Q(1,z)
            M = -3*S[2*j]+2*S[j]+Q(1,z*z)
            Z += a*L
            W += a*L/z
            T += a*L/(z-2)
            U += a*(L*L+M)
            V += a*(L*L+M)/z
        assert Z == -e*c-Q(1,d)
        assert W == -2*f/d-Q(1,d*d)
        assert T == d*(Q(7,2)+2*H[r//2]-2*H[2*r])-1-2*e+Q(1,2*d)
        if r:
            assert d*V-(d-2)*v == U+u
        if r and not r % 2:
            l = d-2
            remainder = Q(2,d*d)-Q(12,l)-Q(2,l*l)+Q(6,r)-Q(7,r*r)
            assert U+u == 4*c/r+(Q(4,r)+Q(4,l)+Q(4,d))*f+remainder
        u,v = U,V
    return 49


def main():
    bound = 997
    primes = [p for p in range(5,bound+1) if all(p % k for k in range(2,isqrt(p)+1))]
    rows = list(map(prime,primes))
    d2 = []
    for p in primes:
        if p > 97:
            break
        c2 = c_value(p,2,2)
        harmonic = sum(pow(i,-2,p*p) for i in range(1,p*p//3+1) if i % p) % (p*p)
        target = -5*pow(6,-1,p*p)*harmonic % (p*p)
        d2.append([p,c2,target])
    return dict(exact_transform_indices=recurrence(),
                prime_bound=bound, prime_count=len(rows),
                columns=["p","W_mod_p4","b_p_mod_p","epsilon","S_r","B","q216","cubic","delta"],
                sample=[row for row in rows if row[0] <= 19 or row[0] in (239,373)],
                rows_sha256=sha256(json.dumps(rows,separators=(',',':')).encode()).hexdigest(),
                exploratory_columns=["p","c2_mod_p2","candidate"],
                exploratory_matches=sum(x==y for p,x,y in d2),exploratory=d2)


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("run without Python optimization")
    print(json.dumps(main(),sort_keys=True,indent=2))
