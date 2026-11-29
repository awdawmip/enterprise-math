"""Exact facet/parametric witness for PREFIX-1175 finite-scale obstruction. Standard library only."""
import json,sys
from fractions import Fraction as F
from hashlib import sha256
from pathlib import Path
sys.set_int_max_str_digits(0)
for p,h in [('grid1175.json','29f3d0415ec9b87b520c203636325baba8cba5453060a450028d60e82cce9874'),('section1171.json','6a4b8e85a39baf6285a29a40bce03a3cb0e34c72dfdf76dc6b52213dfb47fa73'),('fixture1141.json','cb38649b5a98a767b9658c9792af8d21f66b1c2f9290d1e7160b6cc602b6481a')]:assert sha256(Path(p).read_bytes()).hexdigest()==h
D=json.load(open('grid1175.json'));G=D['G'];m,e,C=[D[k] for k in ('m','e','cols')];U=C+[[e[j] if j==k else 0 for j in range(15)] for k in range(15)]
D=json.load(open('fixture1141.json'));r,u,aj,am,dj,K,H=[F(D[k]) for k in ('r0','u','aj','am','dj','K','H')];assert K>=0 and H>=0
A=[-G*aj,-G*dj]+[0]*13;B=[0,G*am]+[0]*13
R=json.load(open('section1171.json'))['runs'];L=R[0]['L'];assert (L,R[0]['Q'],len(R[0]['records']))==(10**156,10**102,12)
q,p,h=R[0]['records'][0];v=[a*(F(p,q)-r)+b*(F(h,q)-u)-c for a,b,c in zip(A,B,m)];a=[-x*K/L**2 for x in A];b=[x*H/L for x in B];dot=lambda x,y:sum(a*b for a,b in zip(x,y))
free=[0,1,2,3,4,5,14,16,19,20,22,23,25,26]; fixed={6:1,7:1,8:1,9:1,10:1,11:-1,12:-1,13:-1,15:-1,17:-1,18:1,21:1,24:-1};assert sorted(free+list(fixed))==list(range(27))
M=[U[i] for i in free]+[b]
def inv(cols):
 N=len(cols);T=[[F(cols[j][i]) for j in range(N)]+[F(int(i==j)) for i in range(N)] for i in range(N)]
 for k in range(N):
  j=next(j for j in range(k,N) if T[j][k]);T[k],T[j]=T[j],T[k];p=T[k][k];T[k]=[x/p for x in T[k]]
  for j in range(N):
   if j!=k:
    p=T[j][k];T[j]=[x-p*y for x,y in zip(T[j],T[k])]
 assert all(T[i][j]==int(i==j) for i in range(N) for j in range(N));return [t[N:] for t in T]
N=inv(M);n=N[-1];assert dot(n,b)==1 and all(dot(n,U[i])==0 for i in free)
assert all(s*dot(n,U[i])>=0 for i,s in fixed.items())
base=[x-sum(s*U[i][j] for i,s in fixed.items()) for j,x in enumerate(v)];x0=[dot(row,base) for row in N];x1=[dot(row,[x-y for x,y in zip(base,a)]) for row in N];d=dot(n,v)-sum(abs(dot(n,c)) for c in U);c=dot(n,a);assert x0[-1]==d and x1[-1]==d-c
assert min(x0[-1],x1[-1])>0
for alpha,x in [(0,x0),(1,x1)]:
 assert all(abs(y)<=1 for y in x[:-1]); z=[F(fixed[i]) if i in fixed else x[free.index(i)] for i in range(27)];assert [dot(row,z)+x[-1]*bj+alpha*aj for row,bj,aj in zip(zip(*U),b,a)]==v
print('exact facet PASS; free coefficient slack',float(1-max(abs(x) for x in x0[:-1]+x1[:-1])))
print('d=',float(d),'c=',float(c),'sign',c>0)
# For all t>=1, necessary and sufficient: d*t^2 <= t + max(0,c).
def sep(t):return d*t*t>t+max(0,c)
lo,hi=F(105200638,10**8),F(105200639,10**8);assert not sep(lo) and sep(hi)
# exact primal witness at lower bound, with alpha optimizing normal
alpha=1/lo**2 if c>0 else F(0);x=[(1-alpha)*y+alpha*z for y,z in zip(x0,x1)];assert 0<=x[-1]<=1/lo
print('exact global threshold bracket',str(lo),str(hi), 'width',str(hi-lo))
print('old threshold',1.053,'new certified',float(hi))
# Batch screen the second previously complete enumeration; rational inequalities after clearing denominators.
from math import lcm
L2=R[1]['L'];assert L2==10**158 and R[1]['Q']==10**103 and len(R[1]['records'])==7768
# Both orientations. n.v = (n.A*p+n.B*h)/q - (n.A*r+n.B*u+n.m)
# Exact integer numerator from one common denominator per orientation.
remain=[]; counts=[0,0]; coeff=[]
for sgn in (1,-1):
 w=[sgn*x for x in n];A0=dot(w,A);B0=dot(w,B);z=A0*r+B0*u+dot(w,m)+sum(abs(dot(w,col)) for col in U)+K*max(0,-A0)/L2**2+H*max(0,B0)/L2
 den=lcm(A0.denominator,B0.denominator,z.denominator);coeff.append([int(den*x) for x in (A0,B0,z)])
for i,(q,p,h) in enumerate(R[1]['records']):
 hits=[A0*p+B0*h>z*q for A0,B0,z in coeff];assert sum(hits)<=1
 if any(hits):counts[hits.index(True)]+=1
 else:remain.append(i)
print('second enumeration single facet exclusions',counts,'remain',len(remain),'first survivor',R[1]['records'][remain[0]][0] if remain else None)
json.dump({'free':free,'fixed':fixed,'normal':list(map(str,n)),'d':str(d),'c':str(c),'x0':list(map(str,x0)),'x1':list(map(str,x1)),'lo':str(lo),'hi':str(hi),'second_counts':counts,'remaining_indices':remain,'second_integer_coefficients':[[str(x) for x in y] for y in coeff]},open('threshold1176.json','w'))
