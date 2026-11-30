"""Finite signed exclusion on inherited complete 1197 outer list; no new enumeration."""
import json,sys
from fractions import Fraction as F
from hashlib import sha256
from pathlib import Path
sys.set_int_max_str_digits(0)
import verify1197 as v
old=json.load(open('grid1197_hi.json'));D=json.load(open('grid1201.json'))
assert sha256(Path('grid1197_hi.json').read_bytes()).hexdigest()=='aff93d14946ab003469144c6e6dd0baea96b781401645416b0ecb85744188ab1'
assert old['G']==D['G'];s=D['G']//v.G;assert s*v.G==D['G']
A,B,a,b=([s*x for x in z] for z in (v.A,v.B,v.a,v.b));m,e,C=[D[k] for k in ('m','e','cols')]
for i in range(15):
 pay=abs(m[i]-old['m'][i])+sum(abs(c[i]-d[i]) for c,d in zip(C,old['cols']))+e[i]
 assert pay<=old['e'][i]
 if i>=2:assert m[i]==old['m'][i] and e[i]==old['e'][i] and all(c[i]==d[i] for c,d in zip(C,old['cols']))
U=C+[[e[i] if i==j else 0 for i in range(15)] for j in range(15)]
lines=json.load(open('verified1197.json'))[0]['rows'];assert len(lines)==120
files=[f'sensitivity1198_{k}_{signed}.json' for k in [10,1000] for signed in [0,1]]+['diagnosis_hi1197.json','diagnosis_hi_zero1197.json']
rs=[json.load(open(p))['records'] for p in files]
assert all([list(map(int,z['line'])) for z in r]==lines for r in rs)
records=[]
for i,(q,p,h) in enumerate(lines):
 tgt=[a0*(F(p,q)-v.r)+b0*(F(h,q)-v.u)-z for a0,b0,z in zip(A,B,m)]
 best=[]
 for R in rs:
  rec=R[i]
  if rec['kind']!='excluded':continue
  for sign in (1,-1):
   n=[sign*int(z) for z in rec['normal']]
   lhs=v.dot(n,tgt);rhs=sum(abs(v.dot(n,c)) for c in U)+max(0,v.dot(n,a))+max(0,v.dot(n,b))
   if lhs>rhs:best.append((lhs/rhs,n))
 if best:
  ratio,n=max(best);records.append(dict(line=[q,p,h],normal=n,ratio=str(ratio)))
 else:print('UNCLEARED',i,q,flush=True)
print('cleared',len(records),'of',len(lines),'minimum ratio',float(min(F(r['ratio']) for r in records)),flush=True)
json.dump(records,open('clear1201.json','w'),indent=2)
assert len(records)==120
