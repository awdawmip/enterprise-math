"""Frozen auxiliary model: replay 6 feasible + 6 signed exclusions without LP."""
import json,sys
from fractions import Fraction as F
from hashlib import sha256
from pathlib import Path
sys.set_int_max_str_digits(0)
for name,h in [('grid1171.json','cbd2846c92b7867662206fcbaf47ac5566c5e54568815ee13147eb7bbc47de1d'),('section1171.json','6a4b8e85a39baf6285a29a40bce03a3cb0e34c72dfdf76dc6b52213dfb47fa73'),('fixture1141.json','cb38649b5a98a767b9658c9792af8d21f66b1c2f9290d1e7160b6cc602b6481a'),('grid1163.json','e084251204330e294736c8cd441da9d3c5510e06b0a54d92bcd855192ce57872')]:assert sha256(Path(name).read_bytes()).hexdigest()==h
D=json.load(open('grid1171.json'));G=D['G'];m,e,C=[D[k] for k in ('m','e','cols')];F0=json.load(open('fixture1141.json'));r,u,aj,am,dj,K,H=[F(F0[k]) for k in ('r0','u','aj','am','dj','K','H')];A=[-G*aj,-G*dj]+[0]*13;B=[0,G*am]+[0]*13
R=json.load(open('section1171.json'))['runs'][0]; L=R['L'];lines=R['records'];assert (L,R['Q'],len(lines))==(10**156,10**102,12)
rows={x['i']:x for x in json.load(open('grid1163.json'))['rows']};assert G==10**170
for i,suffix in [(5,677665867718798),(6,558264901001202),(8,569531311844456)]:
 old=int(rows[i]['raw']);raw=old*10**15+suffix;shift=G*(F(2*old+1,2*10**150)-F(2*raw+1,2*10**165));pay=G*(F(1,2*10**150)-F(1,2*10**165));assert shift.denominator==pay.denominator==1;assert abs(shift)<=pay<e[i];m[i]+=int(shift);e[i]-=int(pay)
U=C+[[e[j] if j==k else 0 for j in range(15)] for k in range(15)];dot=lambda a,b:sum(x*y for x,y in zip(a,b));p=[5,0,14,15,16,17,18,3,20,21,22,23,1,4,2];free=[i for i in range(27) if i not in p]
T=[[F(U[h][i]) for h in p]+[F(int(i==j)) for j in range(15)] for i in range(15)]
for k in range(15):
 h=next(h for h in range(k,15) if T[h][k]);T[h],T[k]=T[k],T[h];a=T[k][k];T[k]=[x/a for x in T[k]]
 for j in range(15):
  if j!=k:
   a=T[j][k];T[j]=[x-a*y for x,y in zip(T[j],T[k])]
assert all(T[i][j]==int(i==j) for i in range(15) for j in range(15));inv=[row[15:] for row in T]
witness={0:[915803213106,-915803213106,915803213106,-915803213106,915803213106,-915803213106,-915803213106,-915803213106,-915803213106,-915803213106,-396187787776,915803213106],1:[-814119846042,-814119846042,-814119846042,-814119846042,-814119846042,814119846042,-814119846042,-814119846042,-24304836984,814119846042,814119846042,-814119846042],4:[903504538836,-903504538836,903504538836,-903504538836,903504538836,-903504538836,-903504538836,-903504538836,-903504538836,407119801469,-376377925013,903504538836],5:[-845620613689,845620613689,-845620613689,-845620613689,-845620613689,845620613689,-845620613689,-845620613689,-705722342936,845620613689,845620613689,-845620613689],6:[-953268437060,-953268437060,-953268437060,-953268437060,-953268437060,953268437060,-953268437060,-953268437060,630970935592,-451382259853,953268437060,-953268437060],8:[712560256425,-712560256425,712560256425,-712560256425,712560256425,-712560256425,-712560256425,-712560256425,-712560256425,-712560256425,-55408602238,712560256425]}
norm={2:{5:-352819684,8:10**12,11:-145223686061},3:{8:464036111272,10:-10**12},7:{8:10**12},9:{8:10**12},10:{8:464036111272,10:-10**12},11:{5:-237563,8:10**12,11:-386366164979}}
assert sorted(list(witness)+list(norm))==list(range(12));sl=[];rat=[]
for i,(q,a,b) in enumerate(lines):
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
print('PASS 6 zero-scale fibers and 6 all-L signed exclusions; min slack',float(min(sl)),'min signed support ratio',float(min(rat)))
