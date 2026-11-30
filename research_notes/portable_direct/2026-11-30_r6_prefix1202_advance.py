"""Exact external auxiliary support enumeration, inheriting PREFIX-1201 frozen inputs.
LLL proposes a unimodular chart; all coverage arithmetic is exact and does not rely on LLL quality.
"""
from fractions import Fraction as F
from itertools import combinations,product
from math import gcd,lcm,ceil,floor
from pathlib import Path
from hashlib import sha256
from sympy import Matrix
import json,sys
sys.set_int_max_str_digits(0)
import verify1197 as v
assert sha256(Path('grid1201.json').read_bytes()).hexdigest()=='3a0d7ab8dbc1960cc57b26edc87ebfccc9ab5c4537a04654c5e59a8d33526b71'
assert sha256(Path('clear1201.json').read_bytes()).hexdigest()=='6115783228ec902815df32938dce02165059dadc5806ff9dd2f3edd51320dcc4'
D=json.load(open('grid1201.json'));G=D['G'];m,e,C=[D[k] for k in ('m','e','cols')]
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
prior=[z['normal'] for z in json.load(open('clear1201.json'))]
ns=sorted(set(primitive(n) for n in Z+Z2+full+prior)); assert None not in ns
Jall=[]
for n0 in ns:
 for sg in (1,-1):
  n=[sg*x for x in n0];x,y=dot(n,A),dot(n,B);s=x*r+y*u+dot(n,m)+sum(abs(dot(n,c)) for c in U);ca=max(0,dot(n,a));cb=max(0,dot(n,b));Jall.append((x,y,s,ca,cb))
print('signed directions',len(Jall),flush=True)
def polygon(T):
 J=[(x,y,s+ca/T**2+cb/T) for x,y,s,ca,cb in Jall]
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

def chart(J):
 strips=[]
 for i in range(0,len(J),2):
  x,y,z=J[i];_,_,zneg=J[i+1];width=z+zneg
  if width>0 and (x or y):strips.append((x/width,y/width,(z-zneg)/(2*width)))
 s1,s2=max(combinations(strips,2),key=lambda v:abs(v[0][0]*v[1][1]-v[0][1]*v[1][0]));assert s1[0]*s2[1]!=s2[0]*s1[1]
 D0=10**420
 Lat=Matrix([[D0,round(-s1[2]*D0),round(-s2[2]*D0)],[0,round(s1[0]*D0),round(s2[0]*D0)],[0,round(s1[1]*D0),round(s2[1]*D0)]])
 B0,T0=Lat.lll_transform();assert T0*Lat==B0 and abs(T0.det())==1
 V=[list(map(int,row)) for row in T0.T.inv().tolist()];W=inv(list(zip(*V)));assert all(x.denominator==1 for row in W for x in row);W=[list(map(int,row)) for row in W]
 assert all(dot(v,w)==int(i==j) for i,v in enumerate(V) for j,w in enumerate(zip(*W)))
 return V,W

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
if __name__=='__main__':
 results=[]
 for T in map(F,sys.argv[1:] or ['1','2','10']):
  P,J=polygon(T);V,W=chart(J);active=[(x,y,z) for x,y,z in J if any(x*p+y*q==z for p,q in P)] if len(P)>=3 else J
  Q=int(__import__("os").environ.get("Q",10**122))
  rows,box=enum(P,active,V,W,Q,1);other,b2=enum(P,J,V,W,Q,2);assert rows==other and box==b2 and len(set(rows))==len(rows)
  prim=[z for z in rows if gcd(*z)==1];assert all(0<z[0]<=Q for z in rows)
  print('T',T,'vertices',len(P),'active',len(active),'box',box,'points',len(rows),'primitive',len(prim),'min',prim[0][0] if prim else None,flush=True)
  results.append(dict(T=str(T),L=L,Q=Q,V=V,W=W,vertices=len(P),active=len(active),box=box,points=len(rows),primitive=len(prim),rows=prim))
  json.dump(results,open('advance1202.json','w'))
