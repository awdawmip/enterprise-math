import json,sys
sys.set_int_max_str_digits(0)
from fractions import Fraction as F
from math import gcd,lcm
import fiber1154 as f
D=json.load(open('grid1168.json')); E=json.load(open('point1170.json')); G=D['G']; m,e,C=[E[k] for k in ('m','e','cols')]; assert G==10**170
for i in range(15):
 pay=abs(m[i]-D['m'][i])+sum(abs(c[i]-d[i]) for c,d in zip(C,D['cols']))+e[i];assert 0<e[i] and pay<=D['e'][i]
 if i<2:print('row',i,'old,new',D['e'][i],e[i],'nest ratio',float(F(pay,D['e'][i])))
 else:assert m[i]==D['m'][i] and e[i]==D['e'][i] and all(c[i]==d[i] for c,d in zip(C,D['cols']))
assert e[:2]==[a+b for a,b in zip(E['point_error'],E['transfer'])]
f.m,f.e,f.C=m,e,C; A=f.A=[-G*f.aj,-G*f.dj]+[0]*13; B=f.B=[0,G*f.am]+[0]*13; U=f.U=C+[[e[i] if i==j else 0 for i in range(15)] for j in range(15)]
T=json.load(open('section1169.json'))['runs'][1]; L,Q=T['L'],T['Q'];lines=f.lines=T['records'];assert len(lines)==95 and len(set(map(tuple,lines)))==95 and (L,Q)==(10**156,10**101)
assert all(0<q<=Q and gcd(q,p)==1 for q,p,h in lines)
f.scale=[[-a*f.K/(2*L**2) for a in A],[b*f.H/(2*L) for b in B]]
dot=f.dot
ns=f.maxvol(U+f.scale)[2]+f.maxvol(U)[2]
def normal(n):
 den=lcm(*(F(x).denominator for x in n));a=[int(x*den) for x in n];g=gcd(*a);return [x//g for x in a]
def check(n):
 a,b,c=dot(n,A),dot(n,B),dot(n,m); S=sum(abs(dot(n,u)) for u in U);assert S>0
 out=[]
 for q,p,h in lines:
  v=a*(F(p,q)-f.r)+b*(F(h,q)-f.u)-c; aa,bb=(a,b) if v>=0 else(-a,-b)
  out.append(abs(v)/(S+f.K*max(0,-aa)/L**2+f.H*max(0,bb)/L))
 return out
ns=[normal(n) for n in ns if dot(n,A) or dot(n,B)]
results=[check(n) for n in ns];best=max(range(len(ns)),key=lambda j:min(results[j]));ratios=results[best]
print('best common min',float(min(ratios)),'excluded',sum(x>1 for x in ratios),'total',len(lines))
maximum=[max(x) for x in zip(*results)];remaining=[l for l,r in zip(lines,maximum) if r<=1];print('all pivot remaining',len(remaining))
json.dump(dict(L=L,Q=Q,lines=lines,normal=list(map(str,ns[best])),ratios=list(map(str,ratios)),remaining=remaining),open('clear1170.json','w'))
json.dump(dict(G=G,m=m,e=e,cols=C),open('grid1170.json','w'))
