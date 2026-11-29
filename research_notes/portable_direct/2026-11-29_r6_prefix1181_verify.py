"""Exact certificate for enlarged auxiliary search; use PREFIX-1181 bundle."""
from fractions import Fraction as F
from itertools import combinations, product
from math import gcd, lcm, ceil, floor
from pathlib import Path
from hashlib import sha256
import json,sys
sys.set_int_max_str_digits(0)
assert sha256(Path('grid1180_tight.json').read_bytes()).hexdigest()=='e46e915ca474f48e6dbb68c74acf16438a9b33df48ffda48e1ae2fbe8f3d04f0'
exec(Path('quotient1178.py').read_text().split('results=[]')[0])
D=json.load(open('grid1180_tight.json')); m,e,C=[D[k] for k in ('m','e','cols')]; assert D['G']==G
L=10**160; Q=3*10**104
a=[-K*x/L**2 for x in A]; b=[H*x/L for x in B]
U=C+[[e[i] if i==j else 0 for i in range(15)] for j in range(15)]
S=U+[[x/2 for x in a],[x/2 for x in b]]
piv=[5,0,3,15,16,4,1,19,20,21,22,23,2,25,26]; N=inv([S[j] for j in piv])
assert all(dot(n,S[j])==int(i==k) for i,n in enumerate(N) for k,j in enumerate(piv))
J=[]
for n in full+N:
 for sign in (1,-1):
  h=[sign*x for x in n]; x,y=dot(h,A),dot(h,B)
  if not (x or y): continue
  z=x*r+y*u+dot(h,m)+sum(abs(dot(h,c)) for c in U)+max(0,dot(h,a))+max(0,dot(h,b))
  J.append((x,y,z))
E=json.load(open('search1181_3.json')); V,W=E['V'],E['W']; P=[tuple(map(F,p)) for p in E['vertices']]
assert E['L']==L and E['Q']==Q and V==R['V'] and W==R['W']
assert all(dot(v,w)==int(i==j) for i,v in enumerate(V) for j,w in enumerate(zip(*W)))
assert all(x*p+y*q<=z for x,y,z in J for p,q in P)
# Independent bounding certificate: each coordinate extremum follows from two active inequalities with nonnegative weights.
box=[]
for c,x,y in V:
 bounds=[]
 for sign in (-1,1):
  p,q=max(P,key=lambda v:sign*(x*v[0]+y*v[1])); X,Y=sign*x,sign*y
  active=[(i,j,k) for i,j,k in J if i*p+j*q==k]
  ok=False
  for (i,j,k),(v,w,z) in combinations(active,2):
   det=i*w-j*v
   if not det:continue
   s,t=F(X*w-Y*v,det),F(i*Y-j*X,det)
   if s>=0 and t>=0:
    assert s*i+t*v==X and s*j+t*w==Y and s*k+t*z==X*p+Y*q;ok=True;break
  assert ok
  bounds.append(sign*c+X*p+Y*q)
 box.append((ceil(Q*min(0,-bounds[0])),floor(Q*max(0,bounds[1]))))
assert box==list(map(tuple,E['box']))==[(0,236),(-517,0),(-95,0)]
# Use an independent enumeration order: fix z0,z1, then bound z2. No LP.
cs=[]
for x,y,z in J:
 c=(-z,x,y); d=lcm(*(F(t).denominator for t in c));cs.append((tuple(int(d*dot(c,w)) for w in zip(*W)),0))
cs.extend([(tuple(-x for x in W[0]),-1),(tuple(W[0]),Q)])
rows=[];count=0
for x,y in product(range(box[0][0],box[0][1]+1),range(box[1][0],box[1][1]+1)):
 lo,hi=box[2]
 for (i,j,k),rhs in cs:
  d=rhs-i*x-j*y
  if k>0:hi=min(hi,d//k)
  elif k<0:lo=max(lo,ceil(F(d,k)))
  elif d<0:lo=hi+1
  if lo>hi:break
 for z in range(lo,hi+1):
  v=(x,y,z); line=[dot(w,v) for w in W];assert all(dot(c,v)<=d for c,d in cs);count+=1
  if gcd(*line)==1:rows.append(line)
assert count==15 and sorted(rows)==E['records'] and len(rows)==12
print('coverage PASS: 15 integer points; 12 primitive; qmin',min(rows)[0])
for signed,path,expected in [(True,'classify1181.json',(10,2)),(False,'classify1181_zero.json',(9,3))]:
 C0=S if signed else U; counts=[0,0]
 recs=json.load(open(path))['records'];assert [list(map(int,v['line'])) for v in recs]==E['records']
 for rec in recs:
  q,p,h=map(int,rec['line']);v=[x*(F(p,q)-r)+y*(F(h,q)-u)-z for x,y,z in zip(A,B,m)]
  if signed:v=[x-y/2-z/2 for x,y,z in zip(v,a,b)]
  if rec['kind']=='feasible':
   z=list(map(F,rec['z']));assert len(z)==len(C0) and max(map(abs,z))<1
   assert all(dot(z,row)==t for row,t in zip(zip(*C0),v));counts[0]+=1
  else:
   assert rec['kind']=='excluded';n=list(map(F,rec['normal']));assert dot(n,A) or dot(n,B)
   assert abs(dot(n,v))>sum(abs(dot(n,c)) for c in C0);counts[1]+=1
 assert tuple(counts)==expected;print('signed' if signed else 'zero','fiber certificate PASS',counts)
