import json,sys
sys.set_int_max_str_digits(0)
import fiber1154 as f
D=json.load(open('grid1171.json')); G=D['G'];f.m,f.e,f.C=[D[k] for k in ('m','e','cols')];f.A=[-G*f.aj,-G*f.dj]+[0]*13;f.B=[0,G*f.am]+[0]*13;f.U=f.C+[[f.e[i] if i==j else 0 for i in range(15)] for j in range(15)]
R=json.load(open('section1171.json'))['runs'][0]; L=R['L'];f.lines=R['records'];f.scale=[[-a*f.K/(2*L**2) for a in f.A],[b*f.H/(2*L) for b in f.B]]
res=[f.solve(False),f.solve(True)]
json.dump(res,open('fiber1171_rebased.json','w'))
from collections import Counter
for a in res:print(a['signed'],Counter(r['kind'] for r in a['records']))
