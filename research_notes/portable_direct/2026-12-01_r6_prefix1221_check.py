"""Exact fixed-centre radius thresholds. Run in extracted PREFIX-1220 archive."""
from fractions import Fraction as F
from hashlib import sha256
from pathlib import Path
import json,sys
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
for path,digest in [('grid1220c.json','cace82f9e2a706d41abab246bbd5781a9767cf1dec6cb7e98c122ff824e8b98c'),('diagnose1220c.json','eafb9d8b4c3a94d5bbfaa796ed1f89d1e6e6c8d91a341605e547e02a01e68793'),('fixture1141.json','cb38649b5a98a767b9658c9792af8d21f66b1c2f9290d1e7160b6cc602b6481a')]:assert sha256(Path(path).read_bytes()).hexdigest()==digest
D=json.load(open('grid1220c.json'));G=D['G'];m,e,C=[D[k] for k in ('m','e','cols')];J=json.load(open('fixture1141.json'));r,u,aj,am,dj,K,H0=[F(J[k]) for k in ('r0','u','aj','am','dj','K','H')];L=10**182;A=[-G*aj,-G*dj]+[0]*13;B=[0,G*am]+[0]*13;a=[-x*K/L**2 for x in A];b=[x*H0/L for x in B]
q,p,h=min(x['row'] for x in json.load(open('diagnose1220c.json')) if x['kind']=='feasible');v=[aa*(F(p,q)-r)+bb*(F(h,q)-u)-mm for aa,bb,mm in zip(A,B,m)]
U=C+[[e[i] if i==j else 0 for i in range(15)] for j in range(15)];piv=[1,0,14,15,16,4,3,2,20,21,22,5,24,25,26];free=[i for i in range(27) if i not in piv];I=inv([U[j] for j in piv]);H=[[dot(row,c) for c in U] for row in I];v0=[dot(row,v) for row in I]
coeff={j:[-H[k][i] for i in free] for k,j in enumerate(piv)};const={j:v0[k] for k,j in enumerate(piv)}
for j in free:coeff[j]=[F(int(i==j)) for i in free];const[j]=F(0)
base=[25,26,16,20,12,14,18,46,43,49,30,37,34]
cases=[([0,1],base,612406732135328),([2],[54,12,14,16,18,20,22,28,34,36,39,46,49],0),(list(range(2,15)),[45,42,39,51,46,30,40,33,34,49,20,22,37],4944969083021),([0,1,2],base,612406732135328),(list(range(15)),base,612416590842675)]
for ids,basis,lower in cases:
 S={i+12 for i in ids};rows=[];rhs=[]
 for j in range(27):
  for s in (1,-1):rows.append([s*x for x in coeff[j]]+[-int(j in S)]);rhs.append(F(int(j not in S))-s*const[j])
 rows.append([F(0)]*12+[F(-1)]);rhs.append(F(0))
 M=inv(list(zip(*(rows[i] for i in basis))));x=[dot(row,[rhs[i] for i in basis]) for row in M];assert all(dot(row,x)<=bb for row,bb in zip(rows,rhs));lam=x[-1];z=[const[j]+dot(coeff[j],x[:12]) for j in range(27)];assert all(abs(z[j])<=(lam if j in S else 1) for j in range(27));assert all(dot(row,z)==vv for row,vv in zip(zip(*U),v))
 y=M[-1];assert all(yy<=0 for yy in y);assert all(sum(yy*rows[i][k] for i,yy in zip(basis,y))==int(k==12) for k in range(13));assert sum(yy*rhs[i] for i,yy in zip(basis,y))==lam
 assert (lam==0 if ids==[2] else F(lower,10**15)<lam<F(lower+1,10**15));print('PASS',ids,'lambda',float(lam),flush=True)
 if ids==[0,1]:
  mu=[F(0)]*55
  for i,yy in zip(basis,y):mu[i]=-yy
  g=[mu[2*j]-mu[2*j+1] for j in range(27)];n=[dot([g[j] for j in piv],c) for c in zip(*I)];assert all(dot(n,col)==gg for col,gg in zip(U,g));assert sum(abs(g[j]) for j in S)==1
  for l in [F(3,5),F(1,2),F(1,10)]:
   d=dot(n,v)-sum(abs(gg)*(l if j in S else 1) for j,gg in enumerate(g));assert d==lam-l>0;ca=max(0,dot(n,a));cb=max(0,dot(n,b));lo,hi=0,1
   while d*hi*hi<=ca+cb*hi:hi*=2
   while hi-lo>1:
    mid=(hi+lo)//2
    if d*mid*mid>ca+cb*mid:hi=mid
    else:lo=mid
   assert d*hi*hi>ca+cb*hi and d*(hi-1)**2<=ca+cb*(hi-1);print('ANCHOR joint payment',l,'integer sufficient T',hi,flush=True)
