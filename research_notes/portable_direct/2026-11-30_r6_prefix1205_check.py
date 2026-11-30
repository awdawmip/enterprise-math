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
old=json.load(open('advance1203_wide.json'))
checks=[(10**125,10**6,6),(10**125,2*10**6,4),(10**125,5*10**6,0),(10**125,10**7,0),(10**125,10**8,0),(10**125,10**9,0),(10**125,10**10,0),(10**125,0,0),(10**126,10**8,367),(10**126,10**9,306),(10**126,0,298)]
res={}
for Q,T,count in checks:
 P,J=polygon(F(T)); prior=old[0] if T and T<=10**7 else old[-1];V,W=prior['V'],prior['W']
 assert all(dot(v,w)==int(i==j) for i,v in enumerate(V) for j,w in enumerate(zip(*W)))
 active=[(x,y,z) for x,y,z in J if any(x*p+y*q==z for p,q in P)] if len(P)>=3 else J
 rows,box=enum(P,active,V,W,Q,1);other,b2=enum(P,active,V,W,Q,2);assert rows==other and box==b2 and len(set(rows))==len(rows)
 cs=[]
 for x,y,z in J:
  c=(-z,x,y);d=lcm(*(F(t).denominator for t in c));cs.append(tuple(int(d*t) for t in c))
 assert all(0<z[0]<=Q and all(dot(c,z)<=0 for c in cs) for z in rows)
 prim=[z for z in rows if gcd(*z)==1];assert len(prim)==count;res[Q,T]=prim
 print('Q',len(str(Q))-1,'T',T,'points',len(rows),'primitive',len(prim),flush=True)
def sep(row,T,i):
 q,p,h=row;x,y,s,ca,cb=Jall[i];return (x*p+y*h-s*q)*T*T>q*(ca+cb*T)
for row,T in zip(res[10**125,10**6],[1448639,2071208,3022067,2860024,1003620,4248300]):
 assert sep(row,T,47) and not any(sep(row,T-1,i) for i in range(len(Jall)))
qstar=res[10**126,0][0][0];assert qstar==138015737595144694578667922079806173775756655760123941808405803922070580474423881972384753460712657313666224124776660744003709
below=[row for row in res[10**126,10**8] if row[0]<qstar];assert len(below)==1 and sep(below[0],108793094,47)
free=[6, 7, 8, 9, 10, 11, 13, 14, 17, 20, 23, 24]
nums=[[263642028596, 263642028596, 263642028596, 263642028596, 263642028596, 263642028596, -202680309233, 263642028596, 263642028596, -263642028596, 256721823090, -263642028596], [802086172804, 802086172804, 802086172804, 802086172804, 802086172804, 802086172804, -802086172804, -802086172804, -802086172804, 802086172804, -802086172804, 802086172804], [-827412294559, -827412294559, -827412294559, -827412294559, -827412294559, -827412294559, 827412294559, -827412294559, -827412294559, 827412294559, -827412294559, 827412294559], [914361530209, 914361530209, 914361530209, 914361530209, 914361530209, 914361530209, -914361530209, 914361530209, 914361530209, -914361530209, 914361530209, -914361530209], [641995626514, 641995626514, 641995626514, 641995626514, 641995626514, 641995626514, -641995626514, -641995626514, -641995626514, 641995626514, -641995626514, 641995626514], [627801685947, 627801685947, 627801685947, 627801685947, 627801685947, 627801685947, 548231200823, 627801685947, 627801685947, -627801685947, 627801685947, -627801685947], [374448895059, 374448895059, 374448895059, 374448895059, 374448895059, 374448895059, -374448895059, -374448895059, -274823238659, 374448895059, -374448895059, 374448895059], [-702256494042, -702256494042, -702256494042, -702256494042, -702256494042, -702256494042, 702256494042, 702256494042, 702256494042, -702256494042, 702256494042, -702256494042], [-313460033097, -313460033097, -313460033097, -313460033097, -313460033097, -313460033097, 313460033097, -313460033097, -173902480295, 313460033097, -313460033097, 313460033097], [-634611354657, -634611354657, -634611354657, -634611354657, -634611354657, -634611354657, 533970970640, -634611354657, -634611354657, 634611354657, -634611354657, 634611354657], [-957562668822, -957562668822, -957562668822, -957562668822, -957562668822, -957562668822, -158999587179, -957562668822, -957562668822, 957562668822, -957562668822, 957562668822], [-872486596607, -872486596607, -872486596607, -872486596607, -872486596607, -872486596607, 872486596607, 872486596607, 872486596607, -872486596607, 872486596607, -872486596607]]
piv=[i for i in range(27) if i not in free];I=inv([U[j] for j in piv]);slacks=[]
for (q,p,h),num in zip(res[10**126,0][:12],nums):
 v0=[aa*(F(p,q)-r)+bb*(F(h,q)-u)-mm for aa,bb,mm in zip(A,B,m)];z=[F(0)]*27
 for j,k in zip(free,num):z[j]=F(k,10**12)
 rhs=[v0[i]-sum(z[j]*U[j][i] for j in free) for i in range(15)]
 for j,n in zip(piv,I):z[j]=dot(n,rhs)
 assert all(sum(z[j]*U[j][i] for j in range(27))==v0[i] for i in range(15))
 slack=1-max(map(abs,z));assert slack>F(42,1000);slacks.append(slack)
print('PASS 11 complete enumerations; 7 signed thresholds; 12 exact permanent witnesses; min slack',float(min(slacks)))
