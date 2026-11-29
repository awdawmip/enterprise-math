"""Exact replay without LP; the raw moment computation is separate."""
import json,sys
from fractions import Fraction as F
from hashlib import sha256
from pathlib import Path
sys.set_int_max_str_digits(0)
for name,h in [('grid1171.json','cbd2846c92b7867662206fcbaf47ac5566c5e54568815ee13147eb7bbc47de1d'),('section1171.json','6a4b8e85a39baf6285a29a40bce03a3cb0e34c72dfdf76dc6b52213dfb47fa73'),('fixture1141.json','cb38649b5a98a767b9658c9792af8d21f66b1c2f9290d1e7160b6cc602b6481a')]:assert sha256(Path(name).read_bytes()).hexdigest()==h
D=json.load(open('grid1171.json'));G=D['G'];m,e,C=[D[k] for k in ('m','e','cols')];F0=json.load(open('fixture1141.json'));r,u,aj,am,dj,K,H=[F(F0[k]) for k in ('r0','u','aj','am','dj','K','H')];A=[-G*aj,-G*dj]+[0]*13;B=[0,G*am]+[0]*13
R=json.load(open('section1171.json'))['runs'][0]; L=R['L'];lines=R['records'];assert (L,R['Q'],len(lines))==(10**156,10**102,12)
S=json.load(open('refine1173.json'));raws={r['i']:r for r in json.load(open('grid1163.json'))['rows']};dot=lambda a,b:sum(x*y for x,y in zip(a,b));scols=[[-x*K/(2*L**2) for x in A],[x*H/(2*L) for x in B]]
from collections import Counter
for update,run,i,raw in zip(S['updates'],S['runs'],(5,6,8),map(int,open('moment1173.txt')),strict=True):
 old=int(raws[i]['raw']);assert update['i']==i and int(update['raw_old'])==old and int(update['raw_new'])==raw and raw//10**15==old
 shift=G*(F(2*old+1,2*10**150)-F(2*raw+1,2*10**165));pay=G*(F(1,2*10**150)-F(1,2*10**165));assert shift.denominator==pay.denominator==1 and shift==int(update['shift']) and e[i]==update['old_e'];e[i]-=int(pay);m[i]+=int(shift);assert 0<e[i]==update['new_e'] and abs(shift)+e[i]<=update['old_e']
 U=C+[[e[j] if j==k else 0 for j in range(15)] for k in range(15)];stats=[]
 for signed,cert in zip((False,True),run,strict=True):
  assert signed==cert['signed'];cols=U+scols if signed else U;center=[x+y+z for x,y,z in zip(m,*scols)] if signed else m;counts=Counter();ratios=[];slacks=[]
  for (q,p,h),rr in zip(lines,cert['records'],strict=True):
   assert [q,p,h]==list(map(int,rr['line']));v=[a*(F(p,q)-r)+b*(F(h,q)-u)-c for a,b,c in zip(A,B,center)];kind=rr['kind'];counts[kind]+=1
   if kind=='feasible':
    z=list(map(F,rr['z']));assert len(z)==len(cols) and max(map(abs,z))<=1 and [dot(row,z) for row in zip(*cols)]==v;slacks.append(1-max(map(abs,z)))
   elif kind=='excluded':
    n=list(map(int,rr['normal']));assert len(n)==15;lhs=dot(n,v);rhs=sum(abs(dot(n,c)) for c in cols);assert abs(lhs)>rhs;ratios.append(abs(lhs)/rhs)
    if signed:
     n=[x*(1 if lhs>0 else -1) for x in n];a,b=dot(n,A),dot(n,B);d=dot(n,[x*(F(p,q)-r)+y*(F(h,q)-u)-z for x,y,z in zip(A,B,m)]);assert d>sum(abs(dot(n,c)) for c in U)+K*max(0,-a)/L**2+H*max(0,b)/L
   else:raise ValueError(kind)
  stats.append((dict(counts),float(min(slacks)) if slacks else None,float(min(ratios)) if ratios else None))
 print(i,stats)
 assert [x['kind'] for x in run[0]['records']]==[x['kind'] for x in run[1]['records']]
assert json.load(open('grid1173.json'))==dict(G=G,m=m,e=e,cols=C);print('PASS 72 certificates, exact nested updates and signed monotonicity')
