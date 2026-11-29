import json,sys
from fractions import Fraction as F
from collections import Counter
sys.set_int_max_str_digits(0)
import fiber1154 as f
D=json.load(open('grid1174.json'));G=D['G'];f.m,f.e,f.C=[D[k] for k in ('m','e','cols')]; R=json.load(open('section1171.json'))['runs'][0]; f.lines=[R['records'][i] for i in (0,1,4,5,6,8)]; L=R['L']; assert L==10**156 and R['Q']==10**102
f.A=[-G*f.aj,-G*f.dj]+[0]*13;f.B=[0,G*f.am]+[0]*13;f.scale=[[-a*f.K/(2*L**2) for a in f.A],[b*f.H/(2*L) for b in f.B]]; f.U=f.C+[[f.e[j] if j==k else 0 for j in range(15)] for k in range(15)]
res=[f.solve(False),f.solve(True)];json.dump(res,open('classify1174.json','w')); print([dict(Counter(r['kind'] for r in x['records'])) for x in res])
