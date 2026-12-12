"""Finite checks of the two-quadrature and Walsh identities for all actual prefixes."""
from fractions import Fraction as F
from itertools import combinations
from pathlib import Path
from collections import Counter
from math import gcd
import runpy
import json

P=runpy.run_path(str(Path(__file__).with_name('finite.py')))['P']
COS=[128,118,91,49,0,-49,-91,-118,-128,-118,-91,-49,0,49,91,118]


def omega(r):
    return -r if r%4==1 else r


def sign(i,j):
    return (-1)**((i&j).bit_count())


def xy(k,r,n):
    i=(omega(r)*k*16//n)%16
    return F(COS[i],128), F(COS[(4-i)%16],128)


def prefix(d,n):
    return [sum(P[d-1][k::n]) for k in range(n)]


def counts():
    c=Counter()
    smallest=F(100)
    for n in (2,4,8,16):
        def z(d):
            return F(1,n)+F(2,n*n)*sum(n-i for i in range(d,n,d))
        for d in range(1,17):
            pm=prefix(d,n)
            dd=d//gcd(d,16//n)
            assert pm[0]==z(dd)
            c['zero_prefix']+=1
        for u in range(1,n//2,2):
            assert z(u)-z(2*u)>=F(3,8*u)
            c['zero_gaps']+=1
        if n==2:
            assert prefix(1,n)==[1,0]
            continue
        single=list(range(1,n//2,2))
        for r in single:
            x=prefix(n-r,n)
            for k in range(n//4):
                q=xy(k,r,n)
                j=[(x[k+b*(n//4)]-F(1,n))*(n*n//2) for b in (0,1)]
                a=sum(g*h for g,h in zip(q,j))/r
                assert a>F(1,20)
                smallest=min(smallest,a)
                c['directional_checks']+=1
        for t,r in combinations([0,*single],2):
            M=n//4
            weights=[]
            for b in (0,1):
                for k in range(M):
                    anti=t==0 or ((omega(r)-omega(t))*k)%n==n//2
                    weights.append(xy(k,r,n)[b] if anti else F(0))
            coef=[sum(z*sign(j,k) for k,z in enumerate(weights))/(2*M) for j in range(2*M)]
            assert sum(g*g for g in coef)<=1
            vals=[]
            for v in (r,t):
                p=prefix(n-v,n) if v else prefix(16,n)
                obs=sum(p[k]*weights[k%(2*M)]*(-1)**(k//(2*M)) for k in range(n))
                via=sum(g*sum(p[k]*sign(j+2*M,k) for k in range(n)) for j,g in enumerate(coef))
                assert via==obs
                vals.append(obs)
            assert vals[0]>=F(r,20*512*n) and vals[1]<=-F(t,20*512*n)
            c['walsh_pairs']+=1
    return {'counts':c,'minimum_grid_projection':str(smallest)}


if __name__=='__main__':
    print(json.dumps(counts(),sort_keys=True,separators=(',',':')))
