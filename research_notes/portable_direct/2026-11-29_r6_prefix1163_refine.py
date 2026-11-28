from pathlib import Path
from fractions import Fraction as F
from math import floor,ceil
import json
import fiber1154 as f
src=Path('replay_9600_n300_gmp.py').read_text().split('def moments(a,N):')[0]
assert src.count('N=300')==1
exec(src.replace('N=300','N=400'))
import fiber1154 as f
R=F(121,100); root=F(11,10); w=1-R/36; J=10**170; IGRID=10**285
# integral x^(half/2+n)*(1-x/36)^k from 0 to R
def integR(k,half,degree,R=R,root=root):
 w=1-R/36; b=root**(half+2); l,u=floor(IGRID*b),ceil(IGRID*b)
 v0,v1=floor(IGRID*b*F(2,half+2)),ceil(IGRID*b*F(2,half+2))
 for j in range(1,k+1):
  l,u=floor(l*w),ceil(u*w); d=half+2*j+2
  v0,v1=(2*(j*v0+l))//d,-((-2*(j*v1+u))//d)
 l,u=floor(l*w),ceil(u*w);out=[(v0,v1)]
 for n in range(degree):
  d=half+2*n+2; den=d+2*k+2
  v0,v1=36*(d*v0-2*u)//den,-((-36*(d*v1-2*l))//den)
  assert 0<v0<=v1;out.append((v0,v1)); l,u=floor(l*R),ceil(u*R)
 return out
for h in (0,1):
 for k in (0,1,3,8):
  for n,(l,u) in enumerate(integR(k,h,5)):
   z=sum((-1)**j*F(comb(k,j),36**j)*root**(h+2*n+2*j+2)*F(2,h+2*n+2*j+2) for j in range(k+1))
   assert l<=IGRID*z<=u
# For n>N, norm(v_n)<=T, norm(V)=4. h recurrence uses z_n,z_(n-1).
tails=sum(64*T*root**int(2*a)*(R/2)**(N+1)/(1-R/2) for a,z,h,err,T in basis)
assert tails*R**3 < F(1,10**160),float(tails*R**3)
print('tail bound',float(tails*R**3),flush=True)
D=json.load(open('grid1161.json'));G=D['G'];assert G==10**170
m,e,C=[D[k] for k in ('m','e','cols')]
pkt=json.load(open('anchor_compact.json'));cc=[F(int(x),10**120) for x in pkt['center']];W=[[F(int(x),10**140) for x in row] for row in pkt['weighted_columns_rows']];dr=[F(int(x),10**140) for x in pkt['rounding_radii']]
assert max(abs(cc[i])+sum(map(abs,W[i]))+dr[i] for i in range(6))<1
raw=json.load(open('refine1148.json'))['rows']; oldrows=sum([json.load(open(p)) for p in ['radial1146_low.json','coupled1146.json','radial1146_high.json','extra_radial1144_tight.json','extra_coupled1144_tight.json']],[])
assert len(raw)==len(oldrows)==13
rows=[]
for i,(rec,rr) in enumerate(zip(oldrows,raw),2):
 if i>=10:break
 k,j=rr['k'],rr['channel'];v=int(rr['raw']); assert (k,j)==(rec['k'],rec.get('channel',0))
 ints={h:integR(k,h,N+5) for h in (0,1)}
 def down(c,iv):
  x,y=sorted(F(t,IGRID)*c for t in iv);a,b=floor(J*x),floor(J*y);assert a==b;return F(a,J)
 row=[]
 for a,z,h,err,T in basis:
  off=int(a);half=int(2*(a-off));row.append(sum(down(c[0] if not j else c,ints[half][off+n+bool(j)]) for n,c in enumerate(z if not j else h[j-1])))
 row += [F(0)]*2
 if j:row[3+j]=down(F(1),ints[0][j])
 center=f.dot(row,cc)-F(2*v+1,2*10**150);cols=[sum(row[t]*W[t][l] for t in range(6)) for l in range(6)]+[row[t]*dr[t] for t in range(6)]
 tail=(F(6**(j+1),j+1) if j else F(1))*w**k
 err=tail+F(1,2*10**150)+tails*R**(1+bool(j))+F(4*(N+1)+1,J)
 old=e[i];m[i]=floor(center*G);e[i]=ceil(err*G)+13
 for col,x in zip(C,cols):col[i]=floor(x*G)
 print('row',i,k,j,'radius',float(F(e[i],G)),'improvement',float(F(old,e[i])),flush=True)
 rows.append(dict(i=i,k=k,channel=j,row=list(map(str,row)),radius=e[i],old_radius=old,raw=str(v)))
json.dump(dict(G=G,m=m,e=e,cols=C,rows=rows,R=str(R)),open('grid1163.json','w'))
f.m,f.e,f.C=m,e,C;f.A=[-G*f.aj,-G*f.dj]+[0]*13;f.B=[0,G*f.am]+[0]*13;f.U=C+[[e[i] if i==j else 0 for i in range(15)] for j in range(15)]
prior=json.load(open('verify1162.json'));f.lines=[list(map(int,r['line'])) for r in prior['fibers']['records']]; L=10**152
f.scale=[[-a*f.K/(2*L**2) for a in f.A],[b*f.H/(2*L) for b in f.B]]
results=f.solve(True)
json.dump(results,open('fiber1163.json','w'))
print('RESULTS', {k:sum(r['kind']==k for r in results['records']) for k in ('excluded','feasible','unresolved')},flush=True)
