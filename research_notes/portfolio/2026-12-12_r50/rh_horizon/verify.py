"""Exact regressions for the finite Dirichlet convolution and the multiplicity jet."""
from fractions import Fraction as F
from math import comb, factorial
import json


def finite():
    # a=2 makes every local weight rational. c is a separate formal parameter.
    n = 96
    r = [F(1)]*(n+1)
    for p in range(2, n+1):
        if r[p] == 1:
            for i in range(p, n+1, p):
                r[i] *= 1-F(1,p*p)
    s = [F(0)]
    for v in r[1:]:
        s.append(s[-1]+v)
    for m in range(1, n+1):
        assert sum(r[m//k]/(k*k) for k in range(1,m+1) if m%k == 0) == 1

    def integral(j, y, b):
        return (F(1,j**b)-1/y**b)/b

    count = 0
    for c in (F(0), F(1), F(11,17)):
        h, w, seq = F(0), F(0), []
        for m in range(1,n+1):
            h += F(1, m*m)
            w += F(1, m**3)
            u = sum((s[m//d]-1)/(d*d) for d in range(1,m+1))
            assert u == m-h
            seq.append((m-h,c*w))
        for b in (2,3,4):
            direct = [F(0)]
            road = [F(0)]
            for j, (alpha, beta) in enumerate(seq, 1):
                p, q = integral(j,F(j+1),b), integral(j,F(j+1),b-1)
                direct.append(direct[-1]+alpha*p-beta*q)
                road.append(road[-1]+(s[j]-1)*p-c*q)
            for y in range(2,n+1):
                target = F(0)
                for k in range(1, y+1):
                    v, j = F(y,k), y//k
                    last = (s[j]-1)*integral(j,v,b)-c*integral(j,v,b-1)
                    target += (road[j-1]+last)/k**(2+b)
                assert direct[y-1] == target
                count += 1
            # X^(1-a) scales by 2^(1-a) between doubled cutoffs.
            for y in range(1,n//2+1):
                assert F(1,2*y)-F(1,2)*F(1,y) == 0
    return dict(dirichlet_cells=n, swapped_integrals=count)


def jets():
    cases = 0
    for m in range(1,21):
        # f(z)=z^m(2-3z+7z^2), s0=rho-a corresponds to z=-a.
        coefficients = [0]*m+[2,-3,7]
        for den in (7,19,131):
            a = F(1,den)
            derivatives = [sum(v*comb(j,i)*factorial(i)*(-a)**(j-i)
                               for j,v in enumerate(coefficients) if j>=i) for i in range(m)]
            assert derivatives[-1] == (-2*factorial(m)*a
                -3*factorial(m+1)*a*a/2-7*factorial(m+2)*a**3/6)
            for log_y in (-11,0,1,9,31):
                landed = [sum(comb(j,i)*log_y**(j-i)*derivatives[i] for i in range(j+1))
                          for j in range(m)]
                for k in range(m):
                    assert sum(comb(k,i)*(-log_y)**(k-i)*landed[i] for i in range(k+1)) == derivatives[k]
                    cases += 1
    return cases


if __name__ == '__main__':
    if not __debug__:
        raise RuntimeError('run with assertions enabled')
    print(json.dumps(dict(finite=finite(), jet_reversals=jets()), sort_keys=True, indent=2))
