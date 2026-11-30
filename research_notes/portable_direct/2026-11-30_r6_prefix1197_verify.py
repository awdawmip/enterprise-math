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
D=json.load(open('fixture1141.json'));r,u,aj,am,dj,K,H=[F(D[k]) for k in ('r0','u','aj','am','dj','K','H')];L,Q=10**180,10**119
A=[-G*aj,-G*dj]+[0]*13;B=[0,G*am]+[0]*13;U=C+[[e[i] if i==j else 0 for i in range(15)] for j in range(15)];a=[-x*K/L**2 for x in A];b=[x*H/L for x in B]
Z=inv([U[j] for j in [5,0,3,15,16,4,1,19,20,21,22,23,2,25,26]])
def forms(ns):
 out=[]
 for n0 in ns:
  for sg in (1,-1):
   n=[sg*x for x in n0];x,y=dot(n,A),dot(n,B);s=x*r+y*u+dot(n,m)+sum(abs(dot(n,c)) for c in U);ca=max(0,dot(n,a));cb=max(0,dot(n,b));out.append((x,y,s,ca,cb))
 return out
N=inv([c[:12] for c in C]);P=[]
for k in range(12,15):P.append(primitive([-sum(C[j][k]*N[j][i] for j in range(12)) for i in range(12)]+[F(int(k==j)) for j in range(12,15)]))
assert all(dot(n,c)==0 for n in P for c in C)
def cross(x,y):return (x[1]*y[2]-x[2]*y[1],x[2]*y[0]-x[0]*y[2],x[0]*y[1]-x[1]*y[0])
V0=list(zip(*P));ns=sorted(set(n for j,k in combinations(range(15),2) if (n:=primitive(cross(V0[j],V0[k]))) is not None));full=[primitive([sum(n[j]*P[j][k] for j in range(3)) for k in range(15)]) for n in ns];assert len(full)==91 and all(dot(n,c)==0 for n in full for c in C)
Z2=inv([U[j] for j in [12,13,3,15,16,4,5,2,19,21,1,22,0,25,26]])
V=[[-3677985463108666664322533610030843942507960682010145565126993,4770308945917614486936933602421638958157882162647173963739329,-994518949017748096384920682163212246344512403811087003978258],[1398624393711938118161299436656860026719437256139863869093936,-1801043755993985491273631051966602604423847002802543889981113,375382696883528500735234934585696072667541441871456982248219],[-1508293223921489593201840895240282067463244592245427029088407,1938460051810071990552660735651426751299346879487716740956147,-403993879940335858090371129875881840627141937283872349024139]]
W=inv(list(zip(*V)));assert all(x.denominator==1 for row in W for x in row);W=[list(map(int,row)) for row in W];assert all(dot(v,w)==int(i==j) for i,v in enumerate(V) for j,w in enumerate(zip(*W)))
Jall=forms(Z+Z2+full)
def polygon(t):
 J=[(x,y,s+ca/t**2+cb/t) for x,y,s,ca,cb in Jall] if t else [(x,y,s) for x,y,s,ca,cb in Jall]
 i,j=next((i,j) for i,j in combinations(range(0,len(J),2),2) if J[i][0]*J[j][1]!=J[i][1]*J[j][0]);x,y,z=J[i];v,w,h=J[j];det=x*w-y*v
 P=[((a*w-y*b)/det,(x*b-a*v)/det) for a,b in [(z,h),(-J[i+1][2],h),(-J[i+1][2],-J[j+1][2]),(z,-J[j+1][2])]]
 for x,y,z in J:
  if not P: break
  Pnew=[]
  for a,b in zip(P,P[1:]+P[:1]):
   da=z-x*a[0]-y*a[1];db=z-x*b[0]-y*b[1]
   if da>=0:Pnew.append(a)
   if da*db<0:Pnew.append(tuple((da*v-db*u)/(da-db) for u,v in zip(a,b)))
  P=list(dict.fromkeys(Pnew))
 assert all(x*p+y*q<=z for p,q in P for x,y,z in J)
 return P,J

def enum(P,J,axis):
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
   v=[0]*3;v[i],v[j],v[axis]=x,y,z;out.append(tuple(dot(w,v) for w in W))
 return sorted(out),box
if __name__=='__main__':
 results=[]
 for t in map(F,sys.argv[1:] or ['1','10','100','0']):
  P,J=polygon(t);active=[(x,y,z) for x,y,z in J if any(x*p+y*q==z for p,q in P)] if len(P)>=3 else J
  rows,box=enum(P,active,1);other,b2=enum(P,J,2);assert rows==other and box==b2
  prim=[v for v in rows if gcd(*v)==1]
  print('t',t,'vertices',len(P),'active',len(active),'box',box,'points',len(rows),'primitive',len(prim),'min',prim[0][0] if prim else None,flush=True)
  results.append(dict(t=str(t),vertices=len(P),active=len(active),box=box,points=len(rows),primitive=len(prim),rows=prim))
  json.dump(results,open('verified1197.json','w'))
