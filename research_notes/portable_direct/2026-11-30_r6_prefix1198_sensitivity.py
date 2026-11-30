import json,sys
from fractions import Fraction as F
from pathlib import Path
from hashlib import sha256
sys.set_int_max_str_digits(0)
import fiber1154 as f
import verify1197 as v
D=json.load(open('grid1197_hi.json')); assert sha256(Path('grid1197_hi.json').read_bytes()).hexdigest()=='aff93d14946ab003469144c6e6dd0baea96b781401645416b0ecb85744188ab1'
s=D['G']//v.G; f.m,f.C=D['m'],D['cols'];f.A,f.B=[s*x for x in v.A],[s*x for x in v.B];f.scale=[[s*x/2 for x in v.a],[s*x/2 for x in v.b]]
f.lines=json.load(open('verified1197.json'))[0]['rows']
for shrink in [10,1000,10**6]:
 f.e=[F(x,shrink) if i<2 else x for i,x in enumerate(D['e'])]; f.U=f.C+[[f.e[i] if i==j else 0 for i in range(15)] for j in range(15)]
 for signed in [False,True]:
  R=f.solve(signed);p=f'sensitivity1198_{shrink}_{int(signed)}.json';json.dump(R,open(p,'w')); print('SUMMARY',shrink,signed,{k:sum(x['kind']==k for x in R['records']) for k in ['excluded','feasible','unresolved']},flush=True)
