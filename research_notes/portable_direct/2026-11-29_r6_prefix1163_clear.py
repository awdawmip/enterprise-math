import json
from fractions import Fraction as F
from math import lcm,gcd
import fiber1154 as f
D=json.load(open('grid1163.json'));G=D['G'];m,e,C=[D[k] for k in ('m','e','cols')];A=[-G*f.aj,-G*f.dj]+[0]*13;B=[0,G*f.am]+[0]*13;U=C+[[e[i] if i==j else 0 for i in range(15)] for j in range(15)]
prior=json.load(open('verify1162.json'));records=prior['search']['records'];assert len(records)==116
new=json.load(open('fiber1163.json'))['records'];assert len(new)==31 and all(r['kind']=='excluded' for r in new)
ns=set()
for rec in new:
 n=list(map(int,rec['normal']));ns.add(tuple(n));ns.add(tuple(-x for x in n))
ns=sorted(ns);N=[]
for n in ns:
 a,b,z=f.dot(n,A),f.dot(n,B),f.dot(n,m);S=sum(abs(f.dot(n,c)) for c in U);N.append((n,a,b,z,S))
# Orient and verify support against original uncentered signed model, not centered LP ratio.
for rec in new:
 q,p,h=map(int,rec['line']);n=list(map(int,rec['normal']));a,b,z=f.dot(n,A),f.dot(n,B),f.dot(n,m);S=sum(abs(f.dot(n,c)) for c in U);d=a*(F(p,q)-f.r)+b*(F(h,q)-f.u)-z
 if d<0:a,b,d=-a,-b,-d
 L=10**152;ratio=d/(S+max(0,-a)*f.K/L**2+max(0,b)*f.H/L);assert ratio>1;rec['oriented_ratio']=str(ratio)
print('min new oriented ratio',min(float(F(r['oriented_ratio'])) for r in new),'directions',len(ns),flush=True)
runs=[]
for L in [10**148,2*10**148,5*10**148,10**149,10**150,10**151,10**152]:
 coeff=[]
 for n,a,b,z,S in N:
  t=-(z+a*f.r+b*f.u+S+max(0,-a)*f.K/L**2+max(0,b)*f.H/L);d=lcm(*(F(x).denominator for x in (t,a,b)));coeff.append([int(x*d) for x in (t,a,b)])
 hits=[];left=[]
 for line in records:
  i=next((i for i,c in enumerate(coeff) if f.dot(c,line)>0),None)
  if i is None:left.append(line)
  else:hits.append([line,i])
 print('scale',format(float(L),'.1e'),'excluded',len(hits),'remaining',len(left),'min',left[0][0] if left else None,flush=True)
 runs.append(dict(L=L,excluded=hits,remaining=left))
assert all(tuple(x) not in {tuple(y) for y in runs[-1]['remaining']} for x in prior['runs'][-1]['remaining'])
json.dump(dict(normals=ns,runs=runs,oriented_fibers=new),open('clear1163.json','w'))
