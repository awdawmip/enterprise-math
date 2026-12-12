"""Finite checks for the A3 strain bounds. No time evolution, no floating point."""
from fractions import Fraction as F
from itertools import product
from math import isqrt
import json


class Q:
    """Q(i, sqrt(2), sqrt(3)), basis indexed by the bit mask of these roots."""
    def __init__(self, x=0, bit=0):
        if type(x) is Q:
            self.c = x.c
        elif type(x) in (F, int):
            self.c = {bit: F(x)} if x else {}
        else:
            self.c = {k:v for k,v in x.items() if v}

    def __eq__(self, b):
        return self.c == Q(b).c

    def __add__(self, b):
        m = self.c.copy()
        for i, v in Q(b).c.items():
            m[i] = m.get(i, 0)+v
        return Q(m)

    __radd__ = __add__

    def __neg__(self):
        return Q({k:-v for k,v in self.c.items()})

    def __sub__(self, b):
        return self+(-Q(b))

    def __rsub__(self, b):
        return Q(b)-self

    def __mul__(self, b):
        m = {}
        for i, a in self.c.items():
            for j, d in Q(b).c.items():
                t = i & j
                value = a*d*(-1 if t&1 else 1)*(2 if t&2 else 1)*(3 if t&4 else 1)
                m[i^j] = m.get(i^j,0)+value
        return Q(m)

    __rmul__ = __mul__

    def __truediv__(self, r):
        assert isinstance(r, int) and r
        return self*F(1,r)

    def conj(self):
        return Q({k:-v if k&1 else v for k,v in self.c.items()})


I, R, S = Q(1,1), Q(1,2), Q(1,4)


def dot(a,b):
    return sum(x*y for x,y in zip(a,b))


def cross(a,b):
    return tuple(a[i]*b[j]-a[j]*b[i] for i,j in ((1,2),(2,0),(0,1)))


def bar(a):
    return tuple(x.conj() for x in a)


def sub(a,b):
    return tuple(x-y for x,y in zip(a,b))


def hel(k):
    e = tuple(int(x==0) for x in k)
    h = tuple((R*x+I*y)/2 for x,y in zip(e,cross(k,e)))
    assert dot(h,bar(h)) == 1 and dot(h,k) == 0
    assert all(I*x == R*y for x,y in zip(cross(k,h),h))
    return h


def weight(q,h):
    n = dot(q,q)
    root = {2:R, 4:Q(2), 6:R*S, 8:2*R}[n]
    assert root*root == n
    return tuple(root*R/2*(x-y*dot(q,h)/n)-I*root*z/n
                 for x,y,z in zip(h,q,cross(q,h)))


def gram():
    shell = [k for k in product((-1,0,1),repeat=3) if dot(k,k)==2]
    A = [k for k in shell if abs(sum(k))==2]
    B = [k for k in shell if sum(k)==0]
    h = {k:hel(k) for k in shell}
    rows = {k:{sub(k,p):cross(bar(h[k]),h[p]) for p in A if p!=k} for k in shell}
    G = {}
    for k in shell:
        for l in shell:
            G[k,l] = sum((dot(r,weight(q,bar(rows[l][q]))) for q,r in rows[k].items() if q in rows[l]), Q(0))
    for k in shell:
        for l in shell:
            assert G[k,l] == G[l,k].conj()
    return A,B,G


def shell_checks():
    A,B,G = gram()
    cycle = [(-1,0,1), (-1,1,0), (0,1,-1), (1,0,-1), (1,-1,0), (0,-1,1)]
    assert set(B) == set(cycle)
    d = 3*(1+S)/8
    c = F(1,16)+I*(R-2)/8
    assert c*c.conj() == (25-16*R)/256
    entries = shared = nz = 0
    for k in A+B:
        for l in A+B:
            count = sum(p != k and sub(l,sub(k,p)) in A for p in A)
            shared += int(count >= 2)
            entries += 1
            t = Q()
            if k in A and l in A:
                if k == l:
                    t = d
                elif k.index(0) != l.index(0):
                    t = -3*(S if sum(k) == sum(l) else Q(1))/16
            elif k in B and l in B:
                i,j = cycle.index(k), cycle.index(l)
                if i == j:
                    t = d+R/2
                elif (i-j)%6 in (1,5):
                    t = c if i%2 == 0 else c.conj()
            assert t == G[k,l], (k,l)
            nz += int(t != 0)
    return A, dict(entries=entries, nonzero=nz, multiple_paths=shared)


def project(k,v):
    d = F(1,dot(k,k))*dot(k,v)
    return tuple(a-b*d for a,b in zip(v,k))


def commutator_checks(A):
    tests = 0
    for p in A:
        a = hel(p)
        # Fourier coefficient of u^T S u, u=(1,1,1)/sqrt(3).
        m = I*sum(p)*sum(a)/3
        assert m*m.conj() == F(2,9)
        for q in product(range(-1,2),repeat=3):
            k = tuple(x+y for x,y in zip(p,q))
            if not any(k) or not any(q):
                continue
            for i in range(3):
                f = project(q,tuple(int(i==j) for j in range(3)))
                lhs = sub(cross(k,cross(a,f)),project(k,cross(a,cross(q,f))))
                rhs = project(k,tuple(x*dot(p,f)+y*dot(a,f) for x,y in zip(a,p)))
                assert lhs == rhs
                tests += 1
    return tests


def sqrt_lo(x):
    """Lower endpoint, with absolute error less than 10^-30."""
    value = F(x)
    assert value >= 0
    scale = 10**30
    return F(isqrt((value.numerator*scale**2)//value.denominator),scale)


def sqrt_hi(x):
    return sqrt_lo(x)+F(1,10**30)


def floor_10(x,n):
    return int(x*10**n)


def scalar_checks(A):
    x = F(7,20)
    p = x**3/4+7*x**4/32-2*x/15+F(1,30)
    dp = 3*x*x/4+7*x**3/8-F(2,15)
    assert dp < 0 and p+dp*(F(1,2)-x) == F(1177,15360000)
    assert F(67,15)+F(9,25) < F(11,5)**2
    assert 2*F(281,150)**2 < F(53,20)**2
    counts = {}
    for q in product(range(-2,3), repeat=3):
        r = dot(q,q)
        if r == 1:
            sites = {}
            for p in A:
                k = sub(q,p)
                if dot(k,k)>2:
                    multiplicity = sum(dot(sub(k,b),sub(k,b))==1 for b in A)
                    sites[k] = (dot(k,k), multiplicity)
            assert sorted(sites.values()) == [(3,1),(3,3),(5,1),(5,1)]
        if r not in (2,3,4,5):
            continue
        for side,limit in [('row',[0,0,0,470,528,447]),
                           ('column',[0,0,427,470,235,447])]:
            if limit[r] == 0:
                continue
            norms = [dot(sub(q,p),sub(q,p)) for p in A]
            norms = [u for u in norms if u >= (2 if side=='row' else 3)]
            upper = sum(F(1,2)-F(r+u-2,4)/sqrt_hi(r*u) for u in norms)
            assert upper < F(limit[r],1000)
            key = side+'_'+str(r)
            counts[key] = counts.get(key,0)+1
    return counts


def e0(t,root):
    return F(7,6)+13*t*t/24+t*root(2*(1-t*t))/3


def evaluate_f(lo,hi):
    assert 0 < lo <= hi < 2
    def rad(x):
        return 59+112*x+152*x**2
    lower = (2*sqrt_lo(2)*(2-hi)+sqrt_lo(rad(lo)))/(6*sqrt_hi(1+2*hi**2))
    upper = (2*sqrt_hi(2)*(2-lo)+sqrt_hi(rad(hi)))/(6*sqrt_lo(1+2*lo**2))
    return lower,upper


def geometry_checks():
    # Build H from its eigenspaces. Check (20)-(23) and both coordinates of (27)
    # using exact representatives of rational unit circles, including both signs.
    u = (S/3,)*3
    v = (R*S/6,R*S/6,-R*S/3)
    w = (R/2,-R/2,Q())
    assert all(dot(x,y) == int(i==j) for i,x in enumerate((u,v,w))
               for j,y in enumerate((u,v,w)))

    def pair(x):
        return (1-x*x)/(1+x*x), 2*x/(1+x*x)

    cases = 0
    for a,b,c in product((F(0),F(1,183),F(-1,209)),
                         (F(0),F(1,6),F(5,28)),
                         (F(0),F(1,7),F(-4,11))):
        rho,tau = pair(a)
        h,ell = pair(b)
        C,D = pair(c)
        V = tuple(x*C+y*D for x,y in zip(v,w))
        W = tuple(y*C-x*D for x,y in zip(v,w))
        U = tuple(rho*x-tau*y for x,y in zip(u,W))
        N = tuple(tau*x+rho*y for x,y in zip(u,W))
        H = [[h*(p*r-q*s)+ell*(p*s+q*r) for r,s in zip(U,V)] for p,q in zip(U,V)]
        t = h*rho*rho
        assert dot(u,[dot(row,u) for row in H]) == t
        assert all(dot(row,N) == 0 for row in H)
        g = tuple(dot(row,u)-t*y for row,y in zip(H,u))
        r = tuple(row[i]-2*S*g[i]/3 for i,row in enumerate(H))
        assert all(dot(u,y) == 0 for y in (g,r))
        assert dot(g,g) == 1-tau*tau-t*t
        assert dot(r,r) == t*t/6+2*tau*tau/3
        z = C+I*D
        assert dot(v,g)+I*dot(w,g) == rho*(ell-I*tau*h)*z
        assert dot(v,r)+I*dot(w,r) == ((1+tau*tau)*h*R*S/6-I*R*S*tau*ell/3)*z.conj()*z.conj()
        bs = tuple(y-x*S/3 for x,y in zip(g,r))
        energy = Q()
        for i in range(3):
            j,k = (i+1)%3,(i+2)%3
            assert bs[i] == H[j][k]-t/2
            shifted = tuple(int(index!=i) for index in range(3))
            raw = project(shifted,[dot(row,shifted) for row in H])
            energy += dot(raw,raw)/2
            da,db = H[j][j]-H[k][k], t-bs[i]
            assert dot(raw,raw)/2 == da*da/4+db*db/2
        assert energy == F(3,2)+3*t*t/8-dot(bs,bs)
        if a == c == 0:
            assert energy == F(7,6)+13*t*t/24+R*t*ell/3
        cases += 1
    return cases


def extremum_checks():
    s,t = F(933,1000),F(940,1000)
    threshold = F('2.32151')
    assert evaluate_f(F('0.26'),F('0.26'))[0] > threshold
    assert s*s < 1/(1+2*F('0.26')**2) < t*t
    assert threshold**2/3 > F('1.7964695')
    for r in (s,t):
        assert e0(r,sqrt_hi) < F('1.7964695')
        x = sqrt_lo((1-r*r)/(2*r*r))
        y = sqrt_hi((1-r*r)/(2*r*r))
        assert F(1,4)<x<=y<F(7,25)
        ratio = lambda a:(59+112*a+152*a*a)/(32*(2-a)**2)
        assert 1 < ratio(x) <= ratio(y) < F('1.03')**2
    assert (69+sqrt_hi(297))/48 < F('1.796536')
    assert s/sqrt_hi(6)-sqrt_hi((1-s*s)/3) > F('0.17')
    assert 2*F('0.17')*(F(2,3)+F('0.8')) > F('0.49')
    assert F('0.000067')/F('0.49') < F('0.00015')
    gamma = F('0.00015')
    assert t/(1-gamma) < F('0.941')
    assert F('0.34')**2 < (1-gamma)-t*t/(1-gamma)
    assert 1-s*s < F('0.36')**2
    assert s*s/6 > F('0.38')**2
    assert t*t/6+2*gamma/3 < F('0.39')**2
    assert F('0.38')*F('0.34')/sqrt_hi(3) > F('0.07')
    assert 2*t/(1-gamma)/sqrt_lo(6) < F('0.8')
    assert F('5.0625')+F('1.45')*F('4.39') < 12
    assert F('0.0625')+F('1.45')*F('0.31') < F('0.55')
    assert F('0.49')-12*F('0.03') == F('0.13')
    assert F('0.07')-F('0.55')*F('0.03') == F('0.0535')

    def quartic(x):
        return 192*x**4+880*x**3+759*x**2+24*x-74
    # Both sides are polynomials of degree at most four.
    for j in range(5):
        a = (28+17*j-56*j*j)**2
        b = 2*(1+4*j)**2*(59+112*j+152*j*j)
        assert a-b == -9*quartic(j)
    lo,hi = F(1,4),F(7,25)
    assert quartic(lo)<0<quartic(hi)
    for _ in range(80):
        mid = (lo+hi)/2
        if quartic(mid) < 0:
            lo = mid
        else:
            hi = mid
    scale = 10**16
    i = floor_10(lo,16)
    lo,hi = F(i,scale),F(i+1,scale)
    assert quartic(lo)<0<quartic(hi)
    a,b = evaluate_f(lo,hi)
    assert F('2.3215217976') < a < b < F('2.3215217978')
    return dict(root_scaled_16=[i,i+1],essential_norm_scaled_13=[floor_10(a,13),floor_10(b,13)+1])


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Run with Python assertions enabled")
    shifts, shell = shell_checks()
    out = dict(shell=shell, commutators=commutator_checks(shifts),
               scalar=scalar_checks(shifts), geometry=geometry_checks(),
               extremum=extremum_checks())
    print(json.dumps(out,indent=2,sort_keys=True))
