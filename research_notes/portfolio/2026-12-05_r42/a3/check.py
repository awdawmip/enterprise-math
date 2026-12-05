"""Exact finite checks of the retuned ten-coordinate K_{2,2,2} construction."""
from fractions import Fraction as F
from itertools import combinations, product
import json

LABELS = (0, 4, 1, 3, 2, 2)
EDGES = tuple((a, b) for a, b in combinations(range(6), 2) if a//2 != b//2)


def floor(q):
    return q.numerator // q.denominator


def params(r):
    b1, b2, b3 = 8/(3*r+2), 4/(r+5), 4/(r+3)
    return ({1:b1, 2:b2, 3:b3}, {1:r+2-2/b1, 2:F(-5), 3:-3-2/b3})


def make(M, r):
    assert M % 8 == 1
    beta, shift = params(r)
    c, k = (r/4).as_integer_ratio()
    groups = {0:((8,),1), 4:((8*(k*M+c),), k*M+c+4*k)}
    for j in (1, 2, 3):
        m = M+j-1
        T = floor(beta[j]*j*M/8)
        W = 8*floor(M*T/(j+shift[j]/M)+F(1, 2))
        assert W > m and T > 0
        groups[j] = ((m,W-m), W//8+T)
    return [groups[j] for j in LABELS]


def rows(M, group, extra):
    weights, total = group
    if len(weights) == 1:
        a = 8*M*F(total,weights[0])-M
        return [(a,a)]
    k = (M-1)//8
    options = []
    for i in range(k-extra,k+extra+2):
        a = 8*M*F(i,weights[0])-M
        b = 8*M*F(total-i,weights[1])-M
        options.append((min(a,b),max(a,b)))
    return options


def cost(a,b):
    return max(a[1]-b[0],b[1]-a[0])


def radii(options):
    local = max(min(cost(x,y) for x in options[a] for y in options[b]) for a,b in EDGES)
    common = min(max(cost(t[a],t[b]) for a,b in EDGES) for t in product(*options))
    return local,common


def first_order(beta,s,t):
    b1,b2,b3 = (beta[j] for j in (1,2,3))
    local = max(-6, -t, s[3]+6/b3, t-s[1]+6/b1, s[2]+4/b2, s[1]+2/b1-2,
                -6-s[3]+2/b3, -10-s[2]+4/b2)
    return local,min(0,t-6,-12,-6)


def total_bound(r):
    b,_=params(r)
    return (b[1]+2*b[2]+b[3])*((7*r+36)/9)**2


def slope(r):
    return sum(F(w,81)*(7*r+36)*(7*a*r+14*b-36*a)/(a*r+b)**2
               for w,a,b in ((8,3,2),(8,1,5),(4,1,3)))


def main():
    rmax=F(80,21)
    tight=F(21056,729)
    assert F(28,47)*(F(188,27))**2 == tight
    lo,hi=F(1310065,10**6),F(1310066,10**6)
    assert slope(lo)<0<slope(hi)
    # Each denominator increases on [lo,hi]. Bound the quadratic numerator separately.
    b,_=params(hi)
    low=(b[1]+2*b[2]+b[3])*((7*lo+36)/9)**2
    assert F(89295,1000)<low<=total_bound(lo)<F(89296,1000)
    assert total_bound(F(131,100))<F(892953,10000)
    tested=0
    for r in (rmax,F(131,100),F(1),F(2),F(6)):
        beta,s=params(r)
        assert first_order(beta,s,-r)==(r,-12)
        for M in (257,513,1025,2049,4097,8193,16385,32769,65537):
            groups=make(M,r)
            two=[rows(M,g,0) for g in groups]
            en=[rows(M,g,1) for g in groups]
            local,common=radii(two)
            assert radii(en)==(local,common)
            for opt,wide in zip(two,en):
                if len(opt)==2:
                    assert all(x[0]<=y[0] and y[1]<=x[1] for x,y in ((wide[0],opt[0]),(wide[-1],opt[-1])))
            assert F(7,3)>common/local
            tested+=1
    examples=[]
    for r in (rmax,F(131,100)):
        for M in (65537, 8*10**7+1, 8*10**15+1):
            group=make(M,r)
            local,common=radii([rows(M,g,0) for g in group])
            gap=F(7,3)-common/local
            C=[sum(weights) for weights,S in group]
            examples.append({'r':str(r),'M':M,'M_gap':float(M*gap),
                             'max_capacity_times_gap_squared':float(max(C)*gap**2),
                             'total_capacity_times_gap_squared':float(sum(C)*gap**2)})
            if M>10**15:
                assert abs(M*(local-3)-r)<F(1,10**8) and abs(M*(common-7)+12)<F(1,10**8)
                assert abs(sum(C)*gap**2-total_bound(r))<F(1,10**8)
                if r==rmax:
                    assert abs(max(C)*gap**2-tight)<F(1,10**8)
    print(json.dumps({'enlarged_box_tests':tested,'max_constant':str(tight),
                      'total_root_bracket':[str(lo),str(hi)],'examples':examples},indent=2))


if __name__=='__main__':
    main()
