"""Exact final-grid outer cover; inherits frozen external auxiliary model."""
from advance1216 import *
D1=json.load(open('grid1217c.json'));m1,e1,C1=[D1[k] for k in ('m','e','cols')];U1=C1+[[e1[i] if i==j else 0 for i in range(15)] for j in range(15)]
piv=[1,0,14,15,16,4,3,2,20,21,22,5,24,25,26];I=inv([U1[j] for j in piv])
assert sha256(Path('grid1217c.json').read_bytes()).hexdigest()=='e5c18320185788492521640f0d85f1550ea4735be285b4382e37e04d125cd578'
scale=F(D1['G'],M.G);assert scale==10**4
A,B,a,b=[[x*scale for x in c] for c in (A,B,a,b)]
w=[0]*15;w[2]=77703923901;w[8]=-180982704576;w[12]=-125630557647
new=[primitive([dot(w,c) for c in zip(*I)])];ns=sorted(set(ns+new))
M.Jall=[]
for n0 in ns:
 for s in (1,-1):
  n=[s*x for x in n0];x,y=dot(n,A),dot(n,B);M.Jall.append((x,y,x*r+y*u+dot(n,m1)+sum(abs(dot(n,c)) for c in U1),max(0,dot(n,a)),max(0,dot(n,b))))
print('normals',len(ns)*2,'final candidate normals',len(new),flush=True)
if __name__=="__main__":
 results=[]
 for Q,T in [(10**132,10**18),(10**132,10**19),(10**133,10**19),(10**133,0)]:
  P,J=M.polygon(F(T));active=[(x,y,z) for x,y,z in J if any(x*p+y*q==z for p,q in P)];assert len(P)>=3 and all(any(x*aa[0]+y*aa[1]==z==x*bb[0]+y*bb[1] for x,y,z in active) for aa,bb in zip(P,P[1:]+P[:1]))
  box=[]
  for c,x,y in V:
   vals=[c+x*p+y*q for p,q in P];box.append((ceil(Q*min(0,*vals)),floor(Q*max(0,*vals))))
  axes=sorted(range(3),key=lambda i:box[i][1]-box[i][0]);print('START',len(str(Q))-1,T,'width',[h-l for l,h in box],flush=True)
  rows,b1=M.enum(P,active,V,W,Q,axes[0]);other,b2=M.enum(P,active,V,W,Q,axes[1]);assert rows==other and b1==b2==box and len(set(rows))==len(rows)
  # Necessary constraints: clipping yields exact outer polygon; edge constraints give full bounding region. Verify all retained rows against all signed constraints when small.
  prim=[z for z in rows if gcd(*z)==1];assert all(0<z[0]<=Q for z in rows)
  assert all(x*p+y*h<=z*q for q,p,h in rows for x,y,z in active)
  for aa,bb in zip(P,P[1:]+P[:1]):
   ds=[(bb[0]-aa[0])*(cc[1]-aa[1])-(bb[1]-aa[1])*(cc[0]-aa[0]) for cc in P];assert any(ds) and (min(ds)>=0 or max(ds)<=0)
  print('DONE',len(str(Q))-1,T,'vertices',len(P),'active',len(active),'all',len(rows),'primitive',len(prim),'min',prim[0][0] if prim else None,flush=True)
  results.append(dict(Q=Q,T=T,vertices=len(P),active=len(active),box=box,points=len(rows),rows=prim));json.dump(results,open('advance1218.json','w'))
