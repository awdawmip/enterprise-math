"""Constant-size total capacity optimization, K_{2,2,2}. Python 3.10+."""
from fractions import Fraction as Q
from itertools import combinations,product
from math import ceil,floor
import json


def threshold(m):
    return Q(5*(m+1)*(m+2),5*m+7)


def first_m(T):
    m = ceil(T-Q(8,5))
    m += (3-m) % 8
    if T > threshold(m):
        m += 8
    assert threshold(m-8) < T <= threshold(m)
    return m


def first_for_m(T,m):
    kappa = Q(7,3)-Q(10,3)/T
    a = Q(4,m+1)
    b = Q(6,m+2)
    alpha = Q(10,m+5)
    rho = (10/T-a-b)/kappa
    assert rho >= 0
    d1 = ceil(8*(1-a-rho)/(a+2*rho))
    d3 = ceil(8*(1+alpha+rho)/(alpha+a+2*rho))
    options1 = []
    options3 = []
    for delta in range(d1,d1+3):
        x = m*(delta+8)/(1+rho)
        n = ceil(x)
        n += (delta-n) % 8
        if n <= m*delta/(1-a-rho):
            options1.append((n,delta))
    for delta in range(d3,d3+2):
        x = m*delta/(1+alpha+rho)
        n = ceil(x)
        n += (-delta-n) % 8
        if n <= m*(delta-8)/(1-a-rho):
            options3.append((n,delta))
    n1,delta1 = min(options1)
    n2 = 8*ceil(m/(b+rho))
    n3,delta3 = min(options3)
    return n1,n2,n3,delta1,delta3,rho


def direct_grid(m,lower,upper):
    # Independent search over capacities. A row needs two consecutive grid points.
    a = (m+lower-2)/(8*m)
    b = (m+upper-2)/(8*m)
    low = ceil(1/(b-a))
    for n in range(low,low+10*m+1):
        u = (n*a.numerator+a.denominator-1)//a.denominator
        v = n*b.numerator//b.denominator
        if u < v:
            return n
    raise AssertionError("unexpectedly wide search")


def check_grid(T,m):
    n1,n2,n3,_,_,rho = first_for_m(T,m)
    a = Q(4,m+1)
    b = Q(6,m+2)
    alpha = Q(10,m+5)
    assert direct_grid(m,1-rho,1+a+rho) == n1
    assert direct_grid(m,2-b-rho,2+rho) == n2
    assert direct_grid(m,3-a-rho,3+alpha+rho) == n3


def construct(T):
    m = first_m(T)
    n1,n2,n3,d1,d3,rho = first_for_m(T,m)
    k = (m-3)//8
    assert (n1-d1) % 8 == n2 % 8 == (n3+d3) % 8 == 0
    vertices = [
        [(4*(m+5),(m+3)//2)],
        [(m,k),(n1,(n1-d1)//8)],
        [(m+1,k),(n2,n2//8)],
        [(m+2,k),(n3,(n3+d3)//8)],
        [(8*m,m+2)],
        [(8,1)]]
    A = Q(4,m+1)
    B = Q(6,m+2)
    parts = [0,1,2,1,0,2]
    edges = [(i,j) for i,j in combinations(range(6),2) if parts[i]!=parts[j]]
    rows = []
    for vertex in vertices:
        row = []
        for t in (range(-2,4) if len(vertex)==2 else [0]):
            nums = [b+(t if i==0 else -t) for i,(_,b) in enumerate(vertex)]
            assert min(nums) >= 0
            y = [8*m*(Q(c,a)-Q(1,8))+2 for c,(a,b) in zip(nums,vertex)]
            row.append((min(y),max(y)))
        if len(vertex)==2:
            a,b = row[2:4]
            assert all(u <= a[0] <= a[1] <= v for u,v in row[:2])
            assert all(u <= b[0] <= b[1] <= v for u,v in row[4:])
        rows.append(row)

    def gap(u,v):
        return max(u[1]-v[0],v[1]-u[0])

    R = max(min(gap(u,v) for u,v in product(rows[i],rows[j])) for i,j in edges)
    E = min(max(gap(c[i],c[j]) for i,j in edges) for c in product(*rows))
    N = sum(a for v in vertices for a,b in v)
    assert N == 15*m+31+n1+n2+n3
    assert E == 7-A-B and R <= 3+rho
    assert E >= (Q(7,3)-Q(10,3)/T)*R
    for j in range(1,5):
        u = m+8*j
        assert 15*u+31+sum(first_for_m(T,u)[:3]) > N
    return dict(T=T,m=m,N=N,R=R,E=E,vertices=vertices,
                scaled=(N-Q(82,21)*T*T)/T,r=m*m*rho)


def c3(d):
    t = (7*d-212) % 56
    return Q(388-7*d+min(t,56-t),4)


def branch(r,j,left=False):
    # j is the residue of -4m mod 7.
    t = max(i for i in range(18) if 2*i < r or (2*i == r and not left))
    d = min(k for k in range(30,71) if k % 7 == j and
            (c3(k)<r or (c3(k)==r and not left)))
    return Q(51,35)+Q(8,5)*r-2*t+Q(d,7),t,d


def thresholds():
    for d in range(30,71):
        costs = [Q(max(600-10*d-b,176-4*d+b),4)
                 for b in range(-200,201) if (b-4*d) % 56 == 0]
        assert min(costs) == c3(d)
        for m in range(3,59,8):
            if (d+4*m) % 7 == 0:
                assert (4*m*m+(d-36)*m+d+4*d) % 56 == 0
    for d in range(41):
        assert min(Q(max(-b,b+4*d),2) for b in range(-120,121)
                   if (b-2*d) % 8 == 0) == d+2*(d % 2)
    assert Q(127,245)*Q(240,7) > 2+Q(11,7)


def phase_checks():
    thresholds()
    R = Q(240,7)
    lows,highs,rows = [],[],[]
    for q in range(3,59,8):
        j = (-4*q) % 7
        cuts = sorted({2*t for t in range(18)} | {R} |
                      {c3(d) for d in range(30,71) if d % 7 == j and 0<c3(d)<R})
        for a,b in zip(cuts,cuts[1:]):
            c,t,d = branch(a,j)
            u,t1,d1 = branch(b,j,True)
            assert (t,d)==(t1,d1)
            lows.append((c,q,a,t,d))
            highs.append((u,q,b,t,d))
            m = 56*10**5+q
            r = Q(a+b,2)
            T = m-(7*r-48)/30
            assert first_m(T) == m
            n1,n2,n3,v1,v3,rho = first_for_m(T,m)
            assert 2*m-6-v1 == 2*t and 7*v3-4*m == d
            res = construct(T)
            pred = branch(r,j)[0]
            assert abs(res["scaled"]-pred) < Q(1,1000)
            rows.append([q,a,b,t,d,res["N"]])
    low,high = min(lows),max(highs)
    assert low[0] == Q(346,35) and high[0] == Q(211,7)
    return dict(columns=["m_mod_56","r_left","r_right","t","d","sample_N"],
                segments=len(rows),table=rows,minimum=low,supremum=high)


def examples():
    out = []
    for m in (323,507,1003,1011,2003,5011):
        for T in (threshold(m),threshold(m)-Q(1,10),
                  threshold(m-8)+Q(1,10)):
            check_grid(T,m)
            out.append(construct(T))
    for m,r in ((56*10**8+43,Q(0)),(56*10**8+3,Q(34)-Q(1,10000))):
        T = threshold(m) if r == 0 else m-(7*r-48)/30
        out.append(construct(T))
    return out


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("run with assertions enabled")
    result = dict(phases=phase_checks(),examples=examples())
    print(json.dumps(result,sort_keys=True,indent=2,default=str))
