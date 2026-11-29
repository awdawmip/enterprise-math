"""PREFIX-1182 exact verifier. Run in the frozen PREFIX-1181 bundle."""
from fractions import Fraction as F
from pathlib import Path
from hashlib import sha256
from math import floor
import json,sys
sys.set_int_max_str_digits(0)
assert sha256(Path('grid1180_tight.json').read_bytes()).hexdigest()=='e46e915ca474f48e6dbb68c74acf16438a9b33df48ffda48e1ae2fbe8f3d04f0'
exec(Path('quotient1178.py').read_text().split('results=[]')[0])
D=json.load(open('grid1180_tight.json'));m,e,C=[D[k] for k in ('m','e','cols')];assert D['G']==G
L=10**160;a=[-K*x/L**2 for x in A];b=[H*x/L for x in B];U=C+[[e[i] if i==j else 0 for i in range(15)] for j in range(15)]
records=json.load(open('search1181_3.json'))['records'];assert len(records)==12
active=[0,1,2,3,4,5,6,8,9,10]
def target(i):
 q,p,h=records[i];return [x*(F(p,q)-r)+y*(F(h,q)-u)-z for x,y,z in zip(A,B,m)]
v=target(6)
free=[0,1,2,3,4,5,14,15,19,20,21,23,25,26];fixed={6:1,7:1,8:1,9:-1,10:1,11:-1,12:-1,13:-1,16:-1,17:-1,18:1,22:1,24:-1}
assert sorted(free+list(fixed))==list(range(27))
N=inv([U[i] for i in free]+[b]);n=N[-1]
assert dot(n,b)==1 and all(dot(n,U[i])==0 for i in free) and all(s*dot(n,U[i])>=0 for i,s in fixed.items())
base=[x-sum(s*U[i][j] for i,s in fixed.items()) for j,x in enumerate(v)]
x0=[dot(row,base) for row in N];x1=[dot(row,[x-y for x,y in zip(base,a)]) for row in N];d=dot(n,v)-sum(abs(dot(n,c)) for c in U);c=dot(n,a)
assert x0[-1]==d and x1[-1]==d-c and min(x0[-1],x1[-1])>0
for alpha,x in [(0,x0),(1,x1)]:
 assert max(map(abs,x[:-1]))<=1;z=[F(fixed[i]) if i in fixed else x[free.index(i)] for i in range(27)]
 assert [dot(row,z)+x[-1]*bj+alpha*aj for row,bj,aj in zip(zip(*U),b,a)]==v
lo,hi=F(18544569444,10**10),F(18544569445,10**10)
assert d*lo**2<=lo+max(0,c) and d*hi**2>hi+max(0,c)
print('threshold PASS',str(lo),str(hi),'free slack',float(1-max(map(abs,x0[:-1]+x1[:-1]))))
# The 91 inherited quotient directions remain valid on the unmodified shared matrix.
assert len(full)==91 and all(dot(n,c)==0 for n in full for c in C)
W=[[abs(x)*y for x,y in zip(n,e)] for n in full];s=list(map(sum,W));assert min(s)>0
G0=[]
for i in active:
 v=target(i);G0.append([max(dot(n,v)-max(0,dot(n,a))-max(0,dot(n,b)),-dot(n,v)-max(0,-dot(n,a))-max(0,-dot(n,b))) for n in full])
assert all(gj<=sj for g in G0 for gj,sj in zip(g,s))
allw=[]
for row in W:
 w=[0]*(1<<13)
 for mask in range(1,len(w)):
  bit=mask&-mask;w[mask]=w[mask^bit]+row[bit.bit_length()+1]
 allw.append(w)
def evaluate(mask):
 return min(max((g[j]-s[j]+allw[j][mask])/allw[j][mask] for j in range(len(s)) if allw[j][mask]) for g in G0)
for lam,expected,rows in [(F(0),{7:6,8:58,9:143,10:153,11:72,12:13,13:1},[2,4,7,8,9,10,12]),(F(1,100),{7:2,8:28,9:93,10:121,11:66,12:13,13:1},[2,4,7,8,9,10,12]),(F(233,10000),{8:1,9:15,10:39,11:34,12:11,13:1},[2,3,4,8,9,10,12,14]),(F(39,1000),{12:2,13:1},[2,3,4,5,6,7,8,10,11,12,13,14])]:
 th=[[floor((sj-gj)/(1-lam)) for sj,gj in zip(s,g)] for g in G0];counts={};small=[];k=min(expected)
 for mask in range(1<<13):
  if all(any(allw[j][mask]>t[j] for j in range(len(s))) for t in th):
   z=mask.bit_count();counts[z]=counts.get(z,0)+1
   if z==k:small.append(mask)
 assert counts==expected
 selected=sum(1<<(i-2) for i in rows);assert selected in small
 best=evaluate(selected);assert best==max(map(evaluate,small)) and best>lam
 print('subset PASS',str(lam),counts,'rows',rows,'best',float(best))
print('all-moment budget',float(evaluate((1<<13)-1)))
