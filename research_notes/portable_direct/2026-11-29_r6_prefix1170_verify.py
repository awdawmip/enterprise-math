import json
from fractions import Fraction as F
from math import gcd
D=json.load(open('grid1168.json'));E=json.load(open('point1170.json'));T=json.load(open('fixture1141.json'));J=json.load(open('clear1170.json'));S=json.load(open('section1169.json'))['runs'][1]
G=D['G']; m,e,C=[E[k] for k in ('m','e','cols')];K,H,aj,am,dj,r,u=map(F,[T[k] for k in ('K','H','aj','am','dj','r0','u')]);assert K>=0 and H>=0
assert len(m)==len(e)==15 and len(C)==12 and all(len(c)==15 for c in C)
for i in range(15):
 assert abs(m[i]-D['m'][i])+sum(abs(a[i]-b[i]) for a,b in zip(C,D['cols']))+e[i]<=D['e'][i]
assert e[:2]==[15,425] and E['point_error']==[14,14] and E['transfer']==[1,411]
A=[-G*aj,-G*dj]+[0]*13;B=[0,G*am]+[0]*13;dot=lambda x,y:sum(a*b for a,b in zip(x,y))
L=J['L'];Q=J['Q'];assert (L,Q)==(S['L'],S['Q'])==(10**156,10**101)
assert J['lines']==S['records'] and len(J['lines'])==len(set(map(tuple,J['lines'])))==95
n=list(map(int,J['normal']));a,b,c=dot(n,A),dot(n,B),dot(n,m);assert a or b
base=sum(abs(dot(n,v)) for v in C)+sum(abs(t)*v for t,v in zip(n,e));assert base>0
rat=[]
for q,p,h in J['lines']:
 assert 0<q<=Q and gcd(q,p)==1
 v=a*(F(p,q)-r)+b*(F(h,q)-u)-c;sg=1 if v>=0 else -1
 support=base+K*max(0,-sg*a)/L**2+H*max(0,sg*b)/L
 rat.append(abs(v)/support)
assert rat==list(map(F,J['ratios'])) and min(rat)>F(333,100) and J['remaining']==[]
print('PASS: exact nesting, 95 signed separations, min ratio > 333/100; no LP or pivot search')
