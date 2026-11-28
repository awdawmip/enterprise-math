# Reproduce the saturation certificate without floating-point LP.
from fractions import Fraction as F
import json
import fiber1154 as f
import scale1160 as s
D=json.load(open('grid1168.json')); G=D['G']; m,e,C=[D[k] for k in ('m','e','cols')]; f.m,f.e,f.C=m,e,C
A=[-G*f.aj,-G*f.dj]+[0]*13; B=[0,G*f.am]+[0]*13
U=C+[[e[i] if i==j else 0 for i in range(15)] for j in range(15)]
J=json.load(open('section1169.json')); R=J['runs'][1]; L=R['L']; lines=R['records']; assert len(lines)==95
P=[tuple(map(F,v)) for v in J['vertices']]; edges=s.edges(P)
V={
79:[954347744230,954347744230,954347744230,-954347744230,-954347744230,-954347744230,954347744230,-954347744230,-193890618209,954347744230,-954347744230,954347744230],
20:[948456683996,948456683996,948456683996,-948456683996,-948456683996,-948456683996,948456683996,-948456683996,-193783467424,948456683996,-948456683996,948456683996],
84:[995467999018,995467999018,995467999018,-995467999018,-995467999018,-995467999018,995467999018,598822514254,-678604349542,995467999018,995467999018,-995467999018],
0:[0,987144345382,0,0,-987144345382,-987144345382,987144345382,987144345382,-987144345382,987144345382,987144345382,-987144345382],
75:[-988486592312,-988486592312,-988486592312,988486592312,-988486592312,-988486592312,-988486592312,988486592312,-158552968135,-988486592312,988486592312,-988486592312],
46:[0,-996523850745,0,0,-996523850745,-996523850745,-996523850745,-996523850745,996523850745,-996523850745,-996523850745,996523850745],
87:[992429572549,992429572549,992429572549,992429572549,-992429572549,-992429572549,-992429572549,-992429572549,650556244267,-992429572549,-992429572549,992429572549],
57:[870846393398,870846393398,870846393398,-870846393398,-870846393398,-870846393398,870846393398,-870846393398,-192371836365,870846393398,-870846393398,870846393398]}
dot=f.dot
piv,free,inv,T,_=f.maxvol(U)
assert piv==[0,13,14,15,16,17,18,21,20,2,3,23,1,4,5]
assert free==[6,7,8,9,10,11,12,19,22,24,25,26]
def xy(line):
 q,p,h=line; return F(p,q)-f.r,F(h,q)-f.u
def target(X):
 x,y=X; return [a*x+b*y-c for a,b,c in zip(A,B,m)]
points=[];slacks=[]
for i,values in V.items():
 X=xy(lines[i]); v=target(X); z=[F(0)]*27
 for j,value in zip(free,values,strict=True):z[j]=F(value,10**12)
 for j,k in enumerate(piv):z[k]=dot(inv[j],v)-sum(T[j][l]*z[l] for l in free)
 assert max(map(abs,z))<=1 and all(dot(z,row)==v[k] for k,row in enumerate(zip(*U)))
 assert all(a*X[0]+b*X[1]<=c for a,b,c in edges)
 points.append(X);slacks.append(1-max(map(abs,z)))
hull=s.hull(points); assert len(hull)==8
H=s.edges(hull); scales=[[-a*f.K/(2*L**2) for a in A],[b*f.H/(2*L) for b in B]]
_,_,normals,_,_=f.maxvol(U+scales)
normals=[[123198910825*a-83386360874*b for a,b in zip(normals[7],normals[11])]]
# Precompute exact support and orientation for both signs.
checks=[]
for i,n in enumerate(normals):
 for sign in (-1,1):
  n0=[sign*v for v in n]; a,b,c=dot(n0,A),dot(n0,B),dot(n0,m)
  support=sum(abs(dot(n0,u)) for u in U)+f.K*max(0,-a)/L**2+f.H*max(0,b)/L
  checks.append((i,sign,a,b,c,support))
inside=[]; outside=[]; used=set(); ratios=[]
for i,line in enumerate(lines):
 x,y=xy(line)
 if all(a*x+b*y<=c for a,b,c in H):inside.append(i);continue
 rat,k=max(((a*x+b*y-c)/sup,k) for k,(_,_,a,b,c,sup) in enumerate(checks));
 assert rat>1
 outside.append(i);used.add(checks[k][:2]);ratios.append(rat)
assert len(inside)==74 and len(outside)==21
print('compact certificate PASS: 8 vertex fibers cover 74, 21 permanent exclusions')
print('oriented normals',sorted(used),'minimum ratio',float(min(ratios)),'uniform interior slack',float(min(slacks)))
print('first denominator',lines[0][0]); print('excluded indices',outside)
