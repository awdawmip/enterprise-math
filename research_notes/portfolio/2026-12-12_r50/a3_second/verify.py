"""Second term for K_{2,2,2}. Python 3.10+, exact rational arithmetic."""
from fractions import Fraction as Q
from itertools import product,combinations
from math import ceil, floor, isqrt
import json


def hmin(j):
    r = (6*j-128) % 72
    return min(Q(r,30),Q(72-r,6))


def theta(j):
    return j-hmin(j)


def sigma(j):
    return j+hmin(j)


def phase(x):
    j = ceil(x)
    while theta(j) < x:
        j += 1
    return j


def phase_table():
    table = []
    for j in range(12):
        assert theta(j-1) < theta(j)
        assert sigma(j-1) <= sigma(j)
        assert theta(j+12)-theta(j) == sigma(j+12)-sigma(j) == 12
        r = (6*j-128) % 72
        floor_h = min(max(3*c/10,-3*c/2) for c in (Q(r,9),Q(r,9)-8))
        assert hmin(j) == floor_h
        table.append([j,r,hmin(j),theta(j),sigma(j)])
    lo = min(sigma(j)-theta(j) for j in range(12))
    hi = max(sigma(j+1)-theta(j) for j in range(12))
    assert lo == Q(4,15) and hi == Q(14,3)
    assert -Q(1088,225)+lo/10 == -Q(1082,225)
    assert -Q(1088,225)+hi/10 == -Q(983,225)
    return table


def simplest(a,b):
    # Componentwise smallest positive numerator and denominator.
    assert 0 < a <= b
    if ceil(a) <= b:
        return Q(ceil(a))
    k = floor(a)
    return k+1/simplest(1/(b-k),1/(a-k))


def test_fractions():
    count = 0
    for d in range(2,21):
        for a in range(1,d+1):
            for b in range(a,d+1):
                q = simplest(Q(a,d),Q(b,d))
                assert a <= d*q <= b
                assert all(ceil(Q(a*j,d)) > Q(b*j,d)
                           for j in range(1,q.denominator))
                count += 1
    return count


def candidates(T):
    k = Q(7,3)-Q(100,27)/T
    root = isqrt(T.numerator//T.denominator)
    for m in range(floor(T)-root-2,ceil(T)+root+3):
        if m % 8 != 3 or (m-T)**2 > T:
            continue
        a = Q(4,m+1)
        c = Q(10,m+2)
        r = (Q(100,9)/T-c)/(k+1)
        q0 = 1+2*r
        q1 = 1-a-r
        w = q0-q1
        z = (k-1)*q1-q0
        assert w > 0 and z > 0
        delta0 = 8*q1/w
        delta = ceil(delta0)
        if delta-delta0 > Q(1,2):
            continue
        lo = m*(delta+8)/q0
        hi = m*((k-2)*delta-8)/z
        assert lo <= hi
        assert hi-lo == m*(k-1)*w*(delta-delta0)/(q0*z)
        first = ceil(lo)
        first += (delta-first) % 8
        assert first+16 > hi
        for n in range(first,floor(hi)+1,8):
            high = 2-Q(m*delta,n)
            low = 2-Q(m*(delta+8),n)
            g0 = 4-r
            g1 = -3+c+k*(high+2-a)
            gu = (k*low+3-c)/(k-1)
            assert gu-g0 == k*q0*(n-lo)/((k-1)*n)
            assert gu-g1 == k*z*(hi-n)/((k-1)*n)
            left = Q(1,8)+(max(g0,g1)-2)/(8*m)
            right = Q(1,8)+(gu-2)/(8*m)
            x = simplest(left,right)
            yield m,delta,n,x


def construct(T,m,delta,n,x):
    # Each coordinate tuple is (capacity,numerator), using the low coarse row.
    k = (m-3)//8
    c2 = 8*floor(Q(2*m*m,11)+Q(1,2))
    c3 = m*(m-6)-2
    a = Q(1,8)-Q(1,4*(m+4))
    vertices = [
        [(a.denominator,a.numerator)],
        [(m,k),(n,(n-delta)//8)],
        [(m+1,k),(c2,c2//8)],
        [(m+2,k),(c3,(c3+m)//8)],
        [(x.denominator,x.numerator)],
        [(8,1)]]
    assert (c3+m) % 8 == (n-delta) % 8 == 0
    parts = [0,1,2,1,0,2]
    edges = [(i,j) for i,j in combinations(range(6),2) if parts[i]!=parts[j]]
    rows = []
    for vertex in vertices:
        row = []
        for step in (range(-2,4) if len(vertex)==2 else [0]):
            nums = [b+(step if i==0 else -step) for i,(d,b) in enumerate(vertex)]
            assert min(nums) >= 0
            y = [8*m*(Q(num,d)-Q(1,8))+2 for num,(d,b) in zip(nums,vertex)]
            row.append((min(y),max(y)))
        if len(vertex) == 2:
            a0,a1 = row[2:4]
            assert all(s <= a0[0] <= a0[1] <= t for s,t in row[:2])
            assert all(s <= a1[0] <= a1[1] <= t for s,t in row[4:])
        rows.append(row)

    def gap(u,v):
        return max(u[1]-v[0],v[1]-u[0])

    R = max(min(gap(u,v) for u,v in product(rows[i],rows[j])) for i,j in edges)
    E = min(max(gap(c[i],c[j]) for i,j in edges) for c in product(*rows))
    kappa = Q(7,3)-Q(100,27)/T
    assert E >= kappa*R
    cap = []
    for tau in range(2):
        cap.append(max((sum if tau else max)(a for a,b in v) for v in vertices))
        assert cap[-1] == max(n+tau*m,x.denominator)
    return dict(vertices=vertices,R=R,E=E,capacities=cap)


def solve(T):
    best = [None,None]
    count = 0
    for row in candidates(T):
        m,delta,n,x = row
        count += 1
        for tau in range(2):
            key = (max(n+tau*m,x.denominator),n+tau*m,row)
            if best[tau] is None or key < best[tau]:
                best[tau] = key
    X = 16*T-Q(2648,45)
    j = phase(X)
    answers = []
    for tau,(cost,_,row) in enumerate(best):
        m,delta,n,x = row
        witness = construct(T,*row)
        assert cost == witness["capacities"][tau]
        corr = (cost-Q(8,5)*T*T)/T-tau
        pred = -Q(1088,225)+(sigma(j)-X)/10
        answers.append(dict(tau=tau,cost=cost,m=m,delta=delta,n=n,x4=x,
                            index=5*delta+8*m,scaled_correction=corr,
                            predicted=pred,witness=witness))
    return dict(T=T,X=X,index=j,window_count=count,answers=answers)


# Weighted Taylor coefficients in 1,v,v^2,c with v=(m-T)/T and c=1/T.
class Expansion:
    def __init__(self,a,b=0,d=0,e=0):
        self.coef = tuple(map(Q,(a,b,d,e)))

    @staticmethod
    def cast(a):
        return a if isinstance(a,Expansion) else Expansion(a)

    def __add__(self,a):
        return Expansion(*(x+y for x,y in zip(self.coef,self.cast(a).coef)))

    __radd__ = __add__

    def __neg__(self):
        return Expansion(*(-x for x in self.coef))

    def __sub__(self,a):
        return self+(-a)

    def __rsub__(self,a):
        return a+(-self)

    def __mul__(self,a):
        u,v,w,t = self.coef
        x,y,z,s = self.cast(a).coef
        return Expansion(u*x,u*y+v*x,u*z+v*y+w*x,u*s+t*x)

    __rmul__ = __mul__

    def inv(self):
        x,y,z,t = self.coef
        return Expansion(1/x,-y/x**2,y*y/x**3-z/x**2,-t/x**2)

    def __truediv__(self,a):
        return self*self.cast(a).inv()

    def __rtruediv__(self,a):
        return a*self.inv()


def expansions():
    v,c = Expansion(0,1),Expansion(0,0,0,1)
    k = Q(7,3)-Q(100,27)*c
    a = 4/(1+v+c)
    b = 10/(1+v+2*c)
    r = (Q(100,9)-b)/(k+1)
    w = a+3*r
    n = 8*(1+v)/w
    delta = 8*(1-c*(a+r))/w
    assert r.coef == (Q(1,3),3,-3,Q(172,27))
    assert w.coef == (5,5,-5,Q(136,9))
    assert n.coef == (Q(8,5),0,Q(8,5),-Q(1088,225))
    assert delta.coef == (Q(8,5),-Q(8,5),Q(16,5),-Q(2648,225))
    assert ((1+v)*r/(2*(2-c*r))-Q(1,12)).coef[:2] == (0,Q(5,6))
    tests = []
    for Y in (0,1):
        d = (8-8*v+Y*c)/5
        s = 2*(1+v)*(d+8*c)*r/(1+2*c*r)
        assert s.coef == (Q(16,15),Q(48,5),-Q(32,3),Q(2*Y,15)+Q(3376,135))
        h = 5*(d-delta)
        j = 16+Y*c
        assert (s+6*d-Q(2,3)*(j+h)+Q(128,9)*c).coef == (0,0,0,0)
        tests.append(s.coef)
    return dict(r=r.coef,w=w.coef,n=n.coef,delta=delta.coef,D=tests)


def main():
    table = phase_table()
    tests = []
    for j in range(12):
        x = 12*10**6+(theta(j-1)+theta(j))/2
        tests.append(solve((x+Q(2648,45))/16))
    for j,offset in ((10,-Q(1,100)),(6,Q(1,100))):
        x = 12*10**8+theta(j)+offset
        tests.append(solve((x+Q(2648,45))/16))
    for t in tests:
        for a in t["answers"]:
            assert abs(a["scaled_correction"]-a["predicted"]) < Q(1,25)
    return dict(table=table,series=expansions(),rational_checks=test_fractions(),
                windows=tests)


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("run with assertions enabled")
    print(json.dumps(main(),sort_keys=True,indent=2,default=str))
