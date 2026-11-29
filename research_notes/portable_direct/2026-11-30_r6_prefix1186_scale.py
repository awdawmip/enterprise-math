"""Exact rational sufficient scale endpoints from verified zero-scale certificates."""
import json
from fractions import Fraction as F
from pathlib import Path
from hashlib import sha256
D=json.load(open('grid1185.json'));G=D['G'];m,e,C=[D[k] for k in ('m','e','cols')]
D=json.load(open('fixture1141.json'));r,u,aj,am,dj,K,H=[F(D[k]) for k in ('r0','u','aj','am','dj','K','H')]
A=[-G*aj,-G*dj]+[0]*13;B=[0,G*am]+[0]*13;L=10**164
a=[-x*K/L**2 for x in A];b=[x*H/L for x in B];U=C+[[e[i] if i==j else 0 for i in range(15)] for j in range(15)]
dot=lambda x,y:sum(a*b for a,b in zip(x,y))
Z=json.load(open('classify1186_zero.json'))['records'];S=json.load(open('classify1186.json'))['records'];E=json.load(open('search1186.json'))
assert len(S)==len(Z)==len(E['records'])==25 and E['L']==L and E['Q']==3*10**108
BND=[]
for i,(rec,s,line) in enumerate(zip(Z,S,E['records'])):
 assert list(map(int,rec['line']))==list(map(int,s['line']))==line
 q,p,h=line;v=[x*(F(p,q)-r)+y*(F(h,q)-u)-z for x,y,z in zip(A,B,m)]
 assert rec['kind']=='excluded';n=list(map(F,rec['normal']));n=[-x for x in n] if dot(n,v)<0 else n
 d=dot(n,v)-sum(abs(dot(n,c)) for c in U);aa=max(0,dot(n,a));bb=max(0,dot(n,b));assert d>0
 if s['kind']=='excluded':
  n1=list(map(F,s['normal']));vc=[x-y/2-z/2 for x,y,z in zip(v,a,b)];assert abs(dot(n1,vc))>sum(abs(dot(n1,c)) for c in U)+abs(dot(n1,a))/2+abs(dot(n1,b))/2
  continue
 assert s['kind']=='feasible'
 den=10**8;lo=den;hi=13*den
 while lo<hi:
  k=(lo+hi)//2
  if d*k*k>bb*k*den+aa*den**2:hi=k
  else:lo=k+1
 assert d*lo*lo>bb*lo*den+aa*den**2 and d*(lo-1)**2<=bb*(lo-1)*den+aa*den**2
 BND.append((i,lo));print(i,lo/den)
assert len(BND)==19 and max(BND,key=lambda x:x[1])==(24,1246182941)
steps=[]
for t in sorted({den}|{k for i,k in BND}):
 rem=[i for i,k in BND if k>t];q=E['records'][rem[0]][0] if rem else None
 if not steps or steps[-1]['q']!=q:steps.append(dict(t_num=t,q=q,index=rem[0] if rem else None))
print('envelope',steps)
json.dump(dict(den=den,bounds=BND,steps=steps),open('scale1186.json','w'))
