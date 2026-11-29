"""Frozen auxiliary model: replay 3 feasible + 3 signed exclusions without LP; radial reconstruction checked separately."""
import json,sys
from fractions import Fraction as F
from hashlib import sha256
from pathlib import Path
sys.set_int_max_str_digits(0)
for name,h in [('grid1173.json','ac3de8a149704ed779b5d28c550da348c869c48fd1b4c149a42affeb5d8104ac'),('section1171.json','6a4b8e85a39baf6285a29a40bce03a3cb0e34c72dfdf76dc6b52213dfb47fa73'),('fixture1141.json','cb38649b5a98a767b9658c9792af8d21f66b1c2f9290d1e7160b6cc602b6481a')]:assert sha256(Path(name).read_bytes()).hexdigest()==h
D=json.load(open('grid1173.json'));G=D['G'];m,e,C=[D[k] for k in ('m','e','cols')];F0=json.load(open('fixture1141.json'));r,u,aj,am,dj,K,H=[F(F0[k]) for k in ('r0','u','aj','am','dj','K','H')];A=[-G*aj,-G*dj]+[0]*13;B=[0,G*am]+[0]*13
R=json.load(open('section1171.json'))['runs'][0]; L=R['L'];lines=R['records'];assert (L,R['Q'],len(lines))==(10**156,10**102,12)
assert G==10**170
for i,shift in [(2,8688834674974353013),(3,1610507365415),(4,1783786)]:
 assert abs(shift)+52419<=e[i];m[i]+=shift;e[i]=52419
U=C+[[e[j] if j==k else 0 for j in range(15)] for k in range(15)];dot=lambda a,b:sum(x*y for x,y in zip(a,b));p=[5,0,3,15,16,17,18,19,20,21,22,23,1,4,2];free=[i for i in range(27) if i not in p]
T=[[F(U[h][i]) for h in p]+[F(int(i==j)) for j in range(15)] for i in range(15)]
for k in range(15):
 h=next(h for h in range(k,15) if T[h][k]);T[h],T[k]=T[k],T[h];a=T[k][k];T[k]=[x/a for x in T[k]]
 for j in range(15):
  if j!=k:
   a=T[j][k];T[j]=[x-a*y for x,y in zip(T[j],T[k])]
assert all(T[i][j]==int(i==j) for i in range(15) for j in range(15));inv=[row[15:] for row in T]
witness={0:[915803213106,-915803213106,915803213106,-915803213106,915803213106,-915803213106,-915803213106,-915803213106,-914550333290,-915803213106,-396187787891,915803213106],5:[-845620613689,845620613689,-845620613689,-845620613689,-845620613689,845620613689,-845620613689,-845620613689,-768941303219,845620613689,845620613689,-845620613689],8:[825031510546,825031510546,-825031510546,825031510546,-825031510546,825031510546,-825031510546,-825031510546,825031510546,-380738359547,825031510546,-825031510546]}
norm={1:{7:10**12},4:{5:-1061970562,8:10**12,10:-527321911154},6:{7:10**12}}
assert sorted(list(witness)+list(norm))==[0,1,4,5,6,8];sl=[];rat=[]
for i in [0,1,4,5,6,8]:
 q,a,b=lines[i]
 v=[x*(F(a,q)-r)+y*(F(b,q)-u)-c for x,y,c in zip(A,B,m)]
 if i in witness:
  z=[F(0)]*27
  for j,t in zip(free,witness[i],strict=True):z[j]=F(t,10**12)
  w=[v[l]-sum(z[j]*U[j][l] for j in free) for l in range(15)]
  for j,n in zip(p,inv):z[j]=dot(n,w)
  assert [dot(row,z) for row in zip(*U)]==v;sl.append(1-max(map(abs,z)));assert sl[-1]>0
 else:
  n=[sum(t*inv[j][l] for j,t in norm[i].items()) for l in range(15)]
  if dot(n,v)<0:n=[-x for x in n]
  a,b=dot(n,A),dot(n,B);rhs=sum(abs(dot(n,c)) for c in U)+K*max(0,-a)/L**2+H*max(0,b)/L;assert dot(n,v)>rhs>0;rat.append(dot(n,v)/rhs)
print('PASS 3 zero-scale fibers and 3 all-L signed exclusions; min slack',float(min(sl)),'min signed support ratio',float(min(rat)))
