"""Recheck the full finite lists and primal/dual witnesses without running LLL or LP."""
from advance1202 import *
D=json.load(open('advance1202_main.json'))+json.load(open('advance1202.json'))
assert [d['T'] for d in D]==['1','2','10','100','1000','10000']
by={d['T']:d for d in D}
for d in D:
 T=F(d['T']);Q=d['Q'];V,W=d['V'],d['W'];assert d['L']==L and Q==10**123
 assert all(type(x)==int for M in (V,W) for row in M for x in row)
 assert all(dot(v,w)==int(i==j) for i,v in enumerate(V) for j,w in enumerate(zip(*W)))
 P,J=polygon(T);active=[(x,y,z) for x,y,z in J if any(x*p+y*q==z for p,q in P)]
 assert len(P)==d['vertices']==11 and len(active)==d['active']==11
 rows,box=enum(P,J,V,W,Q,2);other,b2=enum(P,active,V,W,Q,1)
 assert rows==other and box==b2==list(map(tuple,d['box'])) and len(rows)==d['points']==len(set(rows))
 assert [list(z) for z in rows if gcd(*z)==1]==d['rows'] and len(d['rows'])==d['primitive']
 print('coverage PASS',T,len(rows),d['primitive'],flush=True)
count=0
for d in json.load(open('diagnose1202.json')):
 T=F(d['T']);scale=[[x/(2*T*T) for x in a],[x/(2*T) for x in b]] if T else []
 cols=U+scale;center=[m[i]+sum(c[i] for c in scale) for i in range(15)]
 limit=10**122 if T in (0,1,2) else 10**123 if T==100 else 2*10**122
 assert [rec['line'] for rec in d['records']]==[z for z in by[str(T or 1)]['rows'] if z[0]<=limit]
 for rec in d['records']:
  q,p,h=rec['line'];tgt=[aa*(F(p,q)-r)+bb*(F(h,q)-u)-cc for aa,bb,cc in zip(A,B,center)]
  if rec['kind']=='feasible':
   z=list(map(F,rec['z']));assert len(z)==len(cols) and 1-max(map(abs,z))==F(rec['slack'])>0
   assert all(sum(z[j]*cols[j][i] for j in range(len(cols)))==tgt[i] for i in range(15))
  else:
   assert rec['kind']=='excluded';n=rec['normal'];rat=abs(dot(n,tgt))/sum(abs(dot(n,c)) for c in cols);assert rat==F(rec['ratio'])>1
  count+=1
 print('fibers PASS',T,len(d['records']),flush=True)
assert count==86
R=json.load(open('thresholds1202.json'));assert [z['line'] for z in R]==by['1000']['rows'];assert len(R)==5
for z in R:
 q,p,h=z['line'];n=z['normal'];T=F(z['threshold_num'],z['threshold_den']);assert T>=1000
 v0=[aa*(F(p,q)-r)+bb*(F(h,q)-u)-mm for aa,bb,mm in zip(A,B,m)]
 assert dot(n,v0)>sum(abs(dot(n,c)) for c in U)+max(0,dot(n,a))/T**2+max(0,dot(n,b))/T
assert max(F(z['threshold_num'],z['threshold_den']) for z in R)==F(4095906385,10**6)
print('thresholds PASS 5; all checks PASS',flush=True)
