"""Exact coverage and exclusion; no SymPy or LP. Run with PREFIX-1195 frozen grids and fixture."""
from fractions import Fraction as F
from itertools import combinations, product
from math import gcd, lcm, ceil, floor
from pathlib import Path
from hashlib import sha256
import json, sys
sys.set_int_max_str_digits(0)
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
for p,h in [('grid1194.json','7b2b728656e15fbd165a8e9a21f3f65102faf298c6441397b2f01241b29e8205'),('grid1195.json','a3cf0050c5fc9bd582cde44d46ea9b0214742ce2d26e60493f7ba9653badac9e'),('fixture1141.json','cb38649b5a98a767b9658c9792af8d21f66b1c2f9290d1e7160b6cc602b6481a')]: assert sha256(Path(p).read_bytes()).hexdigest()==h
D=json.load(open('fixture1141.json')); r,u,aj,am,dj,K,H=[F(D[k]) for k in ('r0','u','aj','am','dj','K','H')]
L,Q=10**178,10**117; PIV=[5,0,3,15,16,4,1,19,20,21,22,23,2,25,26]
def model(D):
    G=D['G'];m,e,C=[D[k] for k in ('m','e','cols')];assert len(m)==len(e)==15 and len(C)==12 and all(x>0 for x in e)
    A=[-G*aj,-G*dj]+[0]*13;B=[0,G*am]+[0]*13;U=C+[[e[i] if i==j else 0 for i in range(15)] for j in range(15)]
    a=[-x*K/L**2 for x in A];b=[x*H/L for x in B];Z=inv([U[j] for j in PIV]);return m,A,B,U,a,b,Z
D=json.load(open('grid1194.json')); E=json.load(open('grid1195.json')); s=E['G']//D['G'];assert s==10**6 and E['G']==s*D['G']
for i in range(15): assert abs(E['m'][i]-s*D['m'][i])+sum(abs(c[i]-s*d[i]) for c,d in zip(E['cols'],D['cols']))+E['e'][i]<=s*D['e'][i]
m,A,B,U,a,b,Z=model(D);J=[]
for n in Z:
    for sg in (1,-1):
        n1=[sg*x for x in n];x,y=dot(n1,A),dot(n1,B);z=x*r+y*u+dot(n1,m)+sum(abs(dot(n1,c)) for c in U)+max(0,dot(n1,a))+max(0,dot(n1,b));J.append((x,y,z))
# An independent pair of two-sided strips guarantees boundedness.
assert J[14][0]*J[22][1]-J[14][1]*J[22][0]
P=set()
for (x,y,z),(v,w,h) in combinations(J,2):
    d=x*w-y*v
    if d:
        p,q=(z*w-y*h)/d,(x*h-z*v)/d
        if all(a*p+b*q<=c for a,b,c in J):P.add((p,q))
assert len(P)==7
V=[[603982666854831815931225301499302251046462042710781532522450,1582201135428759745300116508904110525795577030746695864483,-6434321321532959750070848784298748430693997762446633536919],[102896762192794219689335322483926914506552374333738066027765,365838985816521035838374334857001736878410436233900978628,-1116998535657114791586306050482146705650618125284843773000],[-169952257508848744563705274763900665650739075953015596929007,3170967565903929966276668305031895694918654607079057615640,1028500678039304855798189755374951485902403594418565787165]]
W=inv(list(zip(*V)));assert all(x.denominator==1 for row in W for x in row);W=[list(map(int,row)) for row in W];assert all(dot(v,w)==int(i==j) for i,v in enumerate(V) for j,w in enumerate(zip(*W)))
box=[]
for c,x,y in V:
    vals=[c+x*p+y*q for p,q in P];box.append((ceil(Q*min(0,*vals)),floor(Q*max(0,*vals))))
assert box==[(-428,491),(-118,38),(-132,122)]
cs=[(tuple(-x for x in W[0]),-1),(tuple(W[0]),Q)]
for x,y,z in J:
    c=(-z,x,y);d=lcm(*(F(t).denominator for t in c));cs.append((tuple(int(d*dot(c,w)) for w in zip(*W)),0))
def enum(k):
    i,j=[x for x in range(3) if x!=k];out=[]
    for x,y in product(range(box[i][0],box[i][1]+1),range(box[j][0],box[j][1]+1)):
        lo,hi=box[k]
        for c,d in cs:
            z=d-c[i]*x-c[j]*y
            if c[k]>0:hi=min(hi,z//c[k])
            elif c[k]<0:lo=max(lo,-((-z)//c[k]))
            elif z<0:lo=hi+1
            if lo>hi:break
        for z in range(lo,hi+1):
            v=[0]*3;v[i],v[j],v[k]=x,y,z;assert all(dot(c,v)<=d for c,d in cs);out.append(tuple(dot(w,v) for w in W))
    return sorted(out)
rows=enum(0);assert rows==enum(2) and len(rows)==54;rows=[v for v in rows if gcd(*v)==1];assert len(rows)==46
assert rows[0][0]==319584890569322136892744753874492655259281112188804632788431498575342667016570397629978475263536727910188987821839645
m,A,B,U,a,b,Z=model(E)
cert=[[100000000,10,1],[100000000,3,-1],[100000000,3,1],[100000000,3,-1],[100000000,3,-1],[100000000,3,-1],[100000000,3,1],[100000000,3,-1],[100000000,3,-1],[100000000,4,1],[100000000,3,-1],[100000000,8,1],[166655464,3,1],[100000000,3,-1],[100000000,3,1],[100000000,13,-1],[100000000,3,-1],[100000000,3,1],[100000000,3,-1],[100000000,10,-1],[100000000,3,1],[100000000,4,1],[100000000,8,-1],[100000000,3,-1],[100000000,3,1],[100000000,3,-1],[100000000,7,1],[100000000,3,-1],[100000000,3,1],[100000000,3,1],[100000000,9,1],[100000000,3,1],[100000000,3,-1],[100000000,11,-1],[100000000,9,1],[100000000,3,-1],[100000000,3,1],[100000000,10,1],[100000000,3,-1],[100000000,3,1],[100000000,10,-1],[100000000,3,1],[100000000,3,-1],[100000000,13,1],[100000000,3,-1],[100000000,10,-1]]
assert len(cert)==len(rows)
for (q,p,h),(k,j,sg) in zip(rows,cert):
    v=[x*(F(p,q)-r)+y*(F(h,q)-u)-w for x,y,w in zip(A,B,m)];n=[sg*x for x in Z[j]]
    d=dot(n,v)-sum(abs(dot(n,c)) for c in U);ca=max(0,dot(n,a));cb=max(0,dot(n,b))
    assert d>0 and d*k*k>cb*k*10**8+ca*10**16
assert max(c[0] for c in cert)==166655464 and sum(c[0]==10**8 for c in cert)==45
print('PASS: 7 vertices; two exact enumerations, 54 points, 46 primitive; 15 nesting rows; 46 exclusions, 45 at t=1; threshold 166655464/10^8')
