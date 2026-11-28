import json
from fractions import Fraction as F
from itertools import combinations
import fiber1154 as f
import scale1160 as s
from check_extra_core import normal,dot
D=json.load(open('grid1168.json'));G=D['G'];m,e,C=[D[k] for k in ('m','e','cols')];f.m,f.e,f.C=m,e,C;f.A=[-G*f.aj,-G*f.dj]+[0]*13;f.B=[0,G*f.am]+[0]*13;f.U=C+[[e[i] if i==j else 0 for i in range(15)] for j in range(15)]
old=json.load(open('section1166.json'));P=[tuple(map(F,v)) for v in old['vertices']];V=old['runs'][-1]['V'];ns=[];J=s.edges(P)
def clip(P,a,b,z):
 out=[]
 for X,Y in zip(P,P[1:]+P[:1]):
  t=a*X[0]+b*X[1]-z;v=a*Y[0]+b*Y[1]-z
  if t<=0:out.append(X)
  if t*v<0:out.append(tuple(x+(y-x)*t/(t-v) for x,y in zip(X,Y)))
 return s.hull(out)
def apply(n):
 global P
 a,b,z=dot(n,f.A),dot(n,f.B),dot(n,m);S=sum(abs(dot(n,c)) for c in f.U)
 if any(abs(a*x+b*y-z)>S for x,y in P):
  P=clip(P,a,b,z+S);P=clip(P,-a,-b,S-z);assert len(P)>=3;ns.append(list(map(str,n)));J.extend([(a,b,z+S),(-a,-b,S-z)])
apply(list(map(int,json.load(open('certificate1168.json'))['normal'])))
_,_,inv,_,_=f.maxvol(f.U)
for n in inv:apply(n)
for I in combinations(range(2,15),5):
 I=(0,1)+I;n0=normal([[c[i] for i in I] for c in C[:6]])
 if not n0:continue
 n=[0]*15
 for i,x in zip(I,n0):n[i]=x
 apply(n)
print('section',len(P),'cuts',len(ns), 'widths',[float(max(x[i] for x in P)-min(x[i] for x in P)) for i in range(2)],flush=True)

pts=set()
for (a,b,c),(d,e0,g) in combinations(J,2):
 det=a*e0-b*d
 if not det:continue
 x,y=F(c*e0-b*g,det),F(a*g-c*d,det)
 if all(i*x+j*y<=k for i,j,k in J):pts.add((x,y))
assert set(P)==set(s.hull(pts))
print('independent section PASS',flush=True)
s.P=P;runs=[]
for L,Q in [(10**154,10**100),(10**156,10**101),(10**158,10**102),(10**160,3*10**102)]:
 res,V=s.search(L,Q,V)
 if res and res['independent_checked'] is not None:
  runs.append(res);print('exact min',res['records'][0] if res['records'] else None,flush=True)
 json.dump(dict(vertices=[[str(x),str(y)] for x,y in P],normals=ns,runs=runs),open('section1169.json','w'))
 if res is None or res['independent_checked'] is None:break
