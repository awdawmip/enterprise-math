# PREFIX-1166 executed sources

Each fenced body is byte-identical to its named execution file, including final newline. Reproduction prerequisites and full input/output manifest are in the companion paper at 2878d19bfd504fc7c897789721b15acd3c7f00bb. Exact inputs and certificates are in the SHA256-bound evidence package.

## section1166.py

SHA256: a33a4d962b8b862edfab3e342392f76a97ffcfde9385dcaca7a707583d8d0002

```python
import json
from fractions import Fraction as F
from itertools import combinations
import fiber1154 as f
import scale1160 as s
from check_extra_core import normal,dot
D=json.load(open('grid1165.json'));G=D['G'];m,e,C=[D[k] for k in ('m','e','cols')];f.m,f.e,f.C=m,e,C;f.A=[-G*f.aj,-G*f.dj]+[0]*13;f.B=[0,G*f.am]+[0]*13;f.U=C+[[e[i] if i==j else 0 for i in range(15)] for j in range(15)]
old=json.load(open('recovery1164.json'));P=[tuple(map(F,v)) for v in old['vertices']];V=old['search']['V'];ns=[];J=s.edges(P)
def clip(P,a,b,z):
 out=[]
 for X,Y in zip(P,P[1:]+P[:1]):
  t=a*X[0]+b*X[1]-z;v=a*Y[0]+b*Y[1]-z
  if t<=0:out.append(X)
  if t*v<0:out.append(tuple(x+(y-x)*t/(t-v) for x,y in zip(X,Y)))
 return s.hull(out)
def apply(n):
 global P
 a,b,z=dot(n,f.A),dot(n,f.B),dot(n,m);S=sum(abs(dot(n,c)) for c in f.U)
 if any(abs(a*x+b*y-z)>S for x,y in P):
  P=clip(P,a,b,z+S);P=clip(P,-a,-b,S-z);assert len(P)>=3;ns.append(list(map(str,n)));J.extend([(a,b,z+S),(-a,-b,S-z)])
apply(list(map(int,json.load(open('selective1165.json'))['normal'])))
_,_,inv,_,_=f.maxvol(f.U)
for n in inv:apply(n)
for I in combinations(range(2,15),5):
 I=(0,1)+I;n0=normal([[c[i] for i in I] for c in C[:6]])
 if not n0:continue
 n=[0]*15
 for i,x in zip(I,n0):n[i]=x
 apply(n)
print('section',len(P),'cuts',len(ns), 'widths',[float(max(x[i] for x in P)-min(x[i] for x in P)) for i in range(2)],flush=True)

pts=set()
for (a,b,c),(d,e0,g) in combinations(J,2):
 det=a*e0-b*d
 if not det:continue
 x,y=F(c*e0-b*g,det),F(a*g-c*d,det)
 if all(i*x+j*y<=k for i,j,k in J):pts.add((x,y))
assert set(P)==set(s.hull(pts))
print('independent section PASS',flush=True)
s.P=P;runs=[]
for L,Q in [(10**148,10**96),(10**150,10**97),(10**152,10**98),(10**154,10**99),(10**156,10**99)]:
 res,V=s.search(L,Q,V)
 if res and res['independent_checked'] is not None:
  runs.append(res);print('exact min',res['records'][0] if res['records'] else None,flush=True)
 json.dump(dict(vertices=[[str(x),str(y)] for x,y in P],normals=ns,runs=runs),open('section1166.json','w'))
 if res is None or res['independent_checked'] is None:break
```

## fiber1166.py

SHA256: 0b1db60cbc56eb09232cb4c148e5a66b424ed63f40491532256e27fec351076f

```python
import json
from fractions import Fraction as F
import fiber1154 as f
D=json.load(open('grid1165.json'));G=D['G'];m,e,C=[D[k] for k in ('m','e','cols')];f.m,f.e,f.C=m,e,C;f.A=[-G*f.aj,-G*f.dj]+[0]*13;f.B=[0,G*f.am]+[0]*13;f.U=C+[[e[i] if i==j else 0 for i in range(15)] for j in range(15)]
r=json.load(open('section1166.json'))['runs'];f.lines=r[2]['records'];L=r[2]['L'];f.scale=[[-v*f.K/(2*L**2) for v in f.A],[v*f.H/(2*L) for v in f.B]]
res=[f.solve(False),f.solve(True)];json.dump(res,open('fiber1166.json','w'))
for p in res:
 for a in p['records']:
  if a['kind']!='excluded':continue
  n=list(map(int,a['normal']));q,p0,h=map(int,a['line']);A,B,Z=f.dot(n,f.A),f.dot(n,f.B),f.dot(n,m);d=A*(F(p0,q)-f.r)+B*(F(h,q)-f.u)-Z
  if d<0:A,B,d=-A,-B,-d
  S=sum(abs(f.dot(n,c)) for c in f.U);aa=f.K*max(0,-A)/L**2;bb=f.H*max(0,B)/L
  for k in [1,2,3,5,10,100,10000]:
   rat=d/(S+aa/k**2+bb/k);print('k',k,'ratio',float(rat),flush=True)
   if rat>1:print('CLEAR',k,flush=True);break
```

## sensitivity1166.py

SHA256: 15d42242f3b4890f5eb1b860d9ac3055e5db3c4c7dfeb0fe8cb0c44afa3d3051

```python
import json
from fractions import Fraction as F
import fiber1154 as f
D=json.load(open('grid1165.json'));G=D['G'];m,e,C=[D[k] for k in ('m','e','cols')];f.m,f.C=m,C;f.A=[-G*f.aj,-G*f.dj]+[0]*13;f.B=[0,G*f.am]+[0]*13;f.lines=json.load(open('section1166.json'))['runs'][2]['records'];out={}
for label,ids,k in [('point',[0,1],10),('low',list(range(2,10)),10),('high',list(range(10,15)),10)]+[(str(i),[i],10) for i in range(15)]:
 f.e=[F(x,k) if i in ids else F(x) for i,x in enumerate(e)];f.U=C+[[f.e[i] if i==j else 0 for i in range(15)] for j in range(15)]
 out[label]=f.solve(False);print('diag',label,[(r['kind'],float(F(r.get('ratio',r.get('slack','0'))))) for r in out[label]['records']],flush=True)
json.dump(out,open('sensitivity1166.json','w'))
```

## moment1166.cpp

SHA256: ec02d673faee4694bebd43c2467733bd634e05f41f1bd0868385de0736420a03

```cpp
#include <gmpxx.h>
#include <vector>
#include <iostream>
#include <algorithm>
#include <cassert>
using namespace std;
using Z=mpz_class;
vector<Z> moments(vector<int> av,vector<int> r,int N){
 int A=0;for(size_t i=0;i<r.size();i++) A+=av[i]*r[i];
 vector<vector<int>> st(1);for(int n:r){vector<vector<int>> nx;for(auto a:st)for(int j=0;j<=n;j++){auto b=a;b.push_back(j);nx.push_back(b);}st=nx;}
 auto sm=[](const vector<int>&v){int s=0;for(int x:v)s+=x;return s;}; stable_sort(st.begin(),st.end(),[&](auto&a,auto&b){return sm(a)>sm(b);});
 int sz=st.size();vector<int> ah(sz);vector<vector<pair<int,int>>> up(sz),dn(sz);for(int i=0;i<sz;i++)for(size_t k=0;k<r.size();k++){ah[i]+=av[k]*st[i][k];auto h=st[i];if(h[k]<r[k]){h[k]++;up[i].push_back({r[k]-st[i][k],int(find(st.begin(),st.end(),h)-st.begin())});}h=st[i];if(h[k]){h[k]--;dn[i].push_back({st[i][k],int(find(st.begin(),st.end(),h)-st.begin())});}}
 vector<Z> prev(sz),cur(sz),out;mpz_fac_ui(prev.back().get_mpz_t(),A);for(size_t i=0;i<r.size();i++){Z f;mpz_fac_ui(f.get_mpz_t(),av[i]);for(int j=0;j<r[i];j++)prev.back()/=f;}out.push_back(prev.back());
 for(int j=1;j<=N;j++){long jj=long(j)*(j+A);for(int i=0;i<sz;i++){Z v=0,w=0;for(auto[c,p]:up[i])v+=c*cur[p];for(auto[c,p]:dn[i])w+=c*prev[p];v+=jj*w;assert(mpz_divisible_ui_p(v.get_mpz_t(),j+ah[i]));mpz_divexact_ui(cur[i].get_mpz_t(),v.get_mpz_t(),j+ah[i]);}out.push_back(cur.back());swap(cur,prev);}return out;
}
Z beta(const vector<Z>&m,int k,int q){Z acc=0,c=1,v;for(int j=0;j<=k;j++){v=m[j];if(q){v*=q;assert(mpz_divisible_ui_p(v.get_mpz_t(),j+q+1));mpz_divexact_ui(v.get_mpz_t(),v.get_mpz_t(),j+q+1);}acc*=36;if(j%2)acc-=c*v;else acc+=c*v;if(j<k){c*=k-j;assert(mpz_divisible_ui_p(c.get_mpz_t(),j+1));mpz_divexact_ui(c.get_mpz_t(),c.get_mpz_t(),j+1);}}Z den,H;mpz_ui_pow_ui(den.get_mpz_t(),36,k);den*=q?q:1;mpz_ui_pow_ui(H.get_mpz_t(),10,165);acc*=H;mpz_fdiv_q(v.get_mpz_t(),acc.get_mpz_t(),den.get_mpz_t());return v;}
int main(){auto m=moments({0},{6},11200);cout<<beta(m,11200,0)<<endl;}
```

## refine1166.py

SHA256: ce03c8738a2bf5f018875763ad48834baafa08e0c862e7c873542853011b9dba

```python
import json
from fractions import Fraction as F
import fiber1154 as f
D=json.load(open('grid1165.json'));G=D['G'];m,e,C=[D[k] for k in ('m','e','cols')];row=next(r for r in json.load(open('grid1163.json'))['rows'] if r['i']==7);assert row['k']==11200 and row['channel']==0
old=int(row['raw']);new=int(open('moment1166.txt').read());assert new//10**15==old
shift=G*(F(2*old+1,2*10**150)-F(2*new+1,2*10**165));payment=G*(F(1,2*10**150)-F(1,2*10**165));assert shift.denominator==payment.denominator==1
old_e=e[7];m[7]+=int(shift);e[7]-=int(payment);assert e[7]>0
f.m,f.e,f.C=m,e,C;f.A=[-G*f.aj,-G*f.dj]+[0]*13;f.B=[0,G*f.am]+[0]*13;f.U=C+[[e[i] if i==j else 0 for i in range(15)] for j in range(15)]
runs=json.load(open('section1166.json'))['runs'];n=list(map(int,json.load(open('sensitivity1166.json'))['7']['records'][0]['normal']));a,b,z=f.dot(n,f.A),f.dot(n,f.B),f.dot(n,m);S=sum(abs(f.dot(n,c)) for c in f.U);out=[]
for run in runs[2:]:
 L=run['L'];ratios=[];remain=[]
 for q,p,h in run['records']:
  d=a*(F(p,q)-f.r)+b*(F(h,q)-f.u)-z;aa,bb=(a,b) if d>=0 else(-a,-b);R=abs(d)/(S+f.K*max(0,-aa)/L**2+f.H*max(0,bb)/L);ratios.append(str(R))
  if R<=1:remain.append([q,p,h])
 print('L Q',L,run['Q'],'remain',len(remain),'minratio',float(min(map(F,ratios))),flush=True);out.append(dict(L=L,Q=run['Q'],ratios=ratios,remaining=remain))
print('raw old',old,'new',new,'shift',shift,'radii',old_e,e[7],'gain',float(F(old_e,e[7])),flush=True)
json.dump(dict(raw_old=str(old),raw_new=str(new),center_shift=str(shift),old_radius=old_e,new_radius=e[7],normal=list(map(str,n)),runs=out),open('refine1166.json','w'));json.dump(dict(G=G,m=m,e=e,cols=C),open('grid1166.json','w'))
```

## classify1166.py

SHA256: b54c82a6d31da0b23e9bda948a42ff8d88f7039baeb4c361a0419d55cc31eaae

```python
import json
from fractions import Fraction as F
import fiber1154 as f
D=json.load(open('grid1166.json'));G=D['G'];m,e,C=[D[k] for k in ('m','e','cols')];f.m,f.e,f.C=m,e,C;f.A=[-G*f.aj,-G*f.dj]+[0]*13;f.B=[0,G*f.am]+[0]*13;f.U=C+[[e[i] if i==j else 0 for i in range(15)] for j in range(15)]
R=json.load(open('refine1166.json'));run=R['runs'][1];L=run['L'];f.lines=run['remaining'];f.scale=[[-v*f.K/(2*L**2) for v in f.A],[v*f.H/(2*L) for v in f.B]]
res=[f.solve(False),f.solve(True)];print('summary',[(x['signed'],[(r['line'][0],r['kind'],float(F(r.get('slack',r.get('ratio','0'))))) for r in x['records']]) for x in res],flush=True)
# Every excluded normal from either model is tested against signed supports at L.
ns=[list(map(int,R['normal']))]+[list(map(int,r['normal'])) for x in res for r in x['records'] if r['kind']=='excluded']
checks=[];remain=[]
for q,p,h in f.lines:
 vals=[]
 for n in ns:
  a,b,z=f.dot(n,f.A),f.dot(n,f.B),f.dot(n,m);d=a*(F(p,q)-f.r)+b*(F(h,q)-f.u)-z;aa,bb=(a,b) if d>=0 else(-a,-b);S=sum(abs(f.dot(n,c)) for c in f.U);vals.append(abs(d)/(S+f.K*max(0,-aa)/L**2+f.H*max(0,bb)/L))
 best=max(vals);checks.append(dict(q=q,ratio=str(best),normal_index=vals.index(best)))
 if best<=1:remain.append([q,p,h])
print('survivors',len(remain),'min',remain[0] if remain else None,flush=True)
json.dump(dict(L=L,Q=run['Q'],fibers=res,normals=[list(map(str,n)) for n in ns],checks=checks,remaining=remain),open('classify1166.json','w'))
```

## verify1166.py

SHA256: eaa10c03974749553c88360ba8bc91a1e96aa7f3ec66fecfbfdf8203eb6cc5d2

```python
import json
from fractions import Fraction as F
from math import gcd
import fiber1154 as f
import scale1160 as s
D=json.load(open('grid1166.json'));old=json.load(open('grid1165.json'));G=D['G'];m,e,C=[D[k] for k in ('m','e','cols')];A=[-G*f.aj,-G*f.dj]+[0]*13;B=[0,G*f.am]+[0]*13;U=C+[[e[i] if i==j else 0 for i in range(15)] for j in range(15)]
S=json.load(open('section1166.json'));R=json.load(open('refine1166.json'));T=json.load(open('classify1166.json'));P=[tuple(map(F,v)) for v in S['vertices']];J=s.edges(P);L=T['L'];qstar=775044149852780047630048598648604588653037254304503830184402022880660435466636603914207867184322207
assert D['cols']==old['cols'] and all(m[i]==old['m'][i] and e[i]==old['e'][i] for i in range(15) if i!=7)
assert abs(m[7]-old['m'][7])+e[7]<=old['e'][7]
assert [len(r['records']) for r in S['runs']]==[0,0,1,322,322]
assert min(map(F,R['runs'][0]['ratios']))>24
assert len(R['runs'][1]['remaining'])==9 and len(T['remaining'])==8 and T['remaining'][0][0]==qstar
ns=[list(map(int,n)) for n in T['normals']]
def target(q,p,h):
 x,y=F(p,q)-f.r,F(h,q)-f.u
 return [a*x+b*y-z for a,b,z in zip(A,B,m)]
def ratio(n,line,L):
 d=f.dot(n,target(*line));a,b=f.dot(n,A),f.dot(n,B)
 if d<0:d,a,b=-d,-a,-b
 return d/(sum(abs(f.dot(n,c)) for c in U)+f.K*max(0,-a)/L**2+f.H*max(0,b)/L)
all_lines=S['runs'][3]['records'];remaining=[]
for line in all_lines:
 if max(ratio(n,line,L) for n in ns)<=1:remaining.append(line)
assert remaining==T['remaining']
zero=[];in_p=[]
for r in T['fibers'][0]['records']:
 if r['kind']!='feasible':continue
 line=list(map(int,r['line']));z=list(map(F,r['z']));v=target(*line)
 assert len(z)==27 and all(abs(x)<=1 for x in z)
 assert all(sum(z[j]*U[j][i] for j in range(27))==v[i] for i in range(15))
 assert 1-max(map(abs,z))==F(r['slack'])
 zero.append(line)
 q,p,h=line;x,y=F(p,q)-f.r,F(h,q)-f.u
 if all(a*x+b*y<=c for a,b,c in J):in_p.append(line)
assert zero==remaining
print('Exact verification: 322 candidates, 314 excluded, 8 zero-scale witnesses; zero witnesses also in frozen auxiliary section:',len(in_p))
print('qstar',qstar,'min slack',float(min(F(r['slack']) for r in T['fibers'][0]['records'] if r['kind']=='feasible')))
assert in_p==remaining
```
