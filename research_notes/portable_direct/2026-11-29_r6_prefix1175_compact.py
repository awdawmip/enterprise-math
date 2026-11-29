"""PREFIX-1175 fixed-input rational verification; no LP, no new integral calculation."""
import json,sys
from fractions import Fraction as F
from pathlib import Path
from hashlib import sha256
sys.set_int_max_str_digits(0)
for p,h in [('grid1174.json','e30699d9666dcea3141018ec12fb0f4589360571f0fdb2f4155c8a3cb9608dc0'),('section1171.json','6a4b8e85a39baf6285a29a40bce03a3cb0e34c72dfdf76dc6b52213dfb47fa73'),('fixture1141.json','cb38649b5a98a767b9658c9792af8d21f66b1c2f9290d1e7160b6cc602b6481a')]:assert sha256(Path(p).read_bytes()).hexdigest()==h
D=json.load(open('grid1174.json'));G=D['G'];m,e,C=[D[k] for k in ('m','e','cols')];assert G==10**170
for i,t in [(3,2435),(6,42255),(9,-15244)]:assert abs(t)+2424<=e[i];m[i]+=t;e[i]=2424
F0=json.load(open('fixture1141.json'));r,u,aj,am,dj,K,H=[F(F0[k]) for k in ('r0','u','aj','am','dj','K','H')];assert K>=0 and H>=0
A=[-G*aj,-G*dj]+[0]*13;B=[0,G*am]+[0]*13
R=json.load(open('section1171.json'))['runs'][0];L=R['L'];assert (L,R['Q'],len(R['records']))==(10**156,10**102,12)
U=C+[[e[j] if j==k else 0 for j in range(15)] for k in range(15)];dot=lambda a,b:sum(x*y for x,y in zip(a,b))
def inv(cols,p):
 T=[[F(cols[h][i]) for h in p]+[F(int(i==j)) for j in range(15)] for i in range(15)]
 for k in range(15):
  h=next(h for h in range(k,15) if T[h][k]);T[h],T[k]=T[k],T[h];a=T[k][k];T[k]=[x/a for x in T[k]]
  for j in range(15):
   if j!=k:
    a=T[j][k];T[j]=[x-a*y for x,y in zip(T[j],T[k])]
 assert all(T[i][j]==int(i==j) for i in range(15) for j in range(15));return [row[15:] for row in T]
def v(i):
 q,p,h=R['records'][i];return [a*(F(p,q)-r)+b*(F(h,q)-u)-c for a,b,c in zip(A,B,m)]
p=[5,0,14,3,16,17,1,19,20,2,22,23,24,4,26];N=inv(U,p)
for i,j0 in [(0,1053),(5,1000),(8,1000)]:
 V=v(i);n=max(N,key=lambda n:abs(dot(n,V))/sum(abs(dot(n,c)) for c in U));n=[x*(1 if dot(n,V)>0 else -1) for x in n];s=sum(abs(dot(n,c)) for c in U);d=dot(n,V)-s;assert d>0 and (dot(n,A),dot(n,B))!=(0,0)
 a=K*max(0,-dot(n,A))/L**2;b=H*max(0,dot(n,B))/L
 t=F(j0,1000);assert d*t*t>b*t+a
 if j0>1000:t0=F(j0-1,1000);assert d*t0*t0<=b*t0+a
 print(i,'all-scale exclusion at',str(t),'ratio',float(dot(n,V)/(s+a/t**2+b/t)))
cols=U+[[-a*K/(2*L**2) for a in A],[b*H/(2*L) for b in B]];p=[5,0,14,3,16,17,1,19,20,2,22,23,28,4,26];N=inv(cols,p);free=[i for i in range(29) if i not in p];z=[F(0)]*29
for i,k in zip(free,[951511598054]*5+[-951511598054]*4+[951511598054]*2+[-951511598054,-456352843368,-951511598054],strict=True):z[i]=F(k,10**12)
V=[x-y-w for x,y,w in zip(v(0),*cols[-2:])];rem=[x-sum(z[j]*cols[j][i] for j in free) for i,x in enumerate(V)]
for j,n in zip(p,N):z[j]=dot(n,rem)
assert [dot(row,z) for row in zip(*cols)]==V and max(map(abs,z))<1
print('PASS signed feasible at L0, slack',float(1-max(map(abs,z))))
