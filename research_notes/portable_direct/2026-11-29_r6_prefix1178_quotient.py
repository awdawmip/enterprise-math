"""Exact quotient of independent residual box by the shared column span."""
from fractions import Fraction as F
from math import gcd,lcm
from itertools import combinations
from hashlib import sha256
from pathlib import Path
import json,sys
sys.set_int_max_str_digits(0)
for p,h in [('grid1175.json','29f3d0415ec9b87b520c203636325baba8cba5453060a450028d60e82cce9874'),('section1171.json','6a4b8e85a39baf6285a29a40bce03a3cb0e34c72dfdf76dc6b52213dfb47fa73'),('fixture1141.json','cb38649b5a98a767b9658c9792af8d21f66b1c2f9290d1e7160b6cc602b6481a')]:assert sha256(Path(p).read_bytes()).hexdigest()==h
D=json.load(open('grid1175.json'));G=D['G'];m,e,C=[D[k] for k in ('m','e','cols')];assert len(C)==12 and all(x>0 for x in e)
D=json.load(open('fixture1141.json'));r,u,aj,am,dj,K,H=[F(D[k]) for k in ('r0','u','aj','am','dj','K','H')];A=[-G*aj,-G*dj]+[0]*13;B=[0,G*am]+[0]*13
R=json.load(open('section1171.json'))['runs'][1];L=R['L'];records=R['records'];assert (L,R['Q'],len(records))==(10**158,10**103,7768)
a=[-x*K/L**2 for x in A];b=[x*H/L for x in B]
def dot(x,y):return sum(a*b for a,b in zip(x,y))
def inv(cols):
 d=len(cols);T=[[F(cols[j][i]) for j in range(d)]+[F(int(i==j)) for j in range(d)] for i in range(d)]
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
# Convert each facet into three linear rational forms divided by its positive support.
forms=[]
for n in full:
 s=sum(abs(x)*y for x,y in zip(n,e));assert s>0
 x,y=dot(n,A),dot(n,B);z=x*r+y*u+dot(n,m);aa,bb=dot(n,a),dot(n,b)
 forms.append((x/s,y/s,z/s,F(max(0,aa)+max(0,bb))/s,F(max(0,-aa)+max(0,-bb))/s))
permanent=sorted(map(int,json.load(open('zero1177.json'))['feasible']));assert len(permanent)==385
# All rational ratios exact. Positive/negative direction treated separately at finite scale.
results=[]
for i in sorted(permanent+[1328,6530,1975]):
 q,p,h=records[i];X,Y=F(p,q),F(h,q); vals=[x*X+y*Y-z for x,y,z,_,_ in forms]
 k=max(range(len(vals)),key=lambda k:abs(vals[k]));mu=abs(vals[k]);w=max((sg*val-forms[j][3 if sg==1 else 4],j,sg) for j,val in enumerate(vals) for sg in (1,-1));nu=max(F(0),w[0]);assert 0<=nu<=mu and (i not in permanent or mu<=1),(i,float(mu),float(nu))
 results.append((i,mu,k,1 if vals[k]>=0 else -1,nu,w[1],w[2]))
print('rank shared 12, quotient rank 3, distinct facet normals',len(full))
for tag,k in [('zero-scale',1),('finite-scale lower',4)]:
 print(tag,'min',float(min(t[k] for t in results)),'max',float(max(t[k] for t in results)))
 for f in [F(1,2),F(1,4),F(1,10),F(1,100),F(0)]:print('shrink',str(f),'excluded',sum(t[k]>f for t in results))
 print('first candidate',float(results[0][k]))
json.dump({'permanent':permanent,'facets':len(full),'results':[[i,str(mu),j,sg,str(nu),k,t] for i,mu,j,sg,nu,k,t in results]},open('quotient1178.json','w'))
