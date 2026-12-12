"""Finite algebra accompanying triangle_perimeter. Standard Python 3.10+."""
from collections import Counter
from fractions import Fraction as Q
from itertools import combinations
import json


def check(value):
    if not value:
        raise ValueError("finite certificate failed")


def zeta_mul(a,b):
    # zeta^2=zeta-1
    return (a[0]*b[0]-a[1]*b[1],a[0]*b[1]+a[1]*b[0]+a[1]*b[1])


def rotation():
    u = (0,1)
    v = (1,0)
    values = []
    for _ in range(6):
        values.append(v)
        t = (1,0)
        for _ in range(6):
            t = zeta_mul(t,v)
        check(t==(1,0))
        v = zeta_mul(v,u)
    check(v==(1,0) and len(set(values))==6)
    return values


def multiply(a,b):
    result = Counter()
    for u,k in a.items():
        for v,l in b.items():
            result[tuple(x+y for x,y in zip(u,v))] += k*l
    return result


def power(a,n):
    result = {(0,)*5:1}
    for _ in range(n):
        result = multiply(result,a)
    return result


def polynomial():
    # Independent formal variables a,b,n,m,t. Set m=conjugate(n),
    # a'=a+m*t, b'=b+n*t so the shared tangent relation holds exactly.
    a,b,n,m,t = [{tuple(int(i==j) for j in range(5)):1} for i in range(5)]
    ap = {**a,**multiply(m,t)}
    bp = {**b,**multiply(n,t)}
    expr = Counter()
    terms = [(1,multiply(n,power(ap,6))),(-1,multiply(n,power(a,6))),
             (-6,multiply(m,multiply(power(ap,5),bp))),
             (6,multiply(m,multiply(power(a,5),b)))]
    for sign,part in terms:
        for monomial,coeff in part.items():
            expr[monomial] += sign*coeff
    degrees = Counter()
    for (_,ib,_,_,it),coeff in expr.items():
        if coeff:
            check(it>=1 and ib+it>=2)
            degrees[ib+it] += 1
    check(min(degrees)==2)
    return dict(sorted(degrees.items()))


def scale_guards():
    # lambda=x^16, radius r_* = 8, 0<x<=1/16.
    # The j values below also test the limiting dyadic hierarchy.
    guards = []
    for j in range(4,25):
        x = Q(1,2**j)
        lam,eta = x**16,x**2
        r0,rf = 8*lam/eta,x**12
        check(r0/rf<=x and rf**2/lam==x**8 and eta**8==lam)
        check(rf<1 and eta<1)
        if j in (4,8,16,24):
            guards.append({"j":j,"lambda_power_of_two":-16*j,
                           "time_in_log_two_units":2*j-3})
    return guards


def tree(n,vertices):
    parent = {x:x for x in vertices}

    def root(x):
        while parent[x]!=x:
            parent[x] = parent[parent[x]]
            x = parent[x]
        return x

    edges = sorted((min(v-u,n+u-v),u,v) for u,v in combinations(vertices,2))
    out = []
    for d,u,v in edges:
        a,b = root(u),root(v)
        if a!=b:
            out.append(d)
            parent[a] = b
    check(len(out)==len(vertices)-1)
    return out


def circle():
    counts = {}
    for n in range(3,13):
        count = 0
        for mask in range(1,2**n):
            pts = [j for j in range(n) if mask>>j & 1]
            gaps = sorted(v-u for u,v in zip(pts,pts[1:]+[pts[0]+n]))
            check(tree(n,pts)==gaps[:-1])
            count += 1
        counts[n] = count
    return counts


def atan_interval(x,m):
    a = sum((-1)**k*x**(2*k+1)/(2*k+1) for k in range(m))
    b = a+(-1)**m*x**(2*m+1)/(2*m+1)
    return min(a,b),max(a,b)


def phase():
    a,b = atan_interval(Q(1,5),25)
    c,d = atan_interval(Q(1,239),10)
    pi0,pi1 = 16*a-4*d,16*b-4*c
    x = Q(1,3)
    m = 32
    y = 2*sum(x**(2*k+1)/(2*k+1) for k in range(m))
    z = y + 2*x**(2*m+1)/((2*m+1)*(1-x*x))
    lo,hi = y/pi1,z/pi0
    check(Q(1,5)<lo<hi<Q(1,4))
    digits = 10**15
    return {"log2_over_pi_times_1e15":[lo*digits//1,-((-hi)*digits//1)],
            "phase_plus_half_pi_mass_times_1e15":
                [(lo+Q(1,2))*digits//1,-((-(hi+Q(1,2)))*digits//1)]}


def main():
    rows = circle()
    data = {"sixth_roots":rotation(),"quadratic_remainder_degrees":polynomial(),
            "growth":scale_guards(),"circle_samples":rows,
            "total_circle_samples":sum(rows.values()),"phase":phase()}
    print(json.dumps(data,indent=2,sort_keys=True))


if __name__=="__main__":
    main()
