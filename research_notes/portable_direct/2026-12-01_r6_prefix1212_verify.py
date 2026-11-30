"""Exact PREFIX-1212 replay, using frozen PREFIX-1211 evidence directory."""
from advance1209 import *
import advance1209 as old
D1=json.load(open('grid1211.json')); assert D1['G']==G
assert sha256(Path('grid1211.json').read_bytes()).hexdigest()=='c5b43090841cc9385b1547067f9d264067dcf001aa19fcf461e785e52348dd3b'
m1,e1,C1=[D1[k] for k in ('m','e','cols')]
assert all(abs(m1[i]-m[i])+sum(abs(c[i]-d[i]) for c,d in zip(C1,C))+e1[i]<=e[i] for i in range(15))
U1=C1+[[e1[i] if i==j else 0 for i in range(15)] for j in range(15)]
N1=inv([c[:12] for c in C1]); P1=[]
for k in range(12,15):
 P1.append(primitive([-sum(C1[j][k]*N1[j][i] for j in range(12)) for i in range(12)]+[F(int(k==j)) for j in range(12,15)]))
V0=list(zip(*P1)); nn=sorted(set(n for j,k in combinations(range(15),2) if (n:=primitive(cross(V0[j],V0[k]))) is not None))
full1=[primitive([sum(n[j]*P1[j][k] for j in range(3)) for k in range(15)]) for n in nn]; assert all(dot(n,c)==0 for n in full1 for c in C1)
Z1=inv([U1[j] for j in [5,0,3,15,16,4,1,19,20,21,22,23,2,25,26]])
ns1=sorted(set(primitive(n) for n in ns+full1+Z1)); assert len(ns1)==230

def support(n):
 x,y=dot(n,A),dot(n,B)
 return (x,y,x*r+y*u+dot(n,m1)+sum(abs(dot(n,c)) for c in U1),max(0,dot(n,a)),max(0,dot(n,b)))
old.Jall=[support([sg*x for x in n]) for n in ns1 for sg in (1,-1)]
R=json.load(open('chart1209.json'))[-1]; V,W=R['V'],R['W']; assert all(dot(v,w)==int(i==j) for i,v in enumerate(V) for j,w in enumerate(zip(*W)))
def complete(Q,T):
 P,J=polygon(F(T)); assert len(P)>=3
 active=[(x,y,z) for x,y,z in J if any(x*p+y*q==z for p,q in P)]
 orient=[]
 for l,k in zip(P,P[1:]+P[:1]):
  assert l!=k and any(x*l[0]+y*l[1]==z==x*k[0]+y*k[1] for x,y,z in active)
  ds=[(k[0]-l[0])*(c[1]-l[1])-(k[1]-l[1])*(c[0]-l[0]) for c in P]; assert all(d>=0 for d in ds) or all(d<=0 for d in ds); assert any(ds); orient.append(1 if max(ds)>0 else -1)
 assert len(set(orient))==1
 rows,box=enum(P,active,V,W,Q,0); other,b2=enum(P,active,V,W,Q,1); assert rows==other and box==b2 and len(set(rows))==len(rows)
 assert all(0<q<=Q for q,p,h in rows)
 prim=[z for z in rows if gcd(*z)==1]
 print('Q=10^'+str(len(str(Q))-1),'T=',T,'vertices=',len(P),'all=',len(rows),'primitive=',len(prim),flush=True)
 return rows,prim
assert not complete(10**129,10**13)[0]
rows,prim=complete(10**130,10**15); assert len(rows)==51 and len(prim)==42
piv=[1,0,14,15,16,4,3,2,20,21,22,5,24,25,26]; I=inv([U1[j] for j in piv]); w=[0,0,0,0,0,0,0,0,395250078771,0,0,0,77806710631,0,0]
n=[sum(w[j]*I[j][k] for j in range(15)) for k in range(15)]
rs=sum(abs(dot(n,c)) for c in U1); assert rs>0
ratios=[]
for q,p,h in prim:
 v0=[aa*(F(p,q)-r)+bb*(F(h,q)-u)-mm for aa,bb,mm in zip(A,B,m1)]; lhs=dot(n,v0); sg=1 if lhs>0 else -1; d=abs(lhs)-rs
 ca=max(0,sg*dot(n,a)); cb=max(0,sg*dot(n,b)); T=10**15
 assert d*T*T>ca+cb*T and abs(lhs)/rs>F(27,10); ratios.append(abs(lhs)/rs)
print('PASS 42/42 same signed dual; minimum zero-scale ratio',float(min(ratios)))
old.Jall += [support([sg*x for x in n]) for sg in (1,-1)]
assert not complete(10**130,10**15)[0]
a0,a1=complete(10**130,10**14); assert len(a0)==4 and len(a1)==3
b0,b1=complete(10**131,10**17); c0,c1=complete(10**131,0); assert len(b0)==402 and len(b1)==342 and b0==c0 and b1==c1
print('PASS exact auxiliary clearance q>10^130 at L>=10^197; q>10^129 at L>=10^195')
print('Q=10^131 first outer candidate',b1[0][0])
