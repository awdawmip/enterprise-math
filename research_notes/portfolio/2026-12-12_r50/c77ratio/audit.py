"""Independent finite factorial-moment check on exact dyadic midpoint lattices."""
from fractions import Fraction as F
from itertools import product
from math import comb
from pathlib import Path
import json,sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from occupancy import D, matrix, point, Jet, tiles, convolution


def moments(M):
    # M is an exact integer matrix. The lattice is M/D.
    (a,b),(c,d) = M
    det = abs(a*d-b*c)
    bounds = [(D*(abs(d)+abs(b)))//det,(D*(abs(c)+abs(a)))//det]
    V = []
    for x,y in product(*(range(-n,n+1) for n in bounds)):
        t,u = a*x+b*y,c*x+d*y
        if max(abs(t),abs(u)) < D and (x or y):
            V.append((t,u))
    assert len(V)<=16
    totals = [0]*(len(V)+2)
    visited = 0
    def accumulate(k,i,x,y,X,Y):
        nonlocal visited
        visited += 1
        totals[k] += (D-X+x)*(D-Y+y)
        for j in range(i,len(V)):
            t,u = V[j]
            l,h = min(x,t),max(X,t)
            m,n = min(y,u),max(Y,u)
            if h-l<D and n-m<D:
                accumulate(k+1,j+1,l,m,h,n)
    accumulate(1,0,0,0,0,0)
    while not totals[-1]:
        totals.pop()
    # Expand E[(1+t)^N] in powers of t, then substitute t=z-1.
    B = [F(1)]+[F(totals[k],k*det) for k in range(1,len(totals))]
    P = [sum(B[k]*comb(k,l)*(-1)**(k-l) for k in range(l,len(B))) for l in range(len(B))]
    assert sum(P) == 1 and min(P) > 0 and sum(k*p for k,p in enumerate(P)) == F(D*D,det)
    return P,visited


def compare(f,i):
    assert i.l <= f*D <= i.h


def main():
    counts,exact,test = [],[F(1)],[Jet(1)]
    for j in range(7):
        M = matrix(point(j)[1],j)
        exact_matrix = [[z.center().l for z in row] for row in M]
        P,t = moments(exact_matrix)
        T,_ = tiles([[Jet(z.center()) for z in row] for row in M],Jet(1))
        assert len(P)==len(T)
        for p,q in zip(P,T):
            compare(p,q.v)
        out = [F(0)]*(len(exact)+len(P)-1)
        for i,a in enumerate(exact):
            for k,b in enumerate(P):
                out[i+k] += a*b
        exact = out
        test = convolution(test,T)
        counts.append([j+1,t,len(P)-1])
    assert len(exact)==len(test)==29
    for p,q in zip(exact,test):
        compare(p,q.v)
    collision = 1-exact[1]/sum(i*u for i,u in enumerate(exact))
    x = collision*10**20
    print(json.dumps(dict(branch_nonempty_subsets_max_count=counts,probabilities_verified=len(test),
                          dyadic_midpoint_collision_times_1e20=[x//1,-((-x)//1)]),
                     indent=2,sort_keys=True))


if __name__=="__main__":
    main()
