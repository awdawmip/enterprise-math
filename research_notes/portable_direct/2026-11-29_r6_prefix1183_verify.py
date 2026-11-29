"""Exact rational verification of PREFIX-1183 using frozen PREFIX-1182 bundle."""
from fractions import Fraction as F
from math import floor,ceil
from pathlib import Path
from hashlib import sha256
import json,sys
sys.set_int_max_str_digits(0)
for p,h in [('grid1180_tight.json','e46e915ca474f48e6dbb68c74acf16438a9b33df48ffda48e1ae2fbe8f3d04f0'),('search1181_3.json','a5928de5396c650f64c5fb89b4e5f881d93f8f101bc695107d9ed553aa727c9f')]:
 assert sha256(Path(p).read_bytes()).hexdigest()==h
D=json.load(open('grid1180_tight.json')); G=10**178; s=G//D['G']; J=M=10**175
m=[x*s for x in D['m']]; e=[x*s for x in D['e']]; C=[[x*s for x in c] for c in D['cols']]
pkt=json.load(open('anchor_compact.json')); cc=[F(int(x),10**120) for x in pkt['center']]; W=[[F(int(x),10**140) for x in row] for row in pkt['weighted_columns_rows']]; dr=[F(int(x),10**140) for x in pkt['rounding_radii']]
assert max(abs(cc[i])+sum(map(abs,W[i]))+dr[i] for i in range(6))<1
raw={(int(k),int(j)):int(v) for k,j,v in map(str.split,Path('moment1183.txt').read_text().splitlines())}; assert len(raw)==13
# The inherited certified row coefficients were rounded at J=10^175.
# refine1183.py checks Frobenius tail <10^-268 exactly; use this larger rational bound.
for rec in D['rows']:
 i,k,j=map(rec.__getitem__,('i','k','channel')); v=raw[k,j]; assert v//10**6==int(rec['raw']); row=list(map(F,rec['row']))
 center=sum(x*y for x,y in zip(row,cc))-F(2*v+1,2*M)
 cols=[sum(row[t]*W[t][l] for t in range(6)) for l in range(6)]+[row[t]*dr[t] for t in range(6)]
 err=(F(6**(j+1),j+1) if j else F(1))*F(24,25)**k+F(1,2*M)+F(1,10**268)+F(2405,J)
 m[i]=floor(center*G); e[i]=ceil(err*G)+13
 for col,x in zip(C,cols): col[i]=floor(x*G)
 assert abs(m[i]-D['m'][i]*s)+sum(abs(col[i]-oc[i]*s) for col,oc in zip(C,D['cols']))+e[i]<=D['e'][i]*s
E=json.load(open('grid1183.json')); assert (m,e,C)==(E['m'],E['e'],E['cols'])
print('regrid and nesting PASS',min(e[2:]),max(e[2:]))
D=json.load(open('fixture1141.json')); r,u,aj,am,dj,K,H=[F(D[k]) for k in ('r0','u','aj','am','dj','K','H')]
A=[-G*aj,-G*dj]+[0]*13; B=[0,G*am]+[0]*13; L=10**160
a=[-x*K/L**2 for x in A]; b=[x*H/L for x in B]
U=C+[[e[i] if i==j else 0 for i in range(15)] for j in range(15)]; S=U+[[x/2 for x in a],[x/2 for x in b]]
dot=lambda x,y:sum(a*b for a,b in zip(x,y))
piv=[5,0,3,15,16,4,1,19,20,28,22,23,2,25,26]
T=[[F(S[j][i]) for j in piv]+[F(int(i==j)) for j in range(15)] for i in range(15)]
for k in range(15):
 j=next(j for j in range(k,15) if T[j][k]); T[k],T[j]=T[j],T[k]; p=T[k][k]; T[k]=[x/p for x in T[k]]
 for j in range(15):
  if j!=k:
   p=T[j][k]; T[j]=[x-p*y for x,y in zip(T[j],T[k])]
N=[row[15:] for row in T]; assert all(dot(n,S[j])==int(i==k) for i,n in enumerate(N) for k,j in enumerate(piv))
E=json.load(open('search1181_3.json')); assert E['L']==L and E['Q']==3*10**104 and len(E['records'])==12
rat=[]
for i,(q,p,h) in enumerate(E['records']):
 v=[x*(F(p,q)-r)+y*(F(h,q)-u)-z-(aa+bb)/2 for x,y,z,aa,bb in zip(A,B,m,a,b)]
 rr,j=max((abs(dot(n,v))/sum(abs(dot(n,c)) for c in S),j) for j,n in enumerate(N)); assert rr>1
 assert dot(N[j],A) or dot(N[j],B)
 rat.append(rr); print(i,j,float(rr))
assert min(rat)>18
print('12 strict exclusions PASS; min ratio',float(min(rat)))
