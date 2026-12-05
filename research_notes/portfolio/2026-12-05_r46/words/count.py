"""Exact integer coordinate budgets and independent finite/symbolic regressions."""
from fractions import Fraction
from itertools import product
from math import comb, factorial
from pathlib import Path
import argparse
import json


def majorants(m):
    # Coefficients of (q+m-1)^r in the monic falling-factorial basis.
    rows = [[1]]
    for _ in range(m):
        before = rows[-1]
        after = [0] * (len(before)+1)
        for j, v in enumerate(before):
            after[j] += (m-1+j)*v
            after[j+1] += v
        rows.append(after)
    return rows


def coordinate_bounds(d, n, height):
    result = {}
    for m in range(3, d):
        cap = majorants(m)
        for j in range(min(m-2, d-m)):
            result[m,j] = height**m * sum(
                comb(n,h)*comb(m-1,h-1)*cap[m-h][j]
                for h in range(1,min(n,m-j)+1))
    return result


def criterion(d, n, symbolic):
    bounds = coordinate_bounds(d,n,1 if symbolic else 2)
    limit = 1
    for (m,j), bound in bounds.items():
        limit *= (2*bound+1)**(m+1 if symbolic else 1)
    size = comb(n,n//2)
    return size > limit, size.bit_length(), limit.bit_length()


def frontier(d, symbolic):
    hi = max(d,4)
    while not criterion(d,hi,symbolic)[0]:
        hi *= 2
    # Return one verified upper bound on a collision length. The binary search
    # need not certify the smallest N passing the sufficient criterion.
    lo = 1
    while hi-lo>1:
        mid=(hi+lo)//2
        if criterion(d,mid,symbolic)[0]:
            hi=mid
        else:
            lo=mid
    yes, size, limit = criterion(d,hi,symbolic)
    assert yes
    return [d,hi,size,limit]


def diagonal(word,m,q,a,b):
    # Arbitrary q, includes rows outside the truncated matrix.
    v=[0]*(m+1)
    v[0]=1
    for bit in reversed(word):
        c = (a,b)[bit]
        new = v.copy()
        for t,val in enumerate(v):
            coef=c
            for r in range(t+1,m+1):
                new[r]+=coef*val
                coef*=-c*(q+r)
        v=new
    return v[-1]


def falling_coordinate(values,j):
    numerator=sum((-1)**(j-i)*comb(j,i)*values[i] for i in range(j+1))
    assert numerator%factorial(j)==0
    return numerator//factorial(j)


def independently_check():
    cases = 0
    for n in range(1,6):
        bound=coordinate_bounds(9,n,2)
        for word in product(range(2),repeat=n):
            for m in range(3,9):
                values=[diagonal(word,m,q,2,1) for q in range(9-m)]
                for j in range(min(m-2,9-m)):
                    assert abs(falling_coordinate(values,j))<=bound[m,j]
                    cases+=1
                sorted_values=[diagonal(sorted(word),m,q,2,1) for q in range(9-m)]
                diff=[x-y for x,y in zip(values,sorted_values)]
                for q,v in enumerate(diff):
                    assert v==sum(falling_coordinate(diff,j)*factorial(j)*comb(q,j)
                                  for j in range(min(q,m-3)+1))
    # The universal bound uses one copy of the budget per homogeneous monomial.
    # Exact polynomial coefficients are read by interpolation at t=0,...,m.
    def interpolate(v):
        poly=[Fraction(0)]*len(v)
        base=[Fraction(1)]
        for j in range(len(v)):
            coef=Fraction(sum((-1)**(j-i)*comb(j,i)*v[i] for i in range(j+1)),factorial(j))
            for i,b in enumerate(base):
                poly[i]+=b*coef
            base=[-j*base[0]]+[base[i-1]-j*base[i] for i in range(1,len(base))]+[base[-1]]
        assert all(c.denominator==1 for c in poly)
        return list(map(int,poly))
    symbolic_cases=0
    for word in product(range(2),repeat=4):
        d=7
        budgets=coordinate_bounds(d,len(word),1)
        for (m,j),b in budgets.items():
            v=[falling_coordinate([diagonal(word,m,q,t,1) for q in range(j+1)],j) for t in range(m+1)]
            cs=interpolate(v)
            assert sum(abs(c) for c in cs)<=b
            symbolic_cases+=len(cs)
    return cases,symbolic_cases


def report():
    n,s=independently_check()
    return {"numeric_coordinate_checks":n,"symbolic_coefficient_checks":s,
            "numeric_H2_collision_certificates":[frontier(d,False) for d in [6,8,12,16]],
            "uniform_symbolic_collision_certificates":[frontier(d,True) for d in [4,6,8,10]],
            "columns":["dimension","certified_length","balanced_class_bits","observer_upper_bound_bits"]}

if __name__=="__main__":
    parser=argparse.ArgumentParser()
    parser.add_argument("--check",action="store_true")
    args=parser.parse_args()
    obj=report()
    if args.check:
        assert json.loads((Path(__file__).with_name("counts.json")).read_text())==obj
    print(json.dumps(obj,indent=2))
