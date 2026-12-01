"""Exact certificate replay, no floating LP. Run with frozen parent files after verify1226.py."""
import sys,json,math
from fractions import Fraction as F
from pathlib import Path
from hashlib import sha256
sys.set_int_max_str_digits(0)
from class1223 import inv,dot
D=json.load(open('grid1225.json'));assert sha256(Path('grid1225.json').read_bytes()).hexdigest()=='b8ede1f80f71e91547d23ca0b5b30ff0ffc1a794c42f1e78e93b704371733a4d'
assert sha256(Path('extend1226.json').read_bytes()).hexdigest()=='3fc4dd6a89280192f86e189dce3563438016f7145896f6c0f5f0bf6ca6fc96f2'
G=D['G'];m,e,C=[D[k] for k in ('m','e','cols')];U=C+[[e[i] if i==j else 0 for i in range(15)] for j in range(15)]
J=json.load(open('fixture1141.json'));r,u,aj,am,dj,K,H0=[F(J[k]) for k in ('r0','u','aj','am','dj','K','H')];L=10**182;A=[-G*aj,-G*dj]+[0]*13;B=[0,G*am]+[0]*13;a=[-x*K/L**2 for x in A];b=[x*H0/L for x in B]
piv=[1,0,14,15,16,4,3,2,20,21,22,5,24,25,26];free=[j for j in range(27) if j not in piv];I=inv([U[j] for j in piv]);H=[[dot(row,c) for c in U] for row in I];assert all(H[i][j]==int(i==k) for i in range(15) for k,j in enumerate(piv))
cover=json.load(open('extend1226.json'));rows=cover[1]['rows'];limit=set(map(tuple,cover[2]['rows']));T=10**30
assert len(rows)==70 and rows==sorted(rows) and len(set(map(tuple,rows)))==70 and len(limit)==67 and limit<=set(map(tuple,rows))
certs=json.load(open('compact1227.json'));assert len(certs)==len(rows)
P=[];E=[];slacks=[];thresholds=[]
for (q,p,h),c in zip(rows,certs):
 assert 0<q<=10**139 and math.gcd(q,p,h)==1
 v=[aa*(F(p,q)-r)+bb*(F(h,q)-u)-mm for aa,bb,mm in zip(A,B,m)];v0=[dot(row,v) for row in I]
 if len(c)==12:
  zf=[F(x,10**12) for x in c];zp=[vv-sum(H[j][k]*z for k,z in zip(free,zf)) for j,vv in enumerate(v0)];z=[F(0)]*27
  for j,x in zip(free,zf):z[j]=x
  for j,x in zip(piv,zp):z[j]=x
  slack=1-max(map(abs,z));assert slack>0 and all(dot(row,z)==vv for row,vv in zip(zip(*U),v));assert (q,p,h) in limit
  P.append((q,p,h));slacks.append(slack)
 else:
  w,T0=c;assert len(w)==15 and 1<=T0<=T
  n=[dot(w,col) for col in zip(*I)];sg=1 if dot(n,v)>0 else -1;n=[sg*x for x in n];d=dot(n,v)-sum(abs(dot(n,col)) for col in U);ca=max(0,dot(n,a));cb=max(0,dot(n,b));assert d>0 and d*T0*T0>ca+cb*T0 and d*(T0-1)**2<=ca+cb*(T0-1)
  E.append((q,p,h));thresholds.append(T0)
assert len(P)==45 and len(E)==25 and len(set(E)&limit)==22
assert P[0][0]==3573686706021299523131789160603300249455283569874479405880072991452216378551347321663039208476918603668670536756884394863587240350023298128
print('PASS',len(P),len(E),'limit excluded',len(set(E)&limit),'min q',P[0][0],'min slack',float(min(slacks)),'min q slack',float(slacks[0]),'max exclusion threshold',max(thresholds))
