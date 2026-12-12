"""Exact self-checks for the determinant, the calibrated divided differences and the local filters."""
from fractions import Fraction as F
from math import comb, prod
import json


def determinant():
    n, unit = 8192, 10**14
    # Integer enclosures of log((1+r)/(1-r)).
    def scaled(a, b):
        assert 0 <= 3*a <= b
        value = sum((2*unit*a**j)//(j*b**j) for j in range(1, 32, 2))
        # Each of 16 floors loses <1. Tail <= 2*3^-33 / (33*(1-1/9)).
        assert 2*unit*9 < 33*8*3**33
        return value, value+17

    log2 = scaled(1, 3)

    def bounds(k):
        m = k.bit_length()-1
        pair = scaled(k-2**m, k+2**m)
        return [pair[i]+m*log2[i] for i in range(2)]

    logs = [bounds(k) for k in range(1, n+1)]
    a, b = logs[-1]
    gamma = []
    for j in range(3):
        u = sum(lo**j*unit//(k*unit**j) for k,(lo,hi) in enumerate(logs,1))
        v = sum(hi**j*unit//(k*unit**j)+1 for k,(lo,hi) in enumerate(logs,1))
        low = F(u, unit)-F(b,unit)**(j+1)/(j+1)-F(b,unit)**j/n
        high = F(v,unit)-F(a,unit)**(j+1)/(j+1)
        gamma.append((low, high))

    (a,b),(u,v),(r,s) = gamma
    assert 0 < a < b and u < v < 0 and r < s < 0
    low = a**4+2*b*b*u+2*b*r-3*u*u
    high = b**4+2*a*a*v+2*a*s-3*v*v
    assert low > F(1,50)
    out = lambda pair: [int(pair[0]*10**6//1), int(pair[1]*10**6//1)+1]
    return dict(n=n, scale=10**6, stieltjes=list(map(out,gamma)), delta=out((low, high)))


def solve(mat, rhs):
    n = len(mat)
    a = [list(map(F, row+[val])) for row, val in zip(mat, rhs)]
    for j in range(n):
        pivot = next(i for i in range(j,n) if a[i][j])
        a[j],a[pivot] = a[pivot],a[j]
        a[j] = [b/a[j][j] for b in a[j]]
        for i in range(n):
            if i != j:
                a[i] = [b-a[i][j]*c for b,c in zip(a[i],a[j])]
    return [row[-1] for row in a]


def calibration():
    count = 0
    for k in range(3,9):
        for nodes in ([F(i,50) for i in range(1,k+1)],
                      [F(1,32)+F(i,10**9) for i in range(1,k+1)],
                      [F(1,10**i) for i in range(k,0,-1)]):
            # Synthetic analytic d and C. The actual determinant is checked separately.
            functions = [lambda x: 1+x+2*x**2-3*x**3+x**(k+1),
                         lambda x: 2*x+7*x**2+x**4-2*x**(k+2)]
            power = lambda i: lambda x: x**i
            functions.extend(power(i) for i in range(3,k))
            rhs = [1]+[f(F(0)) for f in functions]
            mat = [[1]*k]+[[f(x) for x in nodes] for f in functions]
            weights = solve(mat,rhs)

            def dd(f):
                values = list(map(f,[F(0)]+nodes))
                x = [F(0)]+nodes
                r = []
                for j in range(1,k+1):
                    values = [(v-u)/(x[i+j]-x[i]) for i,(u,v) in enumerate(zip(values,values[1:]))]
                    r.append(values[0])
                return r

            row = [(-1)**j*prod(nodes[j:]) for j in range(1,k+1)]
            coeff = solve([row]+[dd(f) for f in functions],[-1]+[0]*(k-1))
            for f in functions+[power(i) for i in range(k+4)]+[lambda x: 1/(1+x)]:
                direct = (sum(w*f(x) for w,x in zip(weights,nodes))-f(F(0)))/prod(nodes)
                assert direct == sum(b*t for b,t in zip(coeff,dd(f)))
                count += 1
    return count


def jets(poly, node, k):
    return [sum(c*comb(i,j)*node**(i-j) for i,c in enumerate(poly) if i >= j)
            for j in range(k)]


def exp_jets(a,b,k):
    # exp(a*t+b*t^2), normalized to 1 at 0.
    v = [F(1)]
    for j in range(1,k):
        v.append((a*v[-1]+(2*b*v[-2] if j > 1 else 0))/j)
    return v


def hermite():
    checks = 0
    for k in (1,3,5):
        for m in (1,2,3,5):
            for scale in (20,10**7):
                nodes = [-F(i,scale) for i in range(k+1)]
                a,b = F(71,7),F(13,16)
                # Separate rational labels for the constant exponential factors.
                e = {h:F(3+i,5+i) for i,h in enumerate(nodes)}
                inverse = {h:[v/e[h] for v in exp_jets(-a-2*b*h,-b,m)] for h in nodes}
                x = [h for h in nodes for _ in range(m)]
                u = [inverse[h][0] for h in x]
                coeff = [u[0]]
                for j in range(1,len(x)):
                    u = [inverse[h][j] if h == x[i+j] else (u[i+1]-u[i])/(x[i+j]-h)
                         for i,h in enumerate(x[:-j])]
                    coeff.append(u[0])
                poly = [coeff[-1]]
                for i in range(len(x)-2,-1,-1):
                    h = x[i]
                    poly = [coeff[i]-h*poly[0]]+[p-h*q for p,q in zip(poly,poly[1:])]+[poly[-1]]
                for h in nodes:
                    c = jets(poly,h,m)
                    pos = exp_jets(a+2*b*h,b,m)
                    for j in range(m):
                        assert e[h]*sum(c[t]*pos[j-t] for t in range(j+1)) == (j == 0)
                        checks += 1
    return checks


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("run without Python optimization")
    print(json.dumps(dict(determinant=determinant(), newton_identities=calibration(),
                          inverse_jets=hermite()),sort_keys=True,indent=2))
