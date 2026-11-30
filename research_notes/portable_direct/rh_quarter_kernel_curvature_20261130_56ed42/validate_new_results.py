#!/usr/bin/env python3
"""Exact finite author checks of new scalar lemmas; no prime sieve or logs.

The unbounded conclusions are proved in the accompanying mathematical notes.
This program checks kernel identities, endpoints, new interpolation constants,
the positive-part directions, and finite combinatorial gap identities.
"""
from collections import Counter
from fractions import Fraction as Q
from itertools import product
from math import isqrt
from pathlib import Path
import json
import random


def positive(x):
    return max(Q(0), x)


def omega(x, n):
    x, n = Q(x), Q(n)
    if x < n <= 2*x:
        return 2-2*x/n
    if 2*x < n < 4*x:
        return 4*x/n-1
    return Q(0)


def green(a, b, x, t):
    a, b, x, t = map(Q, (a,b,x,t))
    if t <= a or t >= b:
        return Q(0)
    return (min(x,t)-a)*(b-max(x,t))/(b-a)


def root_le(a, b, c):
    """Exact decision for sqrt(a) <= sqrt(b)+sqrt(c), all nonnegative."""
    assert min(a,b,c) >= 0
    z=a-b-c
    return z <= 0 or z*z <= 4*b*c


def prefix(weights):
    out=[Q(0)]
    for w in weights:
        out.append(out[-1]+w)
    return out


def deficit(p, u, d):
    return positive(Q(d)-p[u+d]+p[u])


def j_stat(p, X, d):
    return sum((deficit(p,u,d)**2 for u in range(X,2*X-d)),Q(0))


def sampled(p, X, d, s):
    q=s-1
    ell=d-q
    counts=Counter(X+s*((u-X+s-1)//s) for u in range(X,2*X-d))
    total=sum((m*deficit(p,v,ell)**2 for v,m in counts.items()),Q(0))
    return total,counts


def check_kernel(counts):
    for n in range(1,65):
        for j in range(0,4*n+5):
            x=Q(j,4)
            ramp=4*positive(x-Q(n,4))/n-6*positive(x-Q(n,2))/n+2*positive(x-n)/n
            assert omega(x,n)==ramp
            counts['exact_kernel_ramp_identities']+=1
    for h in range(1,33):
        for t in range(h+1):
            for c in (1,2,4):
                v=sum((green(0,h,t,Q(j,c)) for j in range(1,c*h)),Q(0))
                assert v==Q(c*t*(h-t),2)
                counts['integer_green_grid_sum_identities']+=1
    for a in (2,5,16):
        for h in (1,2,3,5,8):
            b=a+h
            for t in range(h+1):
                x=a+t
                for n in range(a,4*b+1):
                    chord=Q(h-t,h)*omega(a,n)+Q(t,h)*omega(b,n)
                    integral=(4*green(a,b,x,Q(n,4))-6*green(a,b,x,Q(n,2))+2*green(a,b,x,n))/n
                    assert omega(x,n)-chord==-integral
                    counts['kernel_chord_curvature_identities']+=1


def check_curvature(counts, rng):
    for X in (2,4,8,16,32):
        L=Q(5)
        patterns=[ [Q(1)]*(8*X+1), [1-L]*(8*X+1),
                   [Q(1) if i%2 else 1-L for i in range(8*X+1)] ]
        for _ in range(5):
            patterns.append([Q(rng.randrange(-16,5),4) for _ in range(8*X+1)])
        for bvals in patterns:
            vals={x:sum((bvals[n]*omega(x,n) for n in range(X,8*X+1)),Q(0))
                  for x in range(X,2*X+1)}
            r=1
            while r<=X:
                nodes=list(range(X,2*X+1,r))
                mu={x:Q(0) for x in nodes}
                err2=Q(0)
                for n in range(X,2*X+1):
                    if n==2*X:
                        a=n-r
                    else:
                        a=X+((n-X)//r)*r
                    t=n-a
                    left,right=Q(r-t,r),Q(t,r)
                    chord=left*vals[a]+right*vals[a+r]
                    err=vals[n]-chord
                    assert abs(err)<=Q(3)*L*t*(r-t)/a
                    err2+=err*err/(n*n)
                    mu[a]+=left/(n*n)
                    mu[a+r]+=right/(n*n)
                    counts['integer_curvature_envelope_checks']+=1
                bound=Q(3,10)*L*L*(r**4-1)/(X**3)
                assert err2<=bound
                assert sum((mu[x]*x for x in nodes),Q(0))==sum((Q(1,n) for n in range(X,2*X+1)),Q(0))
                for sign in (-1,1):
                    full=sum((positive(sign*vals[n])**2/(n*n) for n in range(X,2*X+1)),Q(0))
                    hats=sum((mu[x]*positive(sign*vals[x])**2 for x in nodes),Q(0))
                    assert root_le(full,hats,bound)
                    counts['one_sided_hat_energy_checks']+=1
                counts['closed_window_curvature_checks']+=1
                r*=2


def check_sparse(counts, rng):
    for X in (2,4,8,16,32,64):
        for _ in range(16):
            weights=[Q(rng.randrange(0,17),4) for _ in range(2*X)]
            p=prefix(weights)
            ds=[1<<j for j in range(X.bit_length()-1)]
            K=max(j_stat(p,X,d)/(X*d) for d in ds)
            for d in ds:
                s=isqrt(d)
                q=s-1
                T,m=sampled(p,X,d,s)
                assert sum(m.values())==X-d
                assert len(m)==1+(X-d-1+s-1)//s
                assert root_le(j_stat(p,X,d),T,Q(q*q*(X-d)))
                assert root_le(T,j_stat(p,X,d-2*q),Q(q*q*(X-d)))
                counts['two_sided_sparse_comparisons']+=1
            for h in range(1,X):
                J=j_stat(p,X,h)
                if K==0:
                    assert J==0
                else:
                    ratio=J/(X*h*K)
                    assert ratio<=3 or (ratio-3)**2<=8
                counts['binary_length_transfer_checks']+=1
    for d in (4,8,16,32,64,128,256):
        s=2
        while s<=d//2:
            X=2*d
            q=s-1
            ell=d-q
            mass=Q(s*ell,d)
            weights=[mass if n%s==(X+1)%s else Q(0) for n in range(1,2*X+1)]
            p=prefix(weights)
            T,_=sampled(p,X,d,s)
            assert T==0
            assert j_stat(p,X,d)==(X-d)*q*q
            counts['sharp_periodic_sparse_examples']+=1
            s*=2


def check_empty_gaps(counts):
    for X in (2,4,8):
        for mask in product((0,1),repeat=X-1):
            occupied=[X+i+1 for i,z in enumerate(mask) if z]
            sentinels=[X]+occupied+[2*X]
            gaps=[b-a for a,b in zip(sentinels,sentinels[1:])]
            P=len(occupied)
            assert sum(gaps)==X
            candidates=[]
            for j in range(X.bit_length()-1):
                d=1<<j
                actual=sum(not any(u<n<=u+d for n in occupied) for u in range(X,2*X-d))
                formula=sum(max(g-d,0) for g in gaps)
                assert actual==formula
                assert actual>=max(X-d*(P+1),0)
                candidates.append(Q(d*actual,X))
                counts['empty_interval_gap_identities']+=1
            mu=Q(X,P+1)
            if mu>=Q(3,2):
                assert max(candidates)>=Q(2,9)*mu
                counts['finite_log_floor_bounds']+=1


def main():
    counts=Counter()
    rng=random.Random(20261130)
    check_kernel(counts)
    check_curvature(counts,rng)
    check_sparse(counts,rng)
    check_empty_gaps(counts)
    grid=[]
    distinct=set()
    for k in range(1,13):
        X=1<<k
        r=1<<((3*k)//4)
        ns=list(range(X,2*X+1,r))
        distinct.update(ns)
        grid.append({'k':k,'X':X,'step':r,'new_nodes':len(ns),'old_sqrt_nodes':(1<<((k+1)//2))+1})
    result={'status':'PASS','arithmetic':'Python Fraction exact rational arithmetic',
            'seed':20261130,'checks':dict(counts),'quarter_grids':grid,
            'quarter_node_occurrences':sum(x['new_nodes'] for x in grid),
            'quarter_distinct_centres':len(distinct),
            'scope':'finite author checks of new scalar lemmas; unbounded claims use written proofs',
            'new_prime_sieves':0,'new_log_evaluations':0,'old_computations_rerun':0,
            'formal_checker':False,'independent_review':False}
    path=Path(__file__).with_name('validation_results.json')
    path.write_text(json.dumps(result,indent=2)+'\n')
    print(json.dumps(result,indent=2))


if __name__=='__main__':
    main()
