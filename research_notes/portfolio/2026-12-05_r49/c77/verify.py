"""Outward-rounded 88-bit dyadic interval proof, with exact integer endpoint tests."""
from functools import lru_cache
from itertools import product, permutations
from math import isqrt
from fractions import Fraction as F
import json
from pathlib import Path
import sys

BITS=88
D=1<<BITS

class I:
    __slots__=('l','h')
    def __init__(self,l,h):
        assert l<=h
        self.l,self.h=l,h
    @staticmethod
    def q(x,y=1):
        return I((x*D)//y,-((-x*D)//y))
    def __add__(a,b):
        return I(a.l+b.l,a.h+b.h)
    def __neg__(a):
        return I(-a.h,-a.l)
    def __sub__(a,b):
        return a+(-b)
    def __mul__(a,b):
        p=(a.l*b.l,a.l*b.h,a.h*b.l,a.h*b.h)
        return I(min(p)//D,-((-max(p))//D))
    def inv(a):
        assert a.l*a.h>0
        return I(D*D//a.h,-((-D*D)//a.l))
    def __truediv__(a,b):
        return a*b.inv()
    def ab(a):
        if a.l>=0:return a
        if a.h<=0:return -a
        return I(0,max(-a.l,a.h))
    def mag(a):
        return max(-a.l,a.h)
    def mig(a):
        return max(0,a.l,-a.h)
    def mid(a):
        return I((a.l+a.h)//2,(a.l+a.h)//2)
    def power(a,k):
        assert a.l>=0
        if k==0:return ONE
        if k<0:return a.power(-k).inv()
        scale=(k-1)*BITS
        return I(a.l**k>>scale,-(-(a.h**k)>>scale))
    def root4(a):
        assert a.l>=0
        low=isqrt(isqrt(a.l << (3*BITS)))
        high=isqrt(isqrt(a.h << (3*BITS)))
        return I(low,high+(high**4<a.h<<(3*BITS)))
    def disjoint(a,b):
        return a.h<b.l or b.h<a.l
    def inside(a,b):
        return b.l<=a.l and a.h<=b.h
    def __repr__(a):
        return str((float(F(a.l,D)),float(F(a.h,D))))

O=I.q(0); ONE=I.q(1); FOUR=I.q(4)
T=I.q(1,32768).root4()
T4=I.q(1,32768)
DEN=10**12
# Centers sampled once, then used only as rational data.
CENTS=[(674230454447,376140396328),(710190661868,321877115883),
       (720114850000,379089724059),(729517026247,399328629843),
       (740352672702,404363766486),(750000000000,400000000000),
       (829766272209,287952111762)]
SCALE=(I.q(1<<25),I.q(1<<21))
RADIUS=I.q(1,1_000_000_000)
YR=I.q(1,1_000_000_000)
WR=I.q(1,10_000)
OUTER=I.q(1,5000)
WIDEN=16
def expand(center,r):
    return I(center.l-r.h,center.h+r.h)

@lru_cache(maxsize=30000)
def powers(l,h,ks):
    base=I(l,h).root4()
    return tuple(base.power(k) for k in ks)
def raw(X,Y):
    x6,x9,x15,x51,x66=powers(X.l,X.h,(6,9,15,51,66))
    y9,y42=powers(Y.l,Y.h,(9,42))
    common=x6*y42*(x9-FOUR*y9).ab()
    out=[]
    for t,t4,sc in ((ONE,ONE,SCALE[0]),(T,T4,SCALE[1])):
        out.append(sc*common*(ONE-FOUR*t*x15).ab()/((ONE+I.q(448)*t4*x51*y9)*(ONE+I.q(1792)*t4*t*x66*y9)))
    return out


class J:
    """Value, gradient and xx,xy,yy partials."""
    __slots__=('z','g','h')
    def __init__(self,z,g,h):
        self.z,self.g,self.h=z,g,h
    @staticmethod
    def c(z):
        return J(z,(O,O),(O,O,O))
    def mult(a,c):
        return J(a.z*c,[v*c for v in a.g],[v*c for v in a.h])
    def __add__(a,b):
        return J(a.z+b.z,[i+j for i,j in zip(a.g,b.g)],[i+j for i,j in zip(a.h,b.h)])
    def __neg__(a):
        return a.mult(I.q(-1))
    def __sub__(a,b):
        return a+(-b)
    def __mul__(a,b):
        return J(a.z*b.z,[a.z*bi+b.z*ai for ai,bi in zip(a.g,b.g)],
                 [a.z*b.h[k]+b.z*a.h[k]+a.g[i]*b.g[j]+a.g[j]*b.g[i]
                  for k,(i,j) in enumerate(((0,0),(0,1),(1,1)))])
    def inv(a):
        r=a.z.inv()
        return J(r,[-r*r*t for t in a.g],
                 [r*r*(I.q(2)*r*a.g[i]*a.g[j]-a.h[k])
                  for k,(i,j) in enumerate(((0,0),(0,1),(1,1)))])
    def ab(a):
        assert a.z.l*a.z.h>0
        return a if a.z.l>0 else -a

def powerjet(X,k,axis):
    p=X.root4().power(k)
    d=p*I.q(k,4)/X
    h=d*I.q(k-4,4)/X
    return J(p,(d,O),(h,O,O)) if axis==0 else J(p,(O,d),(O,O,h))
def jets(X,Y):
    x6,x9,x15,x51,x66=[powerjet(X,k,0) for k in (6,9,15,51,66)]
    y9,y42=[powerjet(Y,k,1) for k in (9,42)]
    common=x6*y42*(x9-y9.mult(FOUR)).ab()
    one=J.c(ONE)
    return [common.mult(sc)*(one-x15.mult(FOUR*t)).ab()*
            ((one+(x51*y9).mult(I.q(448)*t4))*(one+(x66*y9).mult(I.q(1792)*t4*t))).inv()
            for t,t4,sc in ((ONE,ONE,SCALE[0]),(T,T4,SCALE[1]))]
def dot(u,v):
    return sum((a*b for a,b in zip(u,v)),O)
def matvec(a,v):
    return [dot(row,v) for row in a]
def matmat(a,b):
    return [[dot(row,col) for col in zip(*b)] for row in a]
def inverse(a):
    (s,t),(u,v)=a
    d=s*v-t*u
    return [[v/d,-t/d],[-u/d,s/d]],d
def hess(h,v):
    a,b=v
    return h[0]*a*a+I.q(2)*h[1]*a*b+h[2]*b*b
def target():
    return [I.q(1030882782778,DEN),I.q(1176731827093,DEN)]
def slices(box,n):
    u=[box.l+(box.h-box.l)*i//n for i in range(n+1)]
    return [I(a,b) for a,b in zip(u,u[1:])]

def certificates():
    y0=target()
    ybox=[expand(t,YR) for t in y0]
    wide=[expand(t,WR) for t in y0]
    charts=[]; boxes=[]
    for i,p in enumerate(CENTS):
        center=[I.q(v,DEN) for v in p]
        box=[expand(v,RADIUS) for v in center]
        outer=[expand(v,OUTER) for v in center]
        boxes.append(outer)
        jj=jets(*box); jc=jets(*center)
        M=[v.g for v in jj]
        B,_=inverse([[z.mid() for z in v.g] for v in jc])
        B=[[v.mid() for v in row] for row in B]
        outer_rho,max_det,min_det=0,0,10**100
        for xb,yb in product(*(slices(v,WIDEN) for v in outer)):
            gm=[j.g for j in jets(xb,yb)]
            ro=matmat(B,gm)
            rho0=max(sum((I.q(int(k==l))-ro[k][l]).mag() for l in range(2)) for k in range(2))
            d0=gm[0][0]*gm[1][1]-gm[0][1]*gm[1][0]
            outer_rho=max(outer_rho,rho0)
            max_det=max(max_det,d0.mag());min_det=min(min_det,d0.mig())
        assert outer_rho<D and min_det>0,(i,outer_rho/D,min_det/D)
        wide_dis=matvec(B,[jc[j].z-wide[j] for j in range(2)])
        wide_fp=max(v.mag() for v in wide_dis)+(outer_rho*OUTER.h+D-1)//D
        assert wide_fp<OUTER.l,(i,wide_fp/D,outer_rho/D)
        mnorm=max(sum(v.mag() for v in row) for row in B)
        A,d=inverse(M)
        bm=matmat(B,M)
        rem=[[I.q(int(j==k))-bm[j][k] for k in range(2)] for j in range(2)]
        rho=max(sum(v.mag() for v in row) for row in rem)
        assert rho<D
        dis=matvec(B,[jc[j].z-ybox[j] for j in range(2)])
        fp=max(v.mag() for v in dis)+(rho*RADIUS.h+D-1)//D
        assert fp<RADIUS.l,(i,fp/D,RADIUS.l/D)
        charts.append(dict(j=jj,M=M,A=A,det=d,rho=rho,fp=fp,B=mnorm,outer_rho=outer_rho,wide_fp=wide_fp,wide_det=(min_det,max_det)))
        r=(max(v.mag() for v in wide_dis)*D+D-outer_rho-1)//(D-outer_rho)
        projected=jets(*[expand(v,I(0,r)) for v in center])
        gm=[z.g for z in projected]
        d0=gm[0][0]*gm[1][1]-gm[0][1]*gm[1][0]
        charts[-1]['wide']={'j':projected,'M':gm,'A':inverse(gm)[0] if d0.mig() else None}
    edges=curvature(charts)
    large_edges=curvature([v['wide'] for v in charts])
    assert len(edges)==42 and len(large_edges)>=18
    return wide,boxes,charts,edges,large_edges


def curvature(charts):
    edges={}
    for s,t in permutations(range(len(charts)),2):
        src,dest=charts[s],charts[t]
        if dest['A'] is None:
            continue
        trials=[]
        for v in [(ONE,O),(O,ONE),(ONE,ONE)]:
            w=matvec(dest['A'],matvec(src['M'],v))
            second=matvec(dest['A'],[hess(a.h,v)-hess(b.h,w) for a,b in zip(src['j'],dest['j'])])
            for j,z in enumerate(second):
                trials.append((z.mig(),j,[int(i.l//D) for i in v],z))
        lo,j,v,z=max(trials,key=lambda item:item[0])
        if lo>0:
            edges[s,t]=(j,v,z)
    return edges


def census(ybox,boxes,depth_limit=64):
    stats={'visited':0,'excluded':0,'captured':0,'outside':0,'max_split':0}
    stack=[(I(0,D),I(0,D),0)]
    found=set()
    while stack:
        x,y,d=stack.pop()
        stats['visited']+=1;stats['max_split']=max(stats['max_split'],d)
        if x.h<y.l:
            stats['outside']+=1;continue
        j=next((j for j,(a,b) in enumerate(boxes) if x.inside(a) and y.inside(b)),None)
        if j is not None:
            stats['captured']+=1;found.add(j);continue
        val=raw(x,y)
        if any(v.disjoint(t) for v,t in zip(val,ybox)):
            stats['excluded']+=1;continue
        assert d<depth_limit,(x,y)
        if x.h-x.l>=y.h-y.l:
            k=(x.h+x.l)//2
            stack.extend((u,y,d+1) for u in (I(x.l,k),I(k,x.h)))
        else:
            k=(y.h+y.l)//2
            stack.extend((x,u,d+1) for u in (I(y.l,k),I(k,y.h)))
    assert len(found)==len(boxes),found
    return stats


def decimal_interval(lo,hi,digits):
    scale=10**digits
    return {'lower_numerator':lo*scale//D,'upper_numerator':-((-hi*scale)//D),
            'denominator':scale}


def mass_bounds(charts,wide):
    bounds=[(v['wide_det'] if wide else (v['det'].mig(),v['det'].mag())) for v in charts]
    return sum(F(D,hi) for lo,hi in bounds),sum(F(D,lo) for lo,hi in bounds)


def report():
    wide,boxes,charts,edges,large_edges=certificates()
    xc,yc=I.q(3,4),I.q(2,5)
    assert all(z.inside(expand(q,YR)) for z,q in zip(raw(xc,yc),target()))
    for i,(a,b) in enumerate(boxes):
        assert 0<b.l<=b.h<a.l<=a.h<D
        for c,d in boxes[:i]:
            assert a.disjoint(c) or b.disjoint(d)
    assert all(z['rho']*30_000<D and 100*z['outer_rho']<59*D for z in charts)
    assert all(z['B']*100<48*D and z['wide_fp']*10_000<2*D for z in charts)
    assert all(z.mig()>7*D and z.mag()<53000*D for j,v,z in edges.values())
    lam=F(2**41,49**2)
    sm,SM=mass_bounds(charts,False);lg,LG=mass_bounds(charts,True)
    assert F(586387,10**8)<sm<SM<F(586394,10**8)
    assert F(53615,10**7)<lg<LG<F(6617,10**6)
    bounds={}
    for size,lower,upper,r,outpct,nano in [
        ('micro',sm,SM,F(1,10**9),8138,432),('wide',lg,LG,F(1,10**4),7963,452)]:
        assert 1-1/(F(1,1000)**2*lam*lower)>F(outpct,10**4)
        assert F(nano,10**6)**2*lam*lower>1
        bounds[size]={'area_lower_times_1e25':int(4*r*r*lower*10**25),
                      'area_upper_times_1e25':-((-4*r*r*upper*10**25)//1),
                      'density_lower_times_1e9':int(lower*10**9),
                      'density_upper_times_1e9':-((-upper*10**9)//1),
                      'nonunique_fraction_lower_at_delta_1e-3':str(F(outpct,10**4))}
    def export_edges(items):
        return [{'source':s+1,'target':t+1,'component':j+1,'direction':v,
                 'curvature':decimal_interval(z.l,z.h,3)} for (s,t),(j,v,z) in items.items()]
    return dict(status='PASS',arithmetic='88-bit outward dyadic bounds; exact integer checks',
                output_center_numerators=[1030882782778,1176731827093],
                output_center_denominator=DEN,source_centers=[list(p) for p in CENTS],source_center_denominator=DEN,
                outer_tiles_per_branch=WIDEN**2,census=census(wide,boxes),
                charts=[dict(branch=i+1,micro_signed_det=decimal_interval(z['det'].l,z['det'].h,3),
                             wide_abs_det=decimal_interval(*z['wide_det'],3),
                             wide_contraction_upper_times_10000=-((-z['outer_rho']*10000)//D))
                        for i,z in enumerate(charts)],
                micro_edges=export_edges(edges),wide_edges=export_edges(large_edges),mass=bounds)


if __name__=='__main__':
    result=report()
    path=Path(__file__).with_name('certificate.json')
    if sys.argv[1:]==['--write']:
        path.write_text(json.dumps(result,indent=2,ensure_ascii=False)+'\n')
    else:
        assert result==json.loads(path.read_text())
    print('PASS exact_branches=7 ordered_curvatures=%d wide_ordered_curvatures=%d census=%s'
          %(len(result['micro_edges']),len(result['wide_edges']),result['census']))
