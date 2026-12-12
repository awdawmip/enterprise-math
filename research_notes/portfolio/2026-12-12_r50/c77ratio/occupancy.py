"""Exact dyadic enclosures. A unit here means 10^-3 of Delta."""
from collections import defaultdict
from itertools import product
import json,sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent))
from geometry import (q, I, D, BASE, SCALES, T, point, patch, inverse, mult,
                      times, dot, resolve, ceil)


# Two unimodular columns and an optional reflection of the output y axis.
COLUMNS = [((1,1),(-1170,-1169),1),
           ((6,-23),(-19,73),-1),
           ((-34,-33),(101,98),1),
           ((137,60),(-290,-127),-1),
           ((146,71),(-401,-195),1),
           ((-29,-17),(592,347),-1),
           ((-8,-5),(75,47),-1)]


def matrix(J,j):
    U,V,refl = COLUMNS[j]
    assert abs(U[0]*V[1]-U[1]*V[0]) == 1
    Jsc = tuple(tuple(x*1000/SCALES[i]*(refl if i else 1) for x in row)
                for i,row in enumerate(J))
    return mult(Jsc,tuple(zip(U,V)))


def parameters(M):
    (a,b),(alpha,beta) = M
    beta = -beta
    assert min(z.l for z in (a,b,alpha,beta)) > 0
    area = a*beta+b*alpha
    return a,b,alpha,beta,area


def matrix_bounds(j):
    # Mean value in the two output variables, for each reduced basis entry.
    _,J,H,_ = patch(j)
    A = inverse(J)[0]
    U,V,refl = COLUMNS[j]
    center = matrix(point(j)[1],j)
    M, derivatives = [], []
    for i in range(2):
        row,grad = [],[]
        for l,h in enumerate((U,V)):
            g = times(tuple(zip(*A)),times(H[i],h))
            g = tuple(x*1000/SCALES[i]*(refl if i else 1) for x in g)
            radius = ceil(sum(x.mag() for x in g),10**9)
            row.append(center[i][l].enlarge(radius))
            grad.append(g)
        M.append(row)
        derivatives.append(grad)
    return M, derivatives


class Jet:
    def __init__(self,x,c=None,g=None):
        if isinstance(x,int):
            x = q(x)
        self.v = x
        self.c = c if c is not None else x
        self.g = g if g is not None else (q(0),q(0))

    @property
    def l(self):
        return self.v.l

    @property
    def h(self):
        return self.v.h

    def __abs__(self):
        assert self.l*self.h > 0
        return self if self.l > 0 else -self

    def __add__(self,b):
        if not isinstance(b,Jet):
            b = Jet(b)
        return Jet(self.v+b.v,self.c+b.c,tuple(x+y for x,y in zip(self.g,b.g)))

    __radd__ = __add__

    def __neg__(self):
        return Jet(-self.v,-self.c,tuple(-x for x in self.g))

    def __sub__(self,b):
        return self + (-b)

    def __rsub__(self,b):
        return -self + b

    def __mul__(self,b):
        if not isinstance(b,Jet):
            b = Jet(b)
        return Jet(self.v*b.v,self.c*b.c,tuple(self.v*y+b.v*x for x,y in zip(self.g,b.g)))

    __rmul__ = __mul__

    def inv(self):
        return Jet(self.v.inv(),self.c.inv(),tuple(-x/self.v/self.v for x in self.g))

    def __truediv__(self,b):
        if not isinstance(b,Jet):
            b = Jet(b)
        return self*b.inv()

    def __rtruediv__(self,b):
        return self.inv()*b

    def average(self):
        # Symmetry of the square kills the constant part of each slope.
        radius = ceil(sum(x.h-x.l for x in self.g),4*10**9)
        mean = self.c.enlarge(radius)
        return I(max(mean.l,self.v.l),min(mean.h,self.v.h))


def with_slopes(j):
    bounds, grad = matrix_bounds(j)
    M = matrix(point(j)[1],j)
    return [[Jet(x,y,g) for x,y,g in zip(a,b,c)] for a,b,c in zip(bounds,M,grad)]


def box_shifts(M,s):
    # All nonzero lattice displacements meeting the difference of two s-squares.
    inv,det = inverse(M)
    radius = [sum(abs(z).h for z in row)*s.h//(D*D) for row in inv]
    out = []
    for u,v in product(*(range(-r,r+1) for r in radius)):
        if u == v == 0:
            continue
        w = [x*u+y*v for x,y in M]
        if any(z.l>s.h or z.h < -s.h for z in w):
            continue
        assert all(z.l*z.h>0 and max(-z.l,z.h)<s.l for z in w)
        out.append((u,v,w))
    return out


def tiles(M,s):
    # Conditional count with a fixed anchor at a uniform point of the square.
    shifts = box_shifts(M,s)
    cuts = [[Jet(0),s],[Jet(0),s]]
    tests = []
    for u,v,w in shifts:
        pair = []
        for i,z in enumerate(w):
            boundary = s-z if z.l>0 else -z
            cuts[i].append(boundary)
            pair.append((boundary,z.l>0))
        tests.append(pair)
    spans = []
    for cut in cuts:
        cut.sort(key=lambda t:t.l)
        assert all(a.h < b.l for a,b in zip(cut,cut[1:]))
        spans.append([(a.h,b-a) for a,b in zip(cut,cut[1:])])
    sizes = defaultdict(lambda:Jet(0))
    for (x,dx),(y,dy) in product(*spans):
        k = 1 + sum(all(at < z.l if positive else at >= z.h
                        for (z,positive),at in zip(pair,(x,y))) for pair in tests)
        sizes[k] += dx*dy
    vol = parameters(M)[4]
    dist = [Jet(0)] + [sizes[k]/(k*vol) for k in range(1,1+max(sizes))]
    dist[0] = 1-sum(dist)
    mean = sum(k*v for k,v in enumerate(dist))
    err = mean-s*s/vol
    assert err.l<=0<=err.h
    return dist,[(u,v) for u,v,w in shifts]


def convolution(P,Q):
    out = [Jet(0) for _ in range(len(P)+len(Q)-1)]
    for i,p in enumerate(P):
        for j,r in enumerate(Q):
            out[i+j] += p*r
    return out


def stock_slope(solved,target):
    xy,J,H,_ = solved
    x,y = xy
    h = (-135,-131)
    v = 4*T*x.root4()**15
    g = 448*T**4*x.root4()**51*y.root4()**9
    k = 1792*T**5*x.root4()**66*y.root4()**9
    def change(t,i,j):
        return t*(h[0]*i/(4*x)+h[1]*j/(4*y))
    factor = 4-v/(1-v)-4*g/(1+g)-5*k/(1+k)
    direction = (-change(v,15,0)/(1-v)**2
                 -4*change(g,51,9)/(1+g)**2
                 -5*change(k,66,9)/(1+k)**2)
    c = q(-15,8)
    dp = times(inverse(J)[0],(q(0),-c*target[1]*factor))
    slope = c*(dot(J[1],h)*factor+target[1]*direction)+dot(dp,times(H[1],h))
    return slope*1000/SCALES[1]


def run():
    corner = (BASE[0]+q(1,10**9),BASE[1]-q(1,10**9))
    resolved = [resolve(j,corner) for j in range(7)]
    matrices = [matrix(t[1],j) for j,t in enumerate(resolved)]
    R = matrices[2][1][0]-matrices[2][1][1]
    assert R.l>q(1509,1000).h and R.h<q(151,100).l
    M = [with_slopes(j) for j in range(7)]
    r3 = M[2][1][0]-M[2][1][1]
    assert r3.g[0].l>0 and r3.g[1].h<0
    _,J,H,_ = resolved[2]
    G = times(tuple(zip(*inverse(J)[0])),times(H[1],(-135,-131)))
    G = (G[0]*1000/SCALES[1],-G[1]*1000/SCALES[1])
    assert all(g.l>0 for g in G)
    p_dist = [Jet(1)]
    masses, branches = [], []
    factor = q(1)
    for j in range(7):
        a,b,alpha,beta,vol = parameters(M[j])
        if j in (1,2):
            assert (a+b).l>(alpha+beta).h and max(a.h,b.h)<(alpha+beta).l
            if j == 1:
                assert (alpha+beta).h < q(126,100).l
                assert not box_shifts(M[j],Jet(q(76,100)))
            else:
                assert min(a.l,b.l,alpha.l,beta.l)>0
                assert max(a.h,b.h,alpha.h,beta.h) < q(14,10).l
                assert (alpha+beta).l>q(1509,1000).h and (alpha+beta).h<q(151,100).l
                near = box_shifts(M[j],Jet(q(151,100)))
                assert {(u,v) for u,v,_ in near} == {(-1,0),(1,0),(0,-1),(0,1),(-1,1),(1,-1)}
        else:
            assert min((a+b).l,(alpha+beta).l)>q(152,100).h
        assert not box_shifts(M[j],Jet(q(11,100)))
        masses.append(1/vol)
        p,h = tiles(M[j],Jet(1))
        assert min(t.l for t in p)>0
        p_dist = convolution(p_dist,p)
        if j == 2:
            a0,b0,c0,d0,m0 = parameters(matrices[j])
            val = (a0+b0-R)/m0
        else:
            C = [[Jet(u) for u in row] for row in matrices[j]]
            pstar,_ = tiles(C,Jet(R))
            val = pstar[int(j==1)].v
        assert val.l>0
        factor *= val
        branches.append({
            "branch":j+1, "basis":COLUMNS[j],
            "a_b_alpha_beta_volume_times_1e10":[t.v.bounds(10) for t in (a,b,alpha,beta,vol)],
            "shifts_at_unit":h,
            "probability_means_times_1e12":[t.average().bounds(12) for t in p],
            "corner_factor_times_1e16":val.bounds(16)})
    assert len(p_dist)==29
    mean = sum(masses).average()
    check = sum(i*p for i,p in enumerate(p_dist)).average()-mean
    assert check.l<=0<=check.h
    low = 2*sum(masses[i]*masses[j] for j in range(7) for i in range(j)).average()/mean
    high = factor*10**18/(24*G[0]*G[1]*R*R*mean)
    collision = 1-p_dist[1].average()/mean
    assert collision.l > q(99380529,10**8).h and collision.h < q(99380530,10**8).l
    assert all(x.l > 0 for x in p_dist)
    return {"branches":branches,
            "probability_means_times_1e16":[x.average().bounds(16) for x in p_dist],
            "mean_count_at_unit_times_1e12":mean.bounds(12),
            "collision_at_unit_times_1e12":collision.bounds(12),
            "critical_s_times_1e26":R.bounds(26),
            "slope_wrt_b_over_c_times_1e12":stock_slope(resolved[2],corner).bounds(12),
            "corner_inward_derivative_magnitudes_times_1e12":[x.bounds(12) for x in G],
            "micro_signed_derivative_ranges_times_1e8":[x.bounds(8) for x in r3.g],
            "low_s_quadratic_coefficient_times_1e8":low.bounds(8),
            "near_critical_cubic_coefficient_times_1e5":high.bounds(5)}


if __name__=="__main__":
    print(json.dumps(run(),sort_keys=True,indent=2))
