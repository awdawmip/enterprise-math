"""Exact check of asymmetric observer budgets, on the inherited 120-list."""
import json,sys
from fractions import Fraction as F
from hashlib import sha256
from pathlib import Path
sys.set_int_max_str_digits(0)
import verify1197 as v
D=json.load(open('grid1197_hi.json'))
assert sha256(Path('grid1197_hi.json').read_bytes()).hexdigest()=='aff93d14946ab003469144c6e6dd0baea96b781401645416b0ecb85744188ab1'
s=D['G']//v.G;assert s*v.G==D['G']
A,B,a,b=([s*x for x in z] for z in (v.A,v.B,v.a,v.b));m,e,C=[D[k] for k in ('m','e','cols')]
base=C+[[e[i] if i==j else 0 for i in range(15)] for j in range(2,15)]
lines=json.load(open('verified1197.json'))[0]['rows'];assert len(lines)==120
files=[f'sensitivity1198_{k}_{signed}.json' for k in [10,1000] for signed in [0,1]]+['diagnosis_hi1197.json','diagnosis_hi_zero1197.json']
rs=[json.load(open(p))['records'] for p in files]
assert all([list(map(int,z['line'])) for z in r]==lines for r in rs)
corners=[('1','437/10000','437/10000'),('1','43/1000','353/5000'),('2','18/125','533/10000'),('10','31/200','551/10000'),('0','31/200','551/10000')]
for T,x,y in [tuple(map(F,z)) for z in corners]:
 slack=[]
 for i,(q,p,h) in enumerate(lines):
  tgt=[a0*(F(p,q)-v.r)+b0*(F(h,q)-v.u)-z for a0,b0,z in zip(A,B,m)]
  best=[]
  for R in rs:
   rec=R[i]
   if rec['kind']!='excluded':continue
   for sign in (1,-1):
    n=[sign*int(z) for z in rec['normal']]
    d=v.dot(n,tgt)-sum(abs(v.dot(n,c)) for c in base)
    w0,w1=abs(n[0])*e[0],abs(n[1])*e[1]
    if T:d-=max(0,v.dot(n,a))/T**2+max(0,v.dot(n,b))/T
    d-=w0*x+w1*y
    if d>0:best.append(d/(w0+w1) if w0+w1 else F(2))
  assert best,(T,x,y,q)
  slack.append(max(best))
 print('PASS',T,x,y,'count',len(slack),'minimum normalized slack',float(min(slack)),flush=True)
