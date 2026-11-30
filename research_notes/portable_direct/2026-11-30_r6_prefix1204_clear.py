"""Exact seven-candidate clearance after selective six-row refinement."""
import sys,json
from fractions import Fraction as F
from hashlib import sha256
from pathlib import Path
sys.set_int_max_str_digits(0)
from verify1197 import r,u,aj,am,dj,K,H,dot
old=json.load(open('grid1201.json'));new=json.load(open('grid1204.json'));s=new['G']//old['G'];G=new['G'];assert s*old['G']==G
assert sha256(Path('grid1201.json').read_bytes()).hexdigest()=='3a0d7ab8dbc1960cc57b26edc87ebfccc9ab5c4537a04654c5e59a8d33526b71'
S={2,8,9,10,11,12};m,e,C=[new[k] for k in ('m','e','cols')]
for i in range(15):
 p=abs(m[i]-s*old['m'][i])+sum(abs(c[i]-s*d[i]) for c,d in zip(C,old['cols']))+e[i]
 assert p<=s*old['e'][i]
 if i not in S:assert m[i]==s*old['m'][i] and e[i]==s*old['e'][i] and all(c[i]==s*d[i] for c,d in zip(C,old['cols']))
L=10**182;T=F(10**6);A=[-G*aj,-G*dj]+[0]*13;B=[0,G*am]+[0]*13;a=[-x*K/L**2 for x in A];b=[x*H/L for x in B];U=C+[[e[i] if i==j else 0 for i in range(15)] for j in range(15)]
rows=next(d['rows'] for d in json.load(open('advance1203.json')) if d['T']==str(T) and d['Q']==10**124)
R=json.load(open('radial1203_at1m.json'));assert len(rows)==len(R)==7 and [z['line'] for z in R]==rows
out=[]
for (q,p,h),rec in zip(rows,R):
 v=[aa*(F(p,q)-r)+bb*(F(h,q)-u)-mm for aa,bb,mm in zip(A,B,m)]
 n=rec['normal'];opts=[]
 for sg in (1,-1):
  nn=[sg*x for x in n];lhs=dot(nn,v);rhs=sum(abs(dot(nn,c)) for c in U)+max(0,dot(nn,a))/T**2+max(0,dot(nn,b))/T
  if lhs>rhs:opts.append((lhs/rhs,nn))
 if opts:
  ratio,n=max(opts);out.append(dict(line=[q,p,h],normal=n,ratio=str(ratio)));print('excluded',float(ratio))
 else:print('UNRESOLVED',q)
json.dump(out,open('clear1204.json','w'));print('cleared',len(out),'of',len(rows));assert len(out)==7
