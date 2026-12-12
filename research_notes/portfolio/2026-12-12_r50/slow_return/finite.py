"""Finite information certificates on the 16 calibrated native laws, stdlib."""
from bisect import bisect_left
from collections import Counter
from fractions import Fraction as F
import hashlib
import importlib.util
from itertools import combinations
import json
from math import isqrt,lcm,prod
from pathlib import Path

if not __debug__:
    raise RuntimeError('Assertions required')
HERE=Path(__file__).resolve().parent
native=(HERE/'native.json').read_bytes()
assert hashlib.sha256(native).hexdigest()=='10354f2d933237638f27ad8bbb0b0b1b2e28e873b38fd31bd5ee7de7e391cbfc'
records=json.loads(native)['cases']
assert [z['d'] for z in records]==list(range(1,17))
P=[[F(x) for x in z['law']] for z in records]
D=lcm(*(v.denominator for u in P for v in u))
A=[[int(v*D) for v in u] for u in P]
assert all(sum(u)==D for u in A)
S=1<<96
N=13697


def binomial(n,a):
    # mode weight 1. Round down after each adjacent ratio <=1.
    assert 0<=a<=D
    b=D-a
    h=(n+1)*a//D if b else n
    v=[0]*(n+1)
    v[h]=S
    for j in range(h,0,-1):
        v[j-1]=v[j]*j*b//((n-j+1)*a)
        if not v[j-1]:
            break
    for j in range(h,n):
        v[j+1]=v[j]*(n-j)*a//((j+1)*b)
        if not v[j+1]:
            break
    w=[0]
    for x in v:
        w.append(w[-1]+x)
    assert S<=w[-1]<=(n+1)*S
    return w


def boundary(a,n,construct):
    # Greedy monotone multiclass thresholds, represented in bins of size S.
    # Constructive upper cuts guarantee >=7/8 in every assigned interval.
    # Optimistic lower cuts are necessary for any feasible randomized decision.
    t=0
    E=n*(n+1)
    cuts=[]
    for j,p in enumerate(sorted(a)):
        arr=binomial(n,p)
        pos,rem=divmod(t,S)
        mass=arr[pos]*S
        if rem:
            mass+=rem*(arr[pos+1]-arr[pos])
        if construct:
            mass+=7*(arr[-1]+E)*(S//8)
        else:
            mass+=(7*arr[-1]-8*E)*(S//8)
        if mass>arr[-1]*S:
            return False,j+1
        k=bisect_left(arr,(mass+S-1)//S)
        w=arr[k]-arr[k-1]
        assert w>0
        extra=(mass-arr[k-1]*S+(w-1 if construct else 0))//w
        assert 0<=extra<=S
        t=(k-1)*S+extra
        cuts.append(t)
    return True,cuts


def fixed():
    # Complement so word 15 does not belong to the one-set.
    # rho >= 99997/100000 proves impossibility at N-1.
    assert pow(99997,2*(N-1))*16>7*pow(100000,2*(N-1))
    old=0
    a=[0]*16
    survivors={}
    for j in range(1,1<<15):
        mask=j^(j>>1)
        bit=(old^mask).bit_length()-1
        sign=1 if mask>old else -1
        old=mask
        a=[v+sign*u[bit] for v,u in zip(a,A)]
        q=sorted(a)
        for x,y in zip(q,q[1:]):
            # Individual square roots rounded down. Common denominator D.
            r=isqrt(x*y)+isqrt((D-x)*(D-y))
            if 100000*r>=99997*D:
                break
        else:
            ok,b=boundary(a,N-1,False)
            assert not ok,(mask,b)
            survivors[mask]=b
    ok,cuts=boundary([u[0] for u in A],N,True)
    assert ok
    return dict(stationary_minimum=N,constant_or_nontrivial_masks=32768,
                optimistic_first_failure=survivors,dyadic_cut_scale=S,
                constructive_zero_cuts=cuts,ordered_classes=sorted(range(1,17),key=lambda i:A[i-1][0]))


def parity(mask,u):
    return sum(x for j,x in enumerate(u) if not (mask&j).bit_count()%2)


def schedule():
    cert=json.loads((HERE/'rectangles.json').read_bytes())
    masks,n,lo,hi=(cert[k] for k in ('mask','n','lo','hi'))
    assert len(set(masks))==len(n) and all(0<k<16 for k in masks)
    assert all(isinstance(t,int) and t>=1 for t in n)
    assert len(lo)==len(hi)==16
    for i in range(16):
        assert len(lo[i])==len(hi[i])==len(n)
        assert all(0<=lo[i][k]<=hi[i][k]<=t for k,t in enumerate(n))
    for i,j in combinations(range(16),2):
        assert any(hi[i][k]<lo[j][k] or hi[j][k]<lo[i][k] for k in range(len(n)))
    lower=[]
    for i,u in enumerate(A):
        mass=F(1)
        for k,t in enumerate(n):
            arr=binomial(t,parity(masks[k],u))
            mass*=F(arr[hi[i][k]+1]-arr[lo[i][k]],arr[-1]+t*(t+1))
        assert 8*mass>=7
        lower.append(int(10**9*mass))
    return dict(total=sum(n),success_floor_in_billionths=lower,minimum=min(lower))


def necessary():
    path=HERE.parents[2]/'portable_direct/20261118_fair_queue_6b0fba/hundredthirtyfirst/slow_check.py'
    assert hashlib.sha256(path.read_bytes()).hexdigest()=='2bd3e8dd5307895657ab32ce85e6bb24cd4dde973a8caad8295e7bfa7d1043bc'
    spec=importlib.util.spec_from_file_location('prior',path)
    old=importlib.util.module_from_spec(spec)
    spec.loader.exec_module(old)
    lower={}
    for w in range(4):
        r=1<<w
        u=A[16-r-1]
        bias=[abs(F(parity(m,u),D)-F(1,2)) for m in range(1,16)]
        allowed=[m for m in range(1,16) if m.bit_length()==4-w]
        assert all(bias[m-1]==0 for m in range(1,16) if m not in allowed)
        best=max(bias)
        lower[16-r]=dict(best_mask=1+bias.index(best),bias=str(best),
                         n=old.minimum_size(F(1,2),best+F(1,2))['n'])
    return dict(groups=lower,total=sum(row['n'] for row in lower.values()))


if __name__=='__main__':
    print(json.dumps(dict(fixed=fixed(),schedule=schedule(),lower=necessary()),
                     sort_keys=True,separators=(',',':')))
