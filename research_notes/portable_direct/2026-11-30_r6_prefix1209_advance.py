"""Exact external auxiliary support enumeration, inheriting PREFIX-1201 frozen inputs.
LLL proposes a unimodular chart; all coverage arithmetic is exact and does not rely on LLL quality.
"""
from fractions import Fraction as F
from itertools import combinations,product
from math import gcd,lcm,ceil,floor
from pathlib import Path
from hashlib import sha256
import json,sys
sys.set_int_max_str_digits(0)
import verify1197 as v
assert sha256(Path('grid1208.json').read_bytes()).hexdigest()=='4191bf92bb1db653efaaaa843c34937c81f0a26a8bc0399ea01c0b6ef0608dff'
assert sha256(Path('advance1203_wide.json').read_bytes()).hexdigest()=='fc5fdb9dc3009772102b03b035b475f43387c0ca5f707970756cfa8bed58df09'
D=json.load(open('grid1208.json'));G=D['G'];m,e,C=[D[k] for k in ('m','e','cols')]
oldgrid=json.load(open('grid1201.json')); s=G//oldgrid['G']; assert s*oldgrid['G']==G
for i in range(15):
 assert abs(m[i]-s*oldgrid['m'][i])+sum(abs(c[i]-s*d[i]) for c,d in zip(C,oldgrid['cols']))+e[i]<=s*oldgrid['e'][i]
L=10**182; r,u=v.r,v.u; A=[-G*v.aj,-G*v.dj]+[0]*13;B=[0,G*v.am]+[0]*13
U=C+[[e[i] if i==j else 0 for i in range(15)] for j in range(15)]
a=[-x*v.K/L**2 for x in A];b=[x*v.H/L for x in B]
dot,inv,primitive,cross=v.dot,v.inv,v.primitive,v.cross
Z=inv([U[j] for j in [5,0,3,15,16,4,1,19,20,21,22,23,2,25,26]])
Z2=inv([U[j] for j in [12,13,3,15,16,4,5,2,19,21,1,22,0,25,26]])
N=inv([c[:12] for c in C]);P=[]
for k in range(12,15):P.append(primitive([-sum(C[j][k]*N[j][i] for j in range(12)) for i in range(12)]+[F(int(k==j)) for j in range(12,15)]))
assert all(dot(n,c)==0 for n in P for c in C)
V0=list(zip(*P));ns=sorted(set(n for j,k in combinations(range(15),2) if (n:=primitive(cross(V0[j],V0[k]))) is not None))
full=[primitive([sum(n[j]*P[j][k] for j in range(3)) for k in range(15)]) for n in ns];assert all(dot(n,c)==0 for n in full for c in C)
prior=[z['normal'] for f in ('clear1204.json','clear1208.json') for z in json.load(open(f))]
ns=sorted(set(primitive(n) for n in Z+Z2+full+prior)); assert None not in ns
Jall=[]
for n0 in ns:
 for sg in (1,-1):
  n=[sg*x for x in n0];x,y=dot(n,A),dot(n,B);s=x*r+y*u+dot(n,m)+sum(abs(dot(n,c)) for c in U);ca=max(0,dot(n,a));cb=max(0,dot(n,b));Jall.append((x,y,s,ca,cb))
print('signed directions',len(Jall),flush=True)
def polygon(T):
 J=[(x,y,s+ca/T**2+cb/T) if T else (x,y,s) for x,y,s,ca,cb in Jall]
 i,j=next((i,j) for i,j in combinations(range(0,len(J),2),2) if J[i][0]*J[j][1]!=J[i][1]*J[j][0]);x,y,z=J[i];v0,w,h=J[j];det=x*w-y*v0
 P=[((a0*w-y*b0)/det,(x*b0-a0*v0)/det) for a0,b0 in [(z,h),(-J[i+1][2],h),(-J[i+1][2],-J[j+1][2]),(z,-J[j+1][2])]]
 for x,y,z in J:
  if not P:break
  Pnew=[]
  for aa,bb in zip(P,P[1:]+P[:1]):
   da=z-x*aa[0]-y*aa[1];db=z-x*bb[0]-y*bb[1]
   if da>=0:Pnew.append(aa)
   if da*db<0:Pnew.append(tuple((da*vv-db*uu)/(da-db) for uu,vv in zip(aa,bb)))
  P=list(dict.fromkeys(Pnew))
 assert all(x*p+y*q<=z for p,q in P for x,y,z in J)
 return P,J

def enum(P,J,V,W,Q,axis):
 if not P:return [],[]
 box=[]
 for c,x,y in V:
  vals=[c+x*p+y*q for p,q in P];box.append((ceil(Q*min(0,*vals)),floor(Q*max(0,*vals))))
 cs=[(tuple(-x for x in W[0]),-1),(tuple(W[0]),Q)]
 for x,y,z in J:
  c=(-z,x,y);d=lcm(*(F(t).denominator for t in c));cs.append((tuple(int(d*dot(c,w)) for w in zip(*W)),0))
 # Include coordinate box in the elimination system.
 for k,(l,h) in enumerate(box):
  cs.extend([(tuple(int(k==a) for a in range(3)),h),(tuple(-int(k==a) for a in range(3)),-l)])
 i,j=sorted([x for x in range(3) if x!=axis],key=lambda k:box[k][1]-box[k][0]);out=[]
 pos=[(c,d) for c,d in cs if c[axis]>0];neg=[(c,d) for c,d in cs if c[axis]<0]
 projected=[(c[i],c[j],d) for c,d in cs if c[axis]==0]
 for c,d in pos:
  for e,f in neg:
   # Positive linear combination eliminates last coordinate.
   a,b,g=(-e[axis]*c[i]+c[axis]*e[i],-e[axis]*c[j]+c[axis]*e[j],-e[axis]*d+c[axis]*f)
   z=gcd(a,b,g) or 1; projected.append((a//z,b//z,g//z))
 projected=list(set(projected))
 for x in range(box[i][0],box[i][1]+1):
  lo,hi=box[j]
  for a,b,d in projected:
   z=d-a*x
   if b>0:hi=min(hi,z//b)
   elif b<0:lo=max(lo,-((-z)//b))
   elif z<0:lo=hi+1
   if lo>hi:break
  for y in range(lo,hi+1):
   l,h=box[axis]
   for c,d in cs:
    z=d-c[i]*x-c[j]*y
    if c[axis]>0:h=min(h,z//c[axis])
    elif c[axis]<0:l=max(l,-((-z)//c[axis]))
    elif z<0:l=h+1
    if l>h:break
   for z in range(l,h+1):
    vv=[0]*3;vv[i],vv[j],vv[axis]=x,y,z;out.append(tuple(dot(w,vv) for w in W))
 return sorted(out),box

if __name__=='__main__':
 parent=json.load(open('sweep1205.json'))[-1]; V,W=parent['V'],parent['W']; assert all(dot(v,w)==int(i==j) for i,v in enumerate(V) for j,w in enumerate(zip(*W)))
 results=[]
 for Q,T in [(10**129,F(10**13)),(10**129,F(10**14)),(10**129,F(0)),(10**130,F(10**15)),(10**130,F(10**16)),(10**130,F(0))]:
  P,J=polygon(T); active=[(x,y,z) for x,y,z in J if any(x*p+y*q==z for p,q in P)] if len(P)>=3 else J
  box=[]
  for c,x,y in V:
   vals=[c+x*p+y*q for p,q in P];box.append((ceil(Q*min(0,*vals)),floor(Q*max(0,*vals))))
  axes=sorted(range(3),key=lambda i:box[i][0]-box[i][1]);print('START',Q,T,box,axes,flush=True)
  rows,b1=enum(P,active,V,W,Q,axes[0]); other,b2=enum(P,active,V,W,Q,axes[1]);assert rows==other and b1==b2==box and len(set(rows))==len(rows)
  # Both passes cover a superset defined by necessary active inequalities. Filter by all original inequalities.
  cs=[]
  for x,y,z in J:
   c=(-z,x,y);d=lcm(*(F(t).denominator for t in c));cs.append(tuple(int(d*t) for t in c))
  rows=[z for z in rows if all(dot(c,z)<=0 for c in cs)]
  prim=[z for z in rows if gcd(*z)==1]; assert all(0<z[0]<=Q for z in rows)
  print('DONE',Q,T,'vertices',len(P),'active',len(active),'points',len(rows),'primitive',len(prim),'min',prim[0][0] if prim else None,flush=True)
  results.append(dict(T=str(T),L=L,Q=Q,V=V,W=W,vertices=len(P),active=len(active),box=box,points=len(rows),primitive=len(prim),rows=prim));json.dump(results,open('sweep1209.json','w'))
