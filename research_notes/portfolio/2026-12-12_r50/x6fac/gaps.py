"""Retrospective lower bounds for fixed binomial rows, and exact mixing area."""
import sys
import runpy
from pathlib import Path
from fractions import Fraction as F
import json

api=runpy.run_path(str(Path(__file__).with_name("readout.py")))


def guarantee(p,q,r):
    h=q-p
    assert 2<=r<p<q and q<2*p
    if h>=r-1:
        return 0
    u=p%r
    z=q%r
    delta=min(h-1,r-z) if 2*z>=r else -min(h-1,z)
    start=min(0,-delta)
    y=(q+delta)%r
    assert q+delta>=p+1
    rho=q*pow(p,-1,r)%r
    def vacancies(l,length):
        return sum(t>h and (t-u)%r>h for t in (rho*j%r for j in range(l,l+length)))
    lower=max(0,vacancies(start,y)-h+1)+max(0,vacancies(start+y,r-y)-h+1)
    assert 0<=lower<=r and lower>=r-4*h
    return lower


def area(c):
    assert 0<c<=1
    # Integrate twice min(2-u, max(c/3, (c-d(u,cZ))/2)).
    cuts={F(1),F(2)}
    for j in range(int(2/c)+2):
        for r in [F(0),F(1,3),F(1,2),F(2,3)]:
            x=(j+r)*c
            if 1<x<2:
                cuts.add(x)
    def cap(x):
        return max(c/3,(c-min(x%c,(-x)%c))/2)
    a=sorted(cuts)
    for x,y in zip(a,a[1:]):
        left=2-x-cap(x)
        right=2-y-cap(y)
        if left*right<0:
            cuts.add(x+(y-x)*left/(left-right))
    def f(x):
        return min(2-x,cap(x))
    v=sorted(cuts)
    return sum((f(x)+f(y))*(y-x) for x,y in zip(v,v[1:]))


def main(raw):
    output={'area':{},'rates':{}}
    for j in range(5):
        c=F(15*2**j,512)
        output['area'][str(c)]=[str(2*c/3-c*c/9),str(area(c))]
    for u,t in api['rows'](raw):
        b,p,q=u['b'],u['p'],u['q']
        counts=output['rates'].setdefault(b,[[0]*5 for j in range(9)])
        for j,(r,obs) in enumerate(zip(api['widths'](b),u['seeds'][1][0])):
            forced=guarantee(p,q,r)
            assert forced<=obs[0]
            for k,v in enumerate((4*(q-p)<r,forced>0,obs[0]>0,forced,obs[0])):
                counts[j][k]+=v
    return output


if __name__=='__main__':
    print(json.dumps(main(sys.argv[1]),separators=(',',':')))
