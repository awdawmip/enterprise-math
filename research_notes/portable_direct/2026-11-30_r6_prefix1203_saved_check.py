"""Verify saved certificate bytes without LP or LLL."""
from advance1202 import *
D=json.load(open('advance1203.json'))+json.load(open('advance1203_wide.json'))
assert [(d['T'],d['points'],d['primitive']) for d in D]==[('10000',696,594),('100000',64,59),('1000000',7,7),('10000000',4907,4087),('100000000',4282,3551),('1000000000',4216,3504),('10000000000',4210,3499)]
for d in D:
 T=F(d['T']);Q=d['Q'];V,W=d['V'],d['W'];assert d['L']==L and Q==(10**124 if T<=10**6 else 10**125)
 assert all(type(x)==int for M in (V,W) for row in M for x in row)
 assert all(dot(v,w)==int(i==j) for i,v in enumerate(V) for j,w in enumerate(zip(*W)))
 P,J=polygon(T);active=[(x,y,z) for x,y,z in J if any(x*p+y*q==z for p,q in P)]
 assert len(P)==d['vertices']==11 and len(active)==d['active']==11
 rows,box=enum(P,J,V,W,Q,2);other,b2=enum(P,active,V,W,Q,1)
 assert rows==other and box==b2==list(map(tuple,d['box'])) and len(rows)==d['points']==len(set(rows))
 assert [list(z) for z in rows if gcd(*z)==1]==d['rows'] and len(d['rows'])==d['primitive']
 print('coverage PASS',T,len(rows),d['primitive'],flush=True)
small=D[2]['rows'];permanent=[z for z in D[-1]['rows'] if z[0]<=10**124];assert len(permanent)==3
qstar=permanent[0][0];assert all(d['rows'][0][0]==qstar for d in D[3:])
R=json.load(open('thresholds1203.json'));assert [z['line'] for z in R]==[z for z in small if z[0]<qstar];assert len(R)==1
for z in R:
 q,p,h=z['line'];n=z['normal'];T=F(z['threshold_num'],z['threshold_den']);assert T==F(1328028395146,10**6)
 v0=[aa*(F(p,q)-r)+bb*(F(h,q)-u)-mm for aa,bb,mm in zip(A,B,m)]
 assert dot(n,v0)>sum(abs(dot(n,c)) for c in U)+max(0,dot(n,a))/T**2+max(0,dot(n,b))/T
sets=[(F(0),F(1),F(1),permanent,json.load(open('diagnose1203.json')))]
sets += [(F(d['T']),F(d['k0']),F(d['kr']),permanent,d['records']) for d in json.load(open('budget1203.json'))]
sets += [(T,F(1),F(1,10),small,json.load(open(f))) for T,f in [(F(1328028395146,10**6),'radial1203.json'),(F(10**6),'radial1203_at1m.json')]]
count=0
for T,k0,kr,lines,recs in sets:
 radii=[x*(k0 if i<2 else kr) for i,x in enumerate(e)];scale=[[x/(2*T*T) for x in a],[x/(2*T) for x in b]] if T else []
 cols=C+[[radii[i] if i==j else 0 for i in range(15)] for j in range(15)]+scale;center=[m[i]+sum(c[i] for c in scale) for i in range(15)]
 assert [rec['line'] for rec in recs]==lines
 for rec in recs:
  q,p,h=rec['line'];tgt=[aa*(F(p,q)-r)+bb*(F(h,q)-u)-cc for aa,bb,cc in zip(A,B,center)]
  if rec['kind']=='feasible':
   z=list(map(F,rec['z']));assert len(z)==len(cols) and 1-max(map(abs,z))==F(rec['slack'])>0
   assert all(sum(z[j]*cols[j][i] for j in range(len(cols)))==tgt[i] for i in range(15))
  else:
   assert rec['kind']=='excluded';n=rec['normal'];rat=abs(dot(n,tgt))/sum(abs(dot(n,c)) for c in cols);assert rat==F(rec['ratio'])>1
  count+=1
print('PASS saved exact threshold and',count,'primal/dual certificates',flush=True)
