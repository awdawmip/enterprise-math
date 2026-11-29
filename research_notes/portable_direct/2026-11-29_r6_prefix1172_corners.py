"""Test simultaneous exact center shifts at the corners of selected row boxes."""
import json,sys
from fractions import Fraction as F
from itertools import product
from math import lcm,gcd
from collections import Counter
from scipy.optimize import linprog
import fiber1154 as f
sys.set_int_max_str_digits(0)
D=json.load(open('grid1171.json'));G=D['G'];m,e,C=[D[k] for k in ('m','e','cols')];f.e=e
A=[-G*f.aj,-G*f.dj]+[0]*13;B=[0,G*f.am]+[0]*13;U=C+[[e[i] if i==j else 0 for i in range(15)] for j in range(15)]
lines=json.load(open('section1171.json'))['runs'][0]['records'];vs=[[a*(F(p,q)-f.r)+b*(F(h,q)-f.u)-c for a,b,c in zip(A,B,m)] for q,p,h in lines]
def primitive(n):
 d=lcm(*(v.denominator for v in n));v=[int(x*d) for x in n];g=gcd(*v);return [x//g for x in v]
p0,fr0,I0,T0,_=f.maxvol(U);out=[]
for rows in [(0,1),(0,13),(1,13),(0,1,13)]:
 J=[12+i for i in rows];p=p0[:];inv=[row[:] for row in I0];T=[row[:] for row in T0]
 for j in J:
  if j not in p:continue
  k=p.index(j);val,k2=max((abs(T[k][h]),h) for h in range(27) if h not in p and h not in J);assert val
  d=T[k][k2];T[k]=[x/d for x in T[k]];inv[k]=[x/d for x in inv[k]]
  for l in range(15):
   if l==k:continue
   v=T[l][k2];T[l]=[a-v*b for a,b in zip(T[l],T[k])];inv[l]=[a-v*b for a,b in zip(inv[l],inv[k])]
  p[k]=k2
 free=[h for h in range(27) if h not in p and h not in J];assert len(free)==12-len(J)
 assert all(f.dot(inv[k],U[h])==T[k][h] for k in range(15) for h in range(27))
 inequalities=[[-float(s*T[k][h]) for h in free]+[-1] for k in range(15) for s in (1,-1)] + [[s*int(h==l) for h in free]+[-1] for l in free for s in (1,-1)]
 rec=[];corners=list(product((-1,1),repeat=len(J)))
 for v in vs:
  for signs in corners:
   w=[a-sum(s*U[j][l] for j,s in zip(J,signs)) for l,a in enumerate(v)];rhs0=[f.dot(n,w) for n in inv]
   rhs=[-float(s0*b) for b in rhs0 for s0 in (1,-1)]+[0]*(2*len(free))
   sol=linprog([0]*len(free)+[1],A_ub=inequalities,b_ub=rhs,bounds=[(None,None)]*len(free)+[(0,None)],method='highs');assert sol.success,sol.message
   z=[F(0)]*27
   for j,s in zip(J,signs):z[j]=F(s)
   for h,x in zip(free,sol.x):z[h]=F(round(x*10**12),10**12)
   for k,h in enumerate(p):z[h]=rhs0[k]-sum(T[k][l]*z[l] for l in free)
   if max(abs(z[h]) for h in range(27) if h not in J)<=1:
    assert all(f.dot(row,z)==b for row,b in zip(zip(*U),v));rec.append(dict(kind='feasible',free=free,values=[str(z[h]) for h in free],piv=p));continue
   coeff=[F(round((-sol.ineqlin.marginals[2*k]+sol.ineqlin.marginals[2*k+1])*10**12),10**12) for k in range(15)]
   n=primitive([sum(coeff[k]*inv[k][l] for k in range(15)) for l in range(15)])
   lhs=abs(f.dot(n,w));rhs=sum(abs(f.dot(n,c)) for h,c in enumerate(U) if h not in J)
   if lhs>rhs:rec.append(dict(kind='excluded',normal=list(map(str,n))))
   else:rec.append(dict(kind='unresolved',objective=float(sol.fun)))
 k=len(corners);out.append(dict(rows=rows,records=rec));print(rows,Counter(x['kind'] for x in rec),'all corners',sum(all(x['kind']=='feasible' for x in rec[i:i+k]) for i in range(0,len(rec),k)),flush=True)
 json.dump(out,open('corners1172.json','w'))
