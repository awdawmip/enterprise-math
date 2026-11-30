from advance1207 import *
D1=json.load(open('grid1208.json'));s=D1['G']//G;assert s*G==D1['G'];m1,e1,C1=[D1[k] for k in ('m','e','cols')]
assert all(abs(m1[i]-s*m[i])+sum(abs(c[i]-s*d[i]) for c,d in zip(C1,C))+e1[i]<=s*e[i] for i in range(15))
assert all(m1[i]==s*m[i] and e1[i]==s*e[i] and all(c[i]==s*d[i] for c,d in zip(C1,C)) for i in range(15) if i not in (7,11))
U1=C1+[[e1[i] if i==j else 0 for i in range(15)] for j in range(15)]
N=inv([c[:12] for c in C1]);P1=[]
for k in range(12,15):P1.append(primitive([-sum(C1[j][k]*N[j][i] for j in range(12)) for i in range(12)]+[F(int(k==j)) for j in range(12,15)]))
V0=list(zip(*P1));ns1=sorted(set(n for j,k in combinations(range(15),2) if (n:=primitive(cross(V0[j],V0[k]))) is not None));full1=[primitive([sum(n[j]*P1[j][k] for j in range(3)) for k in range(15)]) for n in ns1];assert all(dot(n,c)==0 for n in full1 for c in C1)
Z1=inv([U1[j] for j in [5,0,3,15,16,4,1,19,20,21,22,23,2,25,26]])
T=F(3551108880272);rows=json.load(open('sweep1207.json'))[-1]['rows'];out=[]
for q,p,h in rows:
 v0=[s*aa*(F(p,q)-r)+s*bb*(F(h,q)-u)-mm for aa,bb,mm in zip(A,B,m1)];best=None
 for n in full1+ns+[primitive(n) for n in Z1]:
  if not n:continue
  for sg in (1,-1):
   n0=[sg*x for x in n];lhs=dot(n0,v0);cost=sum(abs(dot(n0,c)) for c in U1)+s*max(0,dot(n0,a))/T**2+s*max(0,dot(n0,b))/T
   if cost>0 and (best is None or lhs/cost>best[0]):best=(lhs/cost,n0)
 print('best ratio',float(best[0]),flush=True);out.append(dict(row=[q,p,h],ratio=str(best[0]),normal=best[1]));
json.dump(out,open('clear1208.json','w'));assert all(F(x['ratio'])>1 for x in out)
