"""PREFIX-1196 exact verifier; Python standard library, frozen grid1195 and fixture1141."""
from fractions import Fraction as F
from itertools import combinations,product
from math import gcd,lcm,ceil,floor
from pathlib import Path
from hashlib import sha256
import json,sys
sys.set_int_max_str_digits(0)
for p,h in [('grid1195.json','a3cf0050c5fc9bd582cde44d46ea9b0214742ce2d26e60493f7ba9653badac9e'),('fixture1141.json','cb38649b5a98a767b9658c9792af8d21f66b1c2f9290d1e7160b6cc602b6481a')]:assert sha256(Path(p).read_bytes()).hexdigest()==h
def dot(x,y):return sum(a*b for a,b in zip(x,y))
def inv(cols):
 d=len(cols);M=[[F(cols[j][i]) for j in range(d)]+[F(i==j) for j in range(d)] for i in range(d)]
 for k in range(d):
  j=next(j for j in range(k,d) if M[j][k]);M[k],M[j]=M[j],M[k];p=M[k][k];M[k]=[x/p for x in M[k]]
  for j in range(d):
   if j!=k:
    p=M[j][k];M[j]=[x-p*y for x,y in zip(M[j],M[k])]
 assert all(M[i][j]==int(i==j) for i in range(d) for j in range(d));return [row[d:] for row in M]
def primitive(x):
 d=lcm(*(F(v).denominator for v in x));z=[int(v*d) for v in x];g=gcd(*z)
 if not g:return None
 z=[v//g for v in z];return tuple(z if next(v for v in z if v)>0 else [-v for v in z])
D=json.load(open('grid1195.json'));G=D['G'];m,e,C=[D[k] for k in ('m','e','cols')];assert len(C)==12 and len(m)==len(e)==15 and all(x>0 for x in e)
D=json.load(open('fixture1141.json'));r,u,aj,am,dj,K,H=[F(D[k]) for k in ('r0','u','aj','am','dj','K','H')];L,Q=10**180,10**118
A=[-G*aj,-G*dj]+[0]*13;B=[0,G*am]+[0]*13;U=C+[[e[i] if i==j else 0 for i in range(15)] for j in range(15)];a=[-x*K/L**2 for x in A];b=[x*H/L for x in B]
Z=inv([U[j] for j in [5,0,3,15,16,4,1,19,20,21,22,23,2,25,26]])
def forms(ns):
 out=[]
 for n0 in ns:
  for sg in (1,-1):
   n=[sg*x for x in n0];x,y=dot(n,A),dot(n,B);s=x*r+y*u+dot(n,m)+sum(abs(dot(n,c)) for c in U);ca=max(0,dot(n,a));cb=max(0,dot(n,b));out.append((x,y,s,ca,cb))
 return out
J=[(x,y,s+ca+cb) for x,y,s,ca,cb in forms(Z)]
assert any(x*w-y*v for (x,y,z),(v,w,h) in combinations(J,2))
P=set()
for (x,y,z),(v,w,h) in combinations(J,2):
 d=x*w-y*v
 if d:
  p,q=(z*w-y*h)/d,(x*h-z*v)/d
  if all(a*p+b*q<=c for a,b,c in J):P.add((p,q))
assert len(P)==16
V=[[-3677985463108666664322533610030843942507960682010145565126993,4770308945917614486936933602421638958157882162647173963739329,-994518949017748096384920682163212246344512403811087003978258],[1398624393711938118161299436656860026719437256139863869093936,-1801043755993985491273631051966602604423847002802543889981113,375382696883528500735234934585696072667541441871456982248219],[-1508293223921489593201840895240282067463244592245427029088407,1938460051810071990552660735651426751299346879487716740956147,-403993879940335858090371129875881840627141937283872349024139]]
W=inv(list(zip(*V)));assert all(x.denominator==1 for row in W for x in row);W=[list(map(int,row)) for row in W];assert all(dot(v,w)==int(i==j) for i,v in enumerate(V) for j,w in enumerate(zip(*W)))
box=[]
for c,x,y in V:
 vals=[c+x*p+y*q for p,q in P];box.append((ceil(Q*min(0,*vals)),floor(Q*max(0,*vals))))
assert box==[(-8,2),(0,12),(0,11)]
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
rows=enum(1);assert rows==enum(2) and len(rows)==298;rows=[v for v in rows if gcd(*v)==1];assert len(rows)==246
N=inv([c[:12] for c in C]);P=[]
for k in range(12,15):P.append(primitive([-sum(C[j][k]*N[j][i] for j in range(12)) for i in range(12)]+[F(int(k==j)) for j in range(12,15)]))
assert all(dot(n,c)==0 for n in P for c in C)
def cross(x,y):return (x[1]*y[2]-x[2]*y[1],x[2]*y[0]-x[0]*y[2],x[0]*y[1]-x[1]*y[0])
V0=list(zip(*P));ns=sorted(set(n for j,k in combinations(range(15),2) if (n:=primitive(cross(V0[j],V0[k]))) is not None));full=[primitive([sum(n[j]*P[j][k] for j in range(3)) for k in range(15)]) for n in ns];assert len(full)==91 and all(dot(n,c)==0 for n in full for c in C)
Z2=inv([U[j] for j in [12,13,3,15,16,4,5,2,19,21,1,22,0,25,26]])
def integers(ns):
 out=[]
 for f in forms(ns):
  d=lcm(*(F(t).denominator for t in f));out.append(tuple(int(d*t) for t in f))
 return out
F1=integers(Z+full);F2=integers(Z2);T=10**8
thresholds=[];first=0;at1=0;cert=[]
for q,p,h in rows:
 best=None;wit=None
 for j,(x,y,s,ca,cb) in enumerate(F1+F2):
  d=x*p+y*h-s*q
  if d<=0:continue
  def ok(k):return d*k*k>q*(cb*k*T+ca*T*T)
  lo=hi=T
  while not ok(hi):hi*=2
  while lo<hi:
   mid=(lo+hi)//2
   if ok(mid):hi=mid
   else:lo=mid+1
  assert ok(lo)
  if best is None or lo<best:best,wit=lo,j
  if best==T:break
  if j==len(F1)-1:pass
 assert best is not None
 thresholds.append(best);cert.append([best,wit])
assert max(thresholds)<=147385868 and sum(t==T for t in thresholds)>=245
print('PASS: 16 vertices, 298 points, 246 primitive; 91 quotient normals and two inverse bases; max threshold',max(thresholds),'at1',sum(t==T for t in thresholds))
json.dump(dict(L=L,Q=Q,rows=rows,box=box,thresholds=thresholds,cert=cert),open('verified1196.json','w'))
