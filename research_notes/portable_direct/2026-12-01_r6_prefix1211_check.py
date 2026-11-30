"""Verify PREFIX-1211 nested model and all inherited permanent candidates exactly."""
from advance1209 import *
R=json.load(open('result1210.json')); T=F(R['Tmax']); rows=R['permanent']; assert len(rows)==175 and T==8539973450110173
D1=json.load(open('grid1211.json'));assert D1['G']==G;m1,e1,C1=[D1[k] for k in ('m','e','cols')]
S={2,8,12}; assert len(C1)==len(C)==12
for i in range(15):
 pay=abs(m1[i]-m[i])+sum(abs(c[i]-d[i]) for c,d in zip(C1,C))+e1[i]
 assert 0<e1[i] and pay<=e[i]
 if i not in S:assert m1[i]==m[i] and e1[i]==e[i] and all(c[i]==d[i] for c,d in zip(C1,C))
 else:print('row',i,'radius',str(F(e1[i],G)),'nesting payment',float(F(pay,e[i])))
U1=C1+[[e1[i] if i==j else 0 for i in range(15)] for j in range(15)]
recs=json.load(open('clear1211.json'));assert [x['row'] for x in recs]==rows
ratios=[]
for rec in recs:
 q,p,h=rec['row'];n=rec['normal'];assert q>0 and q<=10**129 and gcd(q,p,h)==1 and len(n)==15
 v0=[aa*(F(p,q)-r)+bb*(F(h,q)-u)-mm for aa,bb,mm in zip(A,B,m1)]
 cost=sum(abs(dot(n,c)) for c in U1)+max(0,dot(n,a))/T**2+max(0,dot(n,b))/T
 ratio=dot(n,v0)/cost;assert cost>0 and ratio==F(rec['ratio']) and ratio>F(11,2);ratios.append(ratio)
print('PASS 15/15 nesting; 175/175 exact clearance; min ratio',float(min(ratios)))
print('Inherited parent coverage 667; 492 excluded at T>=8539973450110173; q>10^129')
