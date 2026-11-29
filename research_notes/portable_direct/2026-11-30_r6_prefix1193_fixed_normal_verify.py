"""Exact standard-library certificate; input grid1191.json and fixture1141.json."""
from fractions import Fraction as F
from itertools import product
from math import gcd,lcm,ceil,floor
from pathlib import Path
from hashlib import sha256
import json,sys
sys.set_int_max_str_digits(0)
for p,h in [('grid1191.json','280ff653f34e719fbe08542c8f4eba5a59c55cdecfe9b4a5ea61bd125d35e7e3'),('fixture1141.json','cb38649b5a98a767b9658c9792af8d21f66b1c2f9290d1e7160b6cc602b6481a')]:
    assert sha256(Path(p).read_bytes()).hexdigest()==h
def dot(x,y): return sum(a*b for a,b in zip(x,y))
def inv(cols):
    d=len(cols); M=[[F(cols[j][i]) for j in range(d)]+[F(i==j) for j in range(d)] for i in range(d)]
    for k in range(d):
        j=next(j for j in range(k,d) if M[j][k]); M[k],M[j]=M[j],M[k]; p=M[k][k]; M[k]=[x/p for x in M[k]]
        for j in range(d):
            if j!=k:
                p=M[j][k]; M[j]=[x-p*y for x,y in zip(M[j],M[k])]
    assert all(M[i][j]==int(i==j) for i in range(d) for j in range(d))
    return [row[d:] for row in M]
D=json.load(open('grid1191.json')); G=D['G']; m,e,C=[D[k] for k in ('m','e','cols')]; assert len(C)==12 and all(x>0 for x in e)
D=json.load(open('fixture1141.json')); r,u,aj,am,dj,K,H=[F(D[k]) for k in ('r0','u','aj','am','dj','K','H')]
L=10**176
Q=10**116
A=[-G*aj,-G*dj]+[0]*13; B=[0,G*am]+[0]*13
U=C+[[e[i] if i==j else 0 for i in range(15)] for j in range(15)]; a=[-x*K/L**2 for x in A]; b=[x*H/L for x in B]
Z=inv([U[j] for j in [5,0,3,15,16,4,1,19,20,21,22,23,2,25,26]])
# Zero-model normals remain fixed at all scales; add exact signed support payments.
J=[]
for n in (Z[9],Z[10]):
    for sg in (1,-1):
        n1=[sg*x for x in n]; x,y=dot(n1,A),dot(n1,B)
        z=x*r+y*u+dot(n1,m)+sum(abs(dot(n1,c)) for c in U)+max(0,dot(n1,a))+max(0,dot(n1,b)); J.append((x,y,z))
P=[]
for i,j in product((0,1),(2,3)):
    x,y,z=J[i]; v,w,s=J[j]; d=x*w-y*v; assert d
    P.append(((z*w-y*s)/d,(x*s-z*v)/d))
assert all(x*p+y*q<=z for x,y,z in J for p,q in P)
print('widths',[float(max(v[i] for v in P)-min(v[i] for v in P)) for i in range(2)],flush=True)
V=[[-31148264632927816208967796817343016601895343743773783094177, 838481640185139689302769473556399691301047546263309536471, 132853068773720269860515247381317090649722290161023746570], [89498855890860717484548689079667678513700171042091202383625, -246993793653845433891755165380898158596475150422809028657, -849328643247385792139318531888014902440907136022414671919], [-13397906301933502204786633404259235992852203291646863644140, -612832779470366469730129500237899895474885586656710007285, 267669892409728999446987518594131803209710989262429101081]]
W=inv(list(zip(*V))); assert all(x.denominator==1 for row in W for x in row); W=[list(map(int,row)) for row in W]
assert all(dot(v,w)==int(i==j) for i,v in enumerate(V) for j,w in enumerate(zip(*W)))
box=[]
for c,x,y in V:
    vals=[c+x*p+y*q for p,q in P]; box.append((ceil(Q*min(0,*vals)),floor(Q*max(0,*vals))))
print('box',box,flush=True)
cs=[(tuple(-x for x in W[0]),-1),(tuple(W[0]),Q)]
for x,y,z in J:
    c=(-z,x,y); d=lcm(*(F(t).denominator for t in c)); cs.append((tuple(int(d*dot(c,w)) for w in zip(*W)),0))
def enumerate_points(k):
    i,j=[x for x in range(3) if x!=k]; out=[]
    for x,y in product(range(box[i][0],box[i][1]+1),range(box[j][0],box[j][1]+1)):
        lo,hi=box[k]
        for c,d in cs:
            z=d-c[i]*x-c[j]*y
            if c[k]>0: hi=min(hi,z//c[k])
            elif c[k]<0: lo=max(lo,-((-z)//c[k]))
            elif z<0: lo=hi+1
            if lo>hi: break
        for z in range(lo,hi+1):
            v=[0]*3; v[i],v[j],v[k]=x,y,z; assert all(dot(c,v)<=d for c,d in cs); out.append(tuple(dot(w,v) for w in W))
    return sorted(out)
orders=sorted(range(3),key=lambda k: -(box[k][1]-box[k][0]))
rows=enumerate_points(orders[0]); print('all',len(rows),flush=True)
assert rows==enumerate_points(orders[1]); rows=[v for v in rows if gcd(*v)==1]; print('primitive',len(rows),'min',rows[0][0] if rows else None,flush=True)
# For each candidate, the same four signed directions certify a threshold if possible.
Tgrid=10**8; thresholds=[]; zero=[]
for q,p,h in rows:
    v=[x*(F(p,q)-r)+y*(F(h,q)-u)-w for x,y,w in zip(A,B,m)]
    best=None
    for n in Z + [[-x for x in row] for row in Z]:
        d=dot(n,v)-sum(abs(dot(n,c)) for c in U)
        if d<=0: continue
        ca=max(0,dot(n,a)); cb=max(0,dot(n,b))
        def ok(k): return d*k*k>cb*k*Tgrid+ca*Tgrid*Tgrid
        lo,hi=Tgrid,Tgrid
        while not ok(hi): hi*=2
        while lo<hi:
            mid=(lo+hi)//2
            if ok(mid): hi=mid
            else: lo=mid+1
        assert ok(lo)
        best=lo if best is None else min(best,lo)
    thresholds.append(best)
    if best is None: zero.append((q,p,h))
print('zero strip survivors',len(zero),'max threshold',max((t for t in thresholds if t is not None),default=Tgrid),flush=True)
json.dump(dict(L=L,Q=Q,V=V,W=W,box=box,rows=rows,thresholds=thresholds,zero_strip_survivors=zero),open('result1193_all.json','w'))
qstar=53707123123482038378848956487462060382991963690822668832061047218757815151419298132820213984946150840500787056765486
print('lower candidates',sum(q<qstar for q,p,h in rows),'threshold',max(t for (q,p,h),t in zip(rows,thresholds) if q<qstar),flush=True)
