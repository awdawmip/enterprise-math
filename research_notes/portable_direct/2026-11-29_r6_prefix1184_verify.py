"""Exact fixed-input verifier for PREFIX-1184 (Python standard library)."""
from fractions import Fraction as F
from itertools import combinations,product
from math import gcd,lcm,ceil,floor,prod
from pathlib import Path
from hashlib import sha256
import json,sys
sys.set_int_max_str_digits(0)
for p,h in [('grid1183.json','c687b505e1ce31d24e0bb4dcfe56effc84e9526be3a934d056acc40cbe4d1044'),('fixture1141.json','cb38649b5a98a767b9658c9792af8d21f66b1c2f9290d1e7160b6cc602b6481a'),('section1171.json','6a4b8e85a39baf6285a29a40bce03a3cb0e34c72dfdf76dc6b52213dfb47fa73')]:
 assert sha256(Path(p).read_bytes()).hexdigest()==h
D=json.load(open('grid1183.json'));G=D['G'];m,e,C=[D[k] for k in ('m','e','cols')];assert len(C)==12 and all(x>0 for x in e)
D=json.load(open('fixture1141.json'));r,u,aj,am,dj,K,H=[F(D[k]) for k in ('r0','u','aj','am','dj','K','H')];A=[-G*aj,-G*dj]+[0]*13;B=[0,G*am]+[0]*13
L=10**162;Q=3*10**106
a=[-x*K/L**2 for x in A];b=[x*H/L for x in B]
U=C+[[e[i] if i==j else 0 for i in range(15)] for j in range(15)]
S=U+[[x/2 for x in a],[x/2 for x in b]]
def dot(x,y):return sum(a*b for a,b in zip(x,y))
def inv(cols):
 d=len(cols);T=[[F(cols[j][i]) for j in range(d)]+[F(int(i==j)) for i in range(d)] for i in range(d)]
 for k in range(d):
  j=next(j for j in range(k,d) if T[j][k]);T[k],T[j]=T[j],T[k];p=T[k][k];T[k]=[x/p for x in T[k]]
  for j in range(d):
   if j!=k:
    p=T[j][k];T[j]=[x-p*y for x,y in zip(T[j],T[k])]
 assert all(T[i][j]==int(i==j) for i in range(d) for j in range(d));return [row[d:] for row in T]
def primitive(x):
 d=lcm(*(F(v).denominator for v in x));z=[int(v*d) for v in x];g=gcd(*z)
 if not g:return None
 z=[v//g for v in z];return tuple(z if next(v for v in z if v)>0 else [-v for v in z])
N=inv([c[:12] for c in C]);P=[]
for k in range(12,15):
 n=[-sum(C[j][k]*N[j][i] for j in range(12)) for i in range(12)]+[F(int(k==j)) for j in range(12,15)];P.append(primitive(n))
assert all(dot(n,c)==0 for n in P for c in C)
V=list(zip(*P));
def cross(x,y):return (x[1]*y[2]-x[2]*y[1],x[2]*y[0]-x[0]*y[2],x[0]*y[1]-x[1]*y[0])
NORM=sorted(set(n for j,k in combinations(range(15),2) if (n:=primitive(cross(V[j],V[k]))) is not None))
full=[primitive([sum(n[j]*P[j][k] for j in range(3)) for k in range(15)]) for n in NORM];assert all(dot(n,c)==0 for n in full for c in C)
assert len(full)==91
piv=[5,0,3,15,16,4,1,19,20,28,22,23,2,25,26]; N=inv([S[j] for j in piv]);assert all(dot(n,S[j])==int(i==k) for i,n in enumerate(N) for k,j in enumerate(piv))
J=[]
for n in full+N:
 for sg in (1,-1):
  h=[sg*x for x in n];x,y=dot(h,A),dot(h,B)
  if not (x or y):continue
  z=x*r+y*u+dot(h,m)+sum(abs(dot(h,c)) for c in U)+max(0,dot(h,a))+max(0,dot(h,b));J.append((x,y,z))
E=json.load(open('search1184.json'));V,W=E['V'],E['W'];P=[tuple(map(F,p)) for p in E['vertices']]
assert E['L']==L and E['Q']==Q and len(P)==8 and all(dot(v,w)==int(i==j) for i,v in enumerate(V) for j,w in enumerate(zip(*W)))
assert all(x*p+y*q<=z for x,y,z in J for p,q in P)
def bounds(V):
 box=[]
 for c,x,y in V:
  ds=[]
  for sg in (-1,1):
   p,q=max(P,key=lambda v:sg*(x*v[0]+y*v[1]));X,Y=sg*x,sg*y
   active=[(i,j,k) for i,j,k in J if i*p+j*q==k]
   ok=False
   for (i,j,k),(v,w,z) in combinations(active,2):
    det=i*w-j*v
    if not det:continue
    s,t=F(X*w-Y*v,det),F(i*Y-j*X,det)
    if s>=0 and t>=0:
     assert s*i+t*v==X and s*j+t*w==Y and s*k+t*z==X*p+Y*q;ok=True;break
   assert ok
   ds.append(sg*c+X*p+Y*q)
  box.append((ceil(Q*min(0,-ds[0])),floor(Q*max(0,ds[1]))))
 return box
box=bounds(V);assert box==list(map(tuple,E['box']))==[(-158,0),(0,80),(-63,87)]
old=bounds(json.load(open('section1171.json'))['runs'][1]['V']);print('dual certificates PASS; new box',box,'old box',old,'volumes',prod(y-x+1 for x,y in box),prod(y-x+1 for x,y in old))
cs=[]
for x,y,z in J:
 c=(-z,x,y);d=lcm(*(F(t).denominator for t in c));cs.append((tuple(int(d*dot(c,w)) for w in zip(*W)),0))
cs.extend([(tuple(-x for x in W[0]),-1),(tuple(W[0]),Q)])
rows=[];count=0
for x,z in product(range(box[0][0],box[0][1]+1),range(box[2][0],box[2][1]+1)):
 lo,hi=box[1]
 for (i,j,k),rhs in cs:
  d=rhs-i*x-k*z
  if j>0:hi=min(hi,d//j)
  elif j<0:lo=max(lo,ceil(F(d,j)))
  elif d<0:lo=hi+1
  if lo>hi:break
 for y in range(lo,hi+1):
  v=(x,y,z);line=[dot(w,v) for w in W];assert all(dot(c,v)<=d for c,d in cs);count+=1
  if gcd(*line)==1:rows.append(line)
assert count==47 and sorted(rows)==E['records'] and len(rows)==38
print('coverage PASS: 47 integer points; 38 primitive; qmin',min(rows)[0])
classes=[]; threshold=[]
for signed,path,expected in [(True,'classify1184.json',(29,9)),(False,'classify1184_zero.json',(15,23))]:
 C0=S if signed else U;counts=[0,0]; recs=json.load(open(path))['records'];assert [list(map(int,v['line'])) for v in recs]==E['records']; this=[]
 for i,rec in enumerate(recs):
  q,p,h=map(int,rec['line']);v=[x*(F(p,q)-r)+y*(F(h,q)-u)-z for x,y,z in zip(A,B,m)]
  if signed:v=[x-y/2-z/2 for x,y,z in zip(v,a,b)]
  if rec['kind']=='feasible':
   z=list(map(F,rec['z']));assert len(z)==len(C0) and max(map(abs,z))<1
   assert all(dot(z,row)==t for row,t in zip(zip(*C0),v));counts[0]+=1;this.append(True)
  else:
   assert rec['kind']=='excluded';n=list(map(F,rec['normal']));assert dot(n,A) or dot(n,B)
   assert abs(dot(n,v))>sum(abs(dot(n,c)) for c in C0);counts[1]+=1;this.append(False)
   if not signed and classes[0][i]:
    if dot(n,v)<0:n=[-x for x in n]
    d=dot(n,v)-sum(abs(dot(n,c)) for c in U);aa=max(0,dot(n,a));bb=max(0,dot(n,b));assert d>0
    # exact integer sufficient threshold; double then bisect, no numerical root
    T=1
    while d*T*T<=bb*T+aa:T*=2
    low=1
    while low<T:
     mid=(low+T)//2
     if d*mid*mid>bb*mid+aa:T=mid
     else:low=mid+1
    assert d*T*T>bb*T+aa
    threshold.append((i,T))
 assert tuple(counts)==expected;classes.append(this);print('signed' if signed else 'zero','fiber certificate PASS',counts)
assert all(not z or s for s,z in zip(*classes));assert len(threshold)==14
print('finite thresholds (integer sufficient)',threshold,'uniform T',max(t for i,t in threshold));print('permanent', [i for i,b in enumerate(classes[1]) if b])
