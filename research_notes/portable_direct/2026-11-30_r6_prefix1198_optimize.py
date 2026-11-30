import json,sys
from fractions import Fraction as F
from pathlib import Path
from hashlib import sha256
sys.set_int_max_str_digits(0)
import verify1197 as v
D=json.load(open('grid1197_hi.json')); assert sha256(Path('grid1197_hi.json').read_bytes()).hexdigest()=='aff93d14946ab003469144c6e6dd0baea96b781401645416b0ecb85744188ab1'
s=D['G']//v.G; A,B=[s*x for x in v.A],[s*x for x in v.B];a,b=[s*x/2 for x in v.a],[s*x/2 for x in v.b];m,e,C=[D[k] for k in ('m','e','cols')];base=C+[[e[i] if i==j else 0 for i in range(15)] for j in range(2,15)];lines=json.load(open('verified1197.json'))[0]['rows']
for signed in [0,1]:
 files=[f'sensitivity1198_{k}_{signed}.json' for k in [10,1000]]+['diagnosis_hi1197.json' if signed else 'diagnosis_hi_zero1197.json'];allr=[json.load(open(p))['records'] for p in files];assert all([list(map(int,z['line'])) for z in r]==lines for r in allr)
 U=base+([a,b] if signed else []);center=[x+y+z for x,y,z in zip(m,a,b)] if signed else m
 limits=[];lower=[]
 for i,(q,p,h) in enumerate(lines):
  tgt=[x*(F(p,q)-v.r)+y*(F(h,q)-v.u)-z for x,y,z in zip(A,B,center)]
  opts=[]
  for j,records in enumerate(allr):
   rec=records[i]
   if rec['kind']=='excluded':
    n=list(map(int,rec['normal']));d=abs(v.dot(n,tgt))-sum(abs(v.dot(n,c)) for c in U);w=abs(n[0])*e[0]+abs(n[1])*e[1];
    if d>0:opts.append((d/w if w else F(10**100),j))
   elif rec['kind']=='feasible':
    coeff=list(map(F,rec['z']));k=[10,1000,1][j];lam=max(abs(coeff[12]),abs(coeff[13]))/k
    # preserve exact shared/radial/scale witness; at lambda=lam both original row errors fit
    assert all(v.dot(coeff,row)==t for row,t in zip(zip(*(C+[[F(e[t],k) if t==u<2 else e[t] if t==u else 0 for t in range(15)] for u in range(15)]+([a,b] if signed else []))),tgt));assert max(map(abs,coeff))<=1
    lower.append((lam,q,j)) if j==0 else None
  limits.append((max(opts)[0],q,max(opts)[1]))
 lim,q,j=min(limits);low=max(lower);print('signed',signed,'upper certificate',float(lim),'q',q,'source',j,'feasible at lambda',float(low[0]),'q',low[1]);print('safe',F((lim*10000).__floor__(),10000),'strict',F((lim*10000).__floor__(),10000)<lim)
 json.dump(dict(signed=signed,limit=str(lim),critical_q=str(q),lower=str(low[0]),lower_q=str(low[1]),sources=files,selected=[x[2] for x in limits]),open(f'optimized1198_{signed}.json','w'),indent=2)
