import json,sys
from fractions import Fraction as F
from hashlib import sha256
from pathlib import Path
sys.set_int_max_str_digits(0)
import verify1197 as v
D=json.load(open('grid1197_hi.json')); assert sha256(Path('grid1197_hi.json').read_bytes()).hexdigest()=='aff93d14946ab003469144c6e6dd0baea96b781401645416b0ecb85744188ab1'
s=D['G']//v.G; A,B=[s*x for x in v.A],[s*x for x in v.B];a,b=[s*x/2 for x in v.a],[s*x/2 for x in v.b];m,e,C=[D[k] for k in ('m','e','cols')];base=C+[[e[i] if i==j else 0 for i in range(15)] for j in range(2,15)];lines=json.load(open('verified1197.json'))[0]['rows'];assert len(lines)==120
for k in [10,1000]:
 for signed in [0,1]:
  records=json.load(open(f'sensitivity1198_{k}_{signed}.json'))['records'];assert [list(map(int,z['line'])) for z in records]==lines
  U=C+[[F(e[i],k) if i==j<2 else e[i] if i==j else 0 for i in range(15)] for j in range(15)]+([a,b] if signed else []);center=[x+y+z for x,y,z in zip(m,a,b)] if signed else m
  limits=[];remaining=[];excluded=0
  for rec,(q,p,h) in zip(records,lines):
   tgt=[x*(F(p,q)-v.r)+y*(F(h,q)-v.u)-z for x,y,z in zip(A,B,center)]
   if rec['kind']=='feasible':
    z=list(map(F,rec['z']));assert len(z)==len(U) and max(map(abs,z))<1 and all(v.dot(z,row)==t for row,t in zip(zip(*U),tgt));remaining.append(q)
   else:
    assert rec['kind']=='excluded';n=list(map(int,rec['normal']));margin=abs(v.dot(n,tgt))-sum(abs(v.dot(n,c)) for c in base+([a,b] if signed else []));w=abs(n[0])*e[0]+abs(n[1])*e[1];assert margin>F(w,k);excluded+=1
    if w:limits.append((margin/w,q))
  print(k,signed,'excluded',excluded,'remaining',len(remaining),'min remaining',min(remaining,default=None),'min lambda limit',float(min(limits)[0]),'critical q',min(limits)[1],flush=True)
  if k==1000 and signed:
   lam,q=min(limits);print('common rational budget', (lam*10000).__floor__(), '/10000; strict:', F((lam*10000).__floor__(),10000)<lam);json.dump(dict(lambda_limit=str(lam),critical_q=str(q),safe_lambda=str(F((lam*10000).__floor__(),10000))),open('budget1198.json','w'),indent=2)
