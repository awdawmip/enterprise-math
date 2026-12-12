"""Sharp late pair gap, first possible dyadic triple and short pair.

Default mode verifies the recorded integer bases. --derive recomputes them.
"""
from fractions import Fraction as F
from hashlib import sha256
from itertools import product
import json
from math import gcd, prod
from pathlib import Path
import sys

HERE = Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
from window import START, E, parameters, candidates


def dot(x,y):
    return sum(a*b for a,b in zip(x,y))


def cross(u,v):
    return [u[i-2]*v[i-1]-u[i-1]*v[i-2] for i in range(3)]


def sub(x,y,m):
    return [a-m*b for a,b in zip(x,y)]


def inverse(v):
    det = dot(v[0],cross(v[1],v[2]))
    assert abs(det)==1
    cols = [[x*det for x in cross(v[j-2],v[j-1])] for j in range(3)]
    for i in range(3):
        for j in range(3):
            assert dot(v[i],cols[j])==int(i==j)
    return list(zip(*cols))


def propose(rect):
    """Size/Lovasz checks by integer Gram minors. No reduction property is assumed."""
    g,x,X,y,Y = rect
    a = [[2*g,0,0],[x+X,X-x,0],[y+Y,0,Y-y]]
    v = [[int(i==j) for j in range(3)] for i in range(3)]
    i = 1
    while i < 3:
        d = dot(a[0],a[0])
        for j in reversed(range(i)):
            if j == 0:
                p,q = dot(a[0],a[i]),d
            else:
                t = dot(a[0],a[1])
                p = d*dot(a[1],a[i])-t*dot(a[0],a[i])
                q = d*dot(a[1],a[1])-t*t
            m = (2*p+q)//(2*q)
            if m:
                a[i]=sub(a[i],a[j],m)
                v[i]=sub(v[i],v[j],m)
        if i == 1:
            swap = 4*dot(a[1],a[1]) < 3*d
        else:
            det1 = d*dot(a[1],a[1])-dot(a[0],a[1])**2
            det2 = d*dot(a[2],a[2])-dot(a[0],a[2])**2
            swap = 4*det2 < 3*det1
        if swap:
            a[i-1],a[i] = a[i],a[i-1]
            v[i-1],v[i] = v[i],v[i-1]
            i=max(1,i-1)
        else:
            i+=1
    return v


def solve(rect, Q, v):
    g,x,X,y,Y = rect
    w = inverse(v)
    corners = [(g,p,h) for p in (x,X) for h in (y,Y)]
    bounds = []
    for row in v:
        vals = [0] + [dot(row,z)*Q for z in corners]
        bounds.append([-(max(-k for k in vals)//g),max(vals)//g])
    size = prod(b-a+1 for a,b in bounds)
    assert size < 1000000
    hits = []
    for t in product(*(range(a,b+1) for a,b in bounds)):
        q,p,h = (dot(row,t) for row in w)
        if 0<q<=Q and q*x<=p*g<=q*X and q*y<=h*g<=q*Y:
            hits.append((q,p,h))
    hits.sort()
    prim = [row for row in hits if gcd(*row)==1]
    reduced = [row for row in hits if gcd(*row[:2])==1]
    return {"primitive":len(prim), "reduced":len(reduced), "all":len(hits),
            "chart_size":size, "bounds":bounds, "Q":Q,
            "digest":sha256(json.dumps(hits,separators=(",",":")).encode()).hexdigest(),
            "first":prim[0] if prim else None,"first_reduced":reduced[0] if reduced else None}


def strip(g,r,c,level,start):
    if level==212:
        L = 10**level
        assert g%(L*L)==0
        return g,r-10*g//(L*L),r+1,c,c+1+20*g//L
    if level==525:
        # Every window with a hit has L>start/2.
        return g,r+(-40*g//(start*start)),r+1,c,c+1-(-40*g//start)
    if level==1040:
        return g,r-1,r+1,c,c+1+20*(g//10**1040)
    assert level == 1060
    fac = 10**7
    return fac*g,fac*r-1,fac*(r+1),fac*c,fac*(c+1)+1


def witness(g,r,c,d,q,p,h,L,triple):
    last = 2*L-1
    z = last-((last+h*pow(p,-1,q))%q)
    a = z-(2 if triple else 1)*q
    assert L<=a<z<2*L
    b = a+q
    delta = F(2*d+1,2*g)
    shift = delta*q*q/(2*a*b*z) if triple else F(0)
    rho = F(p,q)+delta/(a*z)
    cc = F(h,q)-delta*(F(1,a)+F(1,z))+shift
    assert r < g*rho < r+1 and c < g*cc < c+1
    for m in range(a,z+1,q):
        j, rem = divmod(p*m+h,q)
        assert not rem
        e = rho*m+cc+delta/m-j
        assert e == (-shift if a<m<z else shift)
        assert abs(e)*m*m < E
    return {"start":L, "last":z, "first":a, "triple":triple,
            "floor_max_error_ratio_times_1e12":int(shift*z*z*10**12/E)}


def evidence(data=None):
    g,r,c,d = parameters()
    w = json.loads((HERE/"window.json").read_bytes())
    assert w["first_unresolved"][1] >= 10**525
    # One rational approximation suffices to remove all q<=10^198 for L>=10^212.
    pp,qq = candidates(g,r,10**206)
    y,x = pp[-1],qq[-1]
    assert gcd(y,x)==1 and x>10**198
    gap = max(abs(x*r-y*g),abs(x*(r+1)-y*g))
    assert 10**198*(gap*10**424+x*(10+2*E)*g) < g*10**424
    assert 9*g<d and 4*E*10**1050 < (10*g-d-1)*10**198
    assert d+1+g//10<10*g and 20*E<10**198
    charts = {}
    for level, Q in [(212,10**212),(525,10**525),(1040,10**696),(1060,3*10**700)]:
        box=strip(g,r,c,level,w["first_unresolved"][1])
        saved = data["charts"][str(level)] if data else None
        mat = saved["V"] if saved else propose(box)
        if saved:
            Q = saved["Q"]
        stats = solve(box,Q,mat)
        while not stats["first_reduced"]:
            Q *= 2
            stats=solve(box,Q,mat)
        charts[str(level)] = {**stats,"V":mat}
    u=charts["525"]["first_reduced"][0]
    v=charts["1040"]["first_reduced"][0]
    assert 9*u*u > 4*E*10**1040
    assert 9*v*v > 4*E*10**1060
    final=charts["1060"]
    q,p,h=final["first_reduced"]
    # The minimum in the enlarged strip already lies strictly in the permanent box.
    assert r*q < p*g < (r+1)*q
    assert (c*q*10**8+q) < h*g*10**8 < (c+1)*q*10**8
    assert (p*g*10**8+q) < (r+1)*q*10**8
    assert 2*q<10**1060
    assert d+1+20*E*g//START < 10*g
    triple_L=pair_L=START
    while 4*E*g*triple_L <= d*q*q:
        triple_L*=2
    while pair_L<q*q:
        pair_L*=2
    return {"slope_test":[y,x],"charts":charts,
            "first_short_pair":witness(g,r,c,d,q,p,h,pair_L,False),
            "first_triple":witness(g,r,c,d,q,p,h,triple_L,True)}


if __name__=="__main__":
    assert sys.argv[1:] in ([],["--derive"])
    source = None if len(sys.argv)>1 else json.loads((HERE/"relations.json").read_bytes())
    print(json.dumps(evidence(source),sort_keys=True,indent=2))
