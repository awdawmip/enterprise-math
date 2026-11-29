"""Exact independent replay of endpoint/corner certificates; no LP calls."""
import json,sys
from fractions import Fraction as F
from itertools import product
from collections import Counter
from pathlib import Path
from hashlib import sha256
sys.set_int_max_str_digits(0)
assert sha256(Path('grid1171.json').read_bytes()).hexdigest()=='cbd2846c92b7867662206fcbaf47ac5566c5e54568815ee13147eb7bbc47de1d'
assert sha256(Path('section1171.json').read_bytes()).hexdigest()=='6a4b8e85a39baf6285a29a40bce03a3cb0e34c72dfdf76dc6b52213dfb47fa73'
D=json.load(open('grid1171.json'));G=D['G'];m,e,C=[D[k] for k in ('m','e','cols')];D0=json.load(open('fixture1141.json'));r,u,aj,am,dj=[F(D0[k]) for k in ('r0','u','aj','am','dj')];A=[-G*aj,-G*dj]+[0]*13;B=[0,G*am]+[0]*13
U=C+[[e[i] if i==j else 0 for i in range(15)] for j in range(15)];dot=lambda a,b:sum(x*y for x,y in zip(a,b));R=json.load(open('section1171.json'))['runs'][0];lines=R['records'];assert len(lines)==12 and (R['L'],R['Q'])==(10**156,10**102)
vs=[[a*(F(p,q)-r)+b*(F(h,q)-u)-c for a,b,c in zip(A,B,m)] for q,p,h in lines]
cache={}
def inverse(p):
 key=tuple(p)
 if key not in cache:
  T=[[F(U[h][i]) for h in p]+[F(int(i==j)) for j in range(15)] for i in range(15)]
  for k in range(15):
   h=next(h for h in range(k,15) if T[h][k]);T[h],T[k]=T[k],T[h];v=T[k][k];T[k]=[x/v for x in T[k]]
   for j in range(15):
    if j!=k:
     v=T[j][k];T[j]=[a-v*b for a,b in zip(T[j],T[k])]
  assert all(T[i][j]==int(i==j) for i in range(15) for j in range(15));cache[key]=[row[15:] for row in T]
 return cache[key]
results=[]
for group in json.load(open('diagnostic1172.json'))+json.load(open('corners1172.json')):
 rows=group.get('rows',[group.get('row')]);J=[12+i for i in rows];signs=list(product((-1,1),repeat=len(J)));records=group['records'];assert len(records)==len(vs)*len(signs);counts=Counter();sl=[];blind=0;allcorners=0
 for i,v in enumerate(vs):
  local=[]
  for s,rec in zip(signs,records[i*len(signs):(i+1)*len(signs)],strict=True):
   w=[a-sum(b*U[j][l] for j,b in zip(J,s)) for l,a in enumerate(v)];kind=rec['kind'];counts[kind]+=1;local.append(kind)
   if kind=='feasible':
    p,free=rec['piv'],rec['free'];assert sorted(p+free+J)==list(range(27)) and len(p)==15;z=[F(0)]*27
    for j,b in zip(J,s):z[j]=F(b)
    for j,b in zip(free,rec['values'],strict=True):z[j]=F(b)
    w2=[a-sum(z[j]*U[j][l] for j in free) for l,a in enumerate(w)]
    for j,n in zip(p,inverse(p),strict=True):z[j]=dot(n,w2)
    assert all(dot(row,z)==b for row,b in zip(zip(*U),v));slack=1-max(abs(z[j]) for j in range(27) if j not in J);assert slack>=0;sl.append(slack)
   elif kind=='excluded':
    n=list(map(int,rec['normal']));assert len(n)==15 and abs(dot(n,w))>sum(abs(dot(n,c)) for j,c in enumerate(U) if j not in J);blind+=dot(n,A)==dot(n,B)==0
   else:raise ValueError(kind)
  allcorners+=all(k=='feasible' for k in local)
 row=dict(rows=rows,counts=dict(counts),allcorners=allcorners,parameter_blind_exclusions=blind,min_unfixed_slack=float(min(sl)) if sl else None);results.append(row);print(row,flush=True)
assert results[-1]['allcorners']==12 and results[-1]['counts']=={'feasible':96}
json.dump(results,open('summary1172.json','w'),indent=2);print('PASS',sum(sum(r['counts'].values()) for r in results),'exact certificates')
