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
L,Q=10**174,3*10**115; A=[-G*aj,-G*dj]+[0]*13; B=[0,G*am]+[0]*13
U=C+[[e[i] if i==j else 0 for i in range(15)] for j in range(15)]; a=[-x*K/L**2 for x in A]; b=[x*H/L for x in B]
S=U+[[x/2 for x in a],[x/2 for x in b]]; piv=[5,0,3,15,16,4,1,19,20,28,22,23,2,25,26]
N=inv([S[j] for j in piv]); J=[]
for n in (N[9],N[11]):
    x,y=dot(n,A),dot(n,B); center=x*r+y*u+dot(n,m)+dot(n,a)/2+dot(n,b)/2; radius=sum(abs(dot(n,c)) for c in S)
    J.extend([(x,y,center+radius),(-x,-y,-center+radius)])
(x,y,_),(xx,yy,_),(v,w,_),_=J; det=x*w-y*v; assert det!=0
P=[]
for i,j in product((0,1),(2,3)):
    x,y,z=J[i]; v,w,s=J[j]; d=x*w-y*v; P.append(((z*w-y*s)/d,(x*s-z*v)/d))
assert all(x*p+y*q<=z for x,y,z in J for p,q in P)
V=[[-20595956478960878603459963868325993878478679250876281798974,21186925225599122258225505001589555384991751387289335751,203162222527402045083718728347005090494295341127157481808],[406514021138080657039828636463173324205076971249908906991,204303927775701005253524781256101433055848768790390029715,-48282720880487253524312999937117114722040577175508976617],[-12178364238519260233667147494869716020236972377897136923167,79003856736546030444843530404403692660719714460081860,122821729768267238874048518782780459043589257735902171230]]
W=inv(list(zip(*V))); assert all(x.denominator==1 for row in W for x in row); W=[list(map(int,row)) for row in W]
assert all(dot(v,w)==int(i==j) for i,v in enumerate(V) for j,w in enumerate(zip(*W)))
box=[]
for c,x,y in V:
    vals=[c+x*p+y*q for p,q in P]; box.append((ceil(Q*min(0,*vals)),floor(Q*max(0,*vals))))
assert box==[(-667,0),(0,99),(0,307)]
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
rows=enumerate_points(0); assert rows==enumerate_points(1) and len(rows)==16 and all(gcd(*v)==1 for v in rows)
assert rows[0][0]==17806234381258109587282830498169156983071759883747275436022354699213777277279350369632973173332364493955297032356634
Z=inv([U[j] for j in [5,0,3,15,16,4,1,19,20,21,22,23,2,25,26]])
T=F(6946008651,50000000); thresholds=[]
for q,p,h in rows:
    v=[x*(F(p,q)-r)+y*(F(h,q)-u)-w for x,y,w in zip(A,B,m)]
    assert any(abs(dot(n,v))>sum(abs(dot(n,c)) for c in U)+max(0,dot(n,a))/T**2+max(0,dot(n,b))/T for n in [Z[9],Z[10],[-x for x in Z[9]],[-x for x in Z[10]]] if dot(n,v)>=0)
print('PASS: two strips; exact invertible coordinates; 16 points; all excluded at t >=',T)
