"""Exact external auxiliary support enumeration, inheriting PREFIX-1201 frozen inputs.
Reuse old exact unimodular chart; standard-library replay only.
"""
from fractions import Fraction as F
from itertools import combinations,product
from math import gcd,lcm,ceil,floor
from pathlib import Path
from hashlib import sha256
import json,sys
sys.set_int_max_str_digits(0)
import verify1197 as v
assert sha256(Path('grid1204.json').read_bytes()).hexdigest()=='bbbcd1ee61379b42e06dd554d888c1ee2b7a9a0c99876939e47b5f1581242695'
assert sha256(Path('advance1203_wide.json').read_bytes()).hexdigest()=='fc5fdb9dc3009772102b03b035b475f43387c0ca5f707970756cfa8bed58df09'
D=json.load(open('grid1204.json'));G=D['G'];m,e,C=[D[k] for k in ('m','e','cols')]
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
prior=[z['normal'] for z in json.load(open('clear1204.json'))]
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
 i,j=[x for x in range(3) if x!=axis];out=[]
 for x,y in product(range(box[i][0],box[i][1]+1),range(box[j][0],box[j][1]+1)):
  lo,hi=box[axis]
  for c,d in cs:
   z=d-c[i]*x-c[j]*y
   if c[axis]>0:hi=min(hi,z//c[axis])
   elif c[axis]<0:lo=max(lo,-((-z)//c[axis]))
   elif z<0:lo=hi+1
   if lo>hi:break
  for z in range(lo,hi+1):
   vv=[0]*3;vv[i],vv[j],vv[axis]=x,y,z;out.append(tuple(dot(w,vv) for w in W))
 return sorted(out),box
# Exact finite-list transfer using frozen parent integer coverage.
D=json.load(open('grid1206c.json')); assert D['G']==G
m1,e1,C1=[D[k] for k in ('m','e','cols')]; assert all(abs(m1[i]-m[i])+sum(abs(c[i]-d[i]) for c,d in zip(C1,C))+e1[i]<=e[i] for i in range(15))
S={0,1,3,4,5,6,7,13,14}; assert all(m1[i]==m[i] and e1[i]==e[i] and all(c[i]==d[i] for c,d in zip(C1,C)) for i in range(15) if i not in S)
N=inv([c[:12] for c in C1]); P1=[]
for k in range(12,15):P1.append(primitive([-sum(C1[j][k]*N[j][i] for j in range(12)) for i in range(12)]+[F(int(k==j)) for j in range(12,15)]))
V0=list(zip(*P1)); ns1=sorted(set(n for j,k in combinations(range(15),2) if (n:=primitive(cross(V0[j],V0[k]))) is not None)); full1=[primitive([sum(n[j]*P1[j][k] for j in range(3)) for k in range(15)]) for n in ns1];assert all(dot(n,c)==0 for n in full1 for c in C1)
T=10**8; Q=10**126; parent=json.load(open('sweep1205.json'))[3]; assert parent['Q']==Q and parent['T']==str(T) and len(parent['rows'])==367
# Verify parent complete coverage by exact clipping and two elimination orders.
P,J=polygon(F(T)); V,W=parent['V'],parent['W']; assert all(dot(v,w)==int(i==j) for i,v in enumerate(V) for j,w in enumerate(zip(*W)))
active=[(x,y,z) for x,y,z in J if any(x*p+y*q==z for p,q in P)]
allrows,box=enum(P,active,V,W,Q,1); other,_=enum(P,J,V,W,Q,2); assert allrows==other and len(set(allrows))==len(allrows); rows=[z for z in allrows if gcd(*z)==1]; assert rows==[tuple(z) for z in parent['rows']]
# Exact support tests; primitive normalization not relied on for correctness.
U1=C1+[[e1[i] if i==j else 0 for i in range(15)] for j in range(15)]
pre=[]
for n in full1+full+ns:
 for sg in (1,-1):
  nn=[sg*z for z in n]; x,y=dot(nn,A),dot(nn,B); center=x*r+y*u+dot(nn,m1); cost=sum(abs(dot(nn,c)) for c in U1)+F(max(0,dot(nn,a)),T**2)+F(max(0,dot(nn,b)),T)
  den=lcm(*(F(z).denominator for z in [x,y,center,cost])); pre.append((int(x*den),int(y*den),int(center*den),int(cost*den),nn))
records=[]; remaining=[]
for q,p,h in rows:
 best=F(-1); idx=None
 for j,(x,y,cost0,cost,n) in enumerate(pre):
  lhs=x*p+y*h-q*cost0; rhs=q*cost
  if lhs>rhs:
   ratio=F(lhs,rhs) if rhs else F(10**100)
   if ratio>best:best=ratio;idx=j
 if idx is None:remaining.append([q,p,h]);continue
 records.append(dict(row=[q,p,h],direction=idx,ratio=str(best)))
print('parent points',len(allrows),'primitive',len(rows),'normals',len(pre),'excluded',len(records),'remaining',len(remaining),flush=True)
if records:print('minimum ratio',float(min(F(z['ratio']) for z in records)),flush=True)
if remaining:print('first remaining',remaining[0][0],flush=True)
json.dump(dict(T=T,Q=Q,records=records,remaining=remaining),open('clear1206c.json','w'))

assert len(records)==367 and not remaining and min(F(z['ratio']) for z in records)>4
print("PASS: 15 nesting inequalities; 367/367 strict signed separations; minimum ratio > 4")
