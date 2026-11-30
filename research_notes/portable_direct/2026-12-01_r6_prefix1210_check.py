"""Exact checking of compact LP certificates. Parent PREFIX-1209 frozen inputs.
No floating solver used. All candidate rows inherited from parent T=10^13 exhaustive enumeration.
"""
from advance1209 import *
from collections import Counter
S=json.load(open('summary1209.json')); D=json.load(open('classify1210_all.json'));piv,free=D['piv'],D['free'];I=inv([U[j] for j in piv]);H=[[dot(row,c) for c in U] for row in I];n=len(I);f=len(free)
assert sorted(piv+free)==list(range(27))
Ia=[dot(row,A) for row in I];Ib=[dot(row,B) for row in I];Im=[dot(row,m) for row in I];aa=[dot(row,a) for row in I];bb=[dot(row,b) for row in I]
assert [x['row'] for x in D['records']]==S[0]['rows']
assert len(S[0]['rows'])==667 and len(set(map(tuple,S[0]['rows'])))==667
# Check the inherited enumeration's relevant finite scope (only one of its 5 cases).
R=json.load(open('chart1209.json'))[-1];V,W=R['V'],R['W'];assert all(dot(v,w)==int(i==j) for i,v in enumerate(V) for j,w in enumerate(zip(*W)))
P,J=polygon(F(10**13));active=[(x,y,z) for x,y,z in J if any(x*p+y*q==z for p,q in P)]
orient=[]
for l,k in zip(P,P[1:]+P[:1]):
 assert l!=k and any(x*l[0]+y*l[1]==z==x*k[0]+y*k[1] for x,y,z in active)
 ds=[(k[0]-l[0])*(c[1]-l[1])-(k[1]-l[1])*(c[0]-l[0]) for c in P];assert all(d>=0 for d in ds) or all(d<=0 for d in ds);assert any(ds);orient.append(1 if max(ds)>0 else -1)
assert len(set(orient))==1
rows,_=enum(P,active,V,W,10**129,0);other,_=enum(P,active,V,W,10**129,1);assert rows==other and len(rows)==795
assert [list(x) for x in rows if gcd(*x)==1]==S[0]['rows']
T0=10**13;maxT=T0;minSlack=F(1);minRatio=None;thresholds=[];permanent=[]
for rec in D['records']:
 q,p,h=rec['row'];assert q>0 and gcd(q,p,h)==1
 v0=[a0*(F(p,q)-r)+b0*(F(h,q)-u)-m0 for a0,b0,m0 in zip(Ia,Ib,Im)]
 if rec['kind']=='feasible':
  zfree=[F(x,10**12) for x in rec['nums']];assert len(zfree)==len(free)
  zp=[b0-sum(H[j][k]*z for k,z in zip(free,zfree)) for j,b0 in enumerate(v0)];slack=1-max(map(abs,zp+zfree));assert slack==F(rec['slack'])>0
  minSlack=min(minSlack,slack);permanent.append(rec['row'])
 else:
  w=rec['w'];assert len(w)==n; lhs=dot(w,v0);sg=1 if lhs>0 else -1
  rs=sum(abs(sum(w[j]*H[j][k] for j in range(n))) for k in range(27));d=abs(lhs)-rs;assert d>0 and abs(lhs)/rs==F(rec['ratio'])
  ca=max(0,sg*dot(w,aa));cb=max(0,sg*dot(w,bb));minRatio=min(minRatio,abs(lhs)/rs) if minRatio else abs(lhs)/rs
  lo=T0;hi=lo
  if d*lo**2<=ca+cb*lo:
   while d*hi**2<=ca+cb*hi:hi*=2
   while hi-lo>1:
    mid=(hi+lo)//2
    if d*mid**2>ca+cb*mid:hi=mid
    else:lo=mid
   assert d*(hi-1)**2<=ca+cb*(hi-1)
  assert d*hi**2>ca+cb*hi;maxT=max(maxT,hi);thresholds.append((hi,rec['row']))
assert len(permanent)==175 and len(thresholds)==492
assert all(tuple(x) in set(map(tuple,S[2]['rows'])) for x in permanent)
print('PASS exact dual and primal 667/667; 175 permanent; 492 excluded')
print('min interior slack',float(minSlack),'min separation ratio',float(minRatio))
print('Tmax',maxT,'largest threshold denominator',max(thresholds)[1][0]);print('permanent first/last',permanent[0][0],permanent[-1][0]);print('at T0 already excluded',sum(t==T0 for t,_ in thresholds))
json.dump(dict(T0=T0,Tmax=maxT,permanent=permanent,thresholds=thresholds,min_slack=str(minSlack),min_ratio=str(minRatio)),open('result1210.json','w'))
