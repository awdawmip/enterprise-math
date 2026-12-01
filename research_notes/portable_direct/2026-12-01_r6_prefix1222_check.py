"""Exact one-direction check of the inherited full PREFIX-1218 outer list; no LP."""
import sys,json
from fractions import Fraction as F
from math import gcd
from hashlib import sha256
from pathlib import Path
sys.set_int_max_str_digits(0)
def dot(a,b):return sum(x*y for x,y in zip(a,b))
def inv(cols):
 d=len(cols);M=[[F(cols[j][i]) for j in range(d)]+[F(i==j) for j in range(d)] for i in range(d)]
 for k in range(d):
  j=next(j for j in range(k,d) if M[j][k]);M[k],M[j]=M[j],M[k];p=M[k][k];M[k]=[x/p for x in M[k]]
  for j in range(d):
   if j!=k:
    p=M[j][k];M[j]=[x-p*y for x,y in zip(M[j],M[k])]
 assert all(M[i][j]==int(i==j) for i in range(d) for j in range(d));return [row[d:] for row in M]
D=json.load(open('grid1222.json'));old=json.load(open('grid1220c.json'));G=D['G'];assert G==old['G']==10**218
m,e,C=[D[k] for k in ('m','e','cols')];assert len(m)==len(e)==15 and len(C)==12
for i in range(15):
 pay=abs(m[i]-old['m'][i])+sum(abs(c[i]-d[i]) for c,d in zip(C,old['cols']))+e[i]
 assert pay<=old['e'][i] and (i>=2 or 5*pay<=3*old['e'][i]);assert e[i]>0
 if i<2:print('payment',i,str(F(pay,old['e'][i])),flush=True)
 else:assert m[i]==old['m'][i] and e[i]==old['e'][i] and all(c[i]==d[i] for c,d in zip(C,old['cols']))
U=C+[[e[i] if i==j else 0 for i in range(15)] for j in range(15)]
J=json.load(open('fixture1141.json'));r,u,aj,am,dj,K,H0=[F(J[k]) for k in ('r0','u','aj','am','dj','K','H')];L=10**182;A=[-G*aj,-G*dj]+[0]*13;B=[0,G*am]+[0]*13;a=[-x*K/L**2 for x in A];b=[x*H0/L for x in B]
piv=[1,0,14,15,16,4,3,2,20,21,22,5,24,25,26];I=inv([U[j] for j in piv]);w=[0,0,0,-193114909541,0,0,0,0,0,0,404007302309,0,-301162118296,0,0];n=[dot(w,c) for c in zip(*I)]
assert all(dot(n,U[j])==w[k] for k,j in enumerate(piv));cost=sum(abs(dot(n,c)) for c in U);assert cost>0
x,y,z=dot(n,A),dot(n,B),dot(n,m);cover=json.load(open('advance1218.json'))[2];rows=sorted(set(map(tuple,cover['rows'])));assert len(rows)==len(cover['rows'])==2095 and int(cover['Q'])==10**133 and int(cover['T'])==10**19
T=306464255460738267384;assert T>=10**19
minimum=None;worst=None;worstscale=None;previous_witness=None;out=[]
for q,p,h in rows:
 assert 0<q<=10**133 and gcd(q,p,h)==1
 v=x*(F(p,q)-r)+y*(F(h,q)-u)-z;sg=1 if v>0 else -1;d=abs(v)-cost;ca=max(F(0),sg*dot(n,a));cb=max(F(0),sg*dot(n,b));assert d*T*T>ca+cb*T
 ratio=abs(v)/cost
 if minimum is None or ratio<minimum:minimum=ratio;worst=(q,p,h)
 lo,hi=0,T
 while hi-lo>1:
  mid=(hi+lo)//2
  if d*mid*mid>ca+cb*mid:hi=mid
  else:lo=mid
 assert d*hi*hi>ca+cb*hi and d*(hi-1)**2<=ca+cb*(hi-1)
 if hi==T:previous_witness=(q,p,h)
 out.append(dict(row=[q,p,h],sign=sg,T=hi))
assert previous_witness is not None
print('PASS',len(rows),'one direction; common threshold',T,'min limit ratio',float(minimum),flush=True)
print('worst threshold q',previous_witness[0], 'worst ratio q',worst[0],flush=True)
json.dump(dict(T=T,w=w,records=out,minimum_limit_ratio=str(minimum),worst_ratio_q=worst[0],worst_threshold_q=previous_witness[0]),open('check1222.json','w'))
