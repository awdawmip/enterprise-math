from fractions import Fraction as F
from sympy import Matrix
from math import lcm
from itertools import combinations_with_replacement
import json, time
p=13; B=2331; n=12
U=[[int(i==j) for j in range(n)] for i in range(n)]
for k in range(1,7):
 for j in range(1,k+1):
  m=p**j; a=[pow(s,-k,m) for s in range(1,p)]; t=[sum(x*y for x,y in zip(u,a))%m for u in U]; assert all(v%(m//p)==0 for v in t); t=[v//(m//p) for v in t]
  if not any(t):continue
  i=next(i for i,v in enumerate(t) if v); pivot=U[i][:]
  for h in range(n):
   if h!=i:U[h]=[x-(t[h]*pow(t[i],-1,p)%p)*y for x,y in zip(U[h],pivot)]
  U[i]=[p*x for x in pivot]
w=[p*a-1 for a in range(1,p)]
W=Matrix([[a*b for a,b in zip(u,w)] for u in U]).lll(delta=F(3,4));U=[[int(W[i,j])//w[j] for j in range(n)] for i in range(n)]
assert all(int(W[i,j])==U[i][j]*w[j] for i in range(n) for j in range(n));assert abs(Matrix(U).det())==p**21
for k in range(1,7):
 m=p**k;assert all(sum(a*pow(s,-k,m) for s,a in enumerate(row,1))%m==0 for row in U)
G=[[sum(a*b*c*c for a,b,c in zip(u,v,w)) for v in U] for u in U];D=[];mu=[[F(0)]*n for _ in U]
for i in range(n):
 for j in range(i):mu[i][j]=(G[i][j]-sum(mu[i][k]*mu[j][k]*D[k] for k in range(j)))/D[j]
 D.append(F(G[i][i])-sum(mu[i][k]**2*D[k] for k in range(i)))
assert min(D)>2*B*B
I=Matrix(U).inv();M=p**6;A=[[pow(s,-k,M) for s in range(1,7)]+[int(k-1==j) for j in range(6)] for k in range(1,7)]
for i in range(6):
 j=next(j for j in range(i,6) if A[j][i]%p);A[i],A[j]=A[j],A[i];v=pow(A[i][i],-1,M);A[i]=[x*v%M for x in A[i]]
 for j in range(6):
  if i!=j:
   v=A[j][i];A[j]=[(x-v*y)%M for x,y in zip(A[j],A[i])]
Z=[row[6:] for row in A];C={}
for a in range(14,39):
 if a%13==0:continue
 t=[pow(a,-k,M) for k in range(1,7)];u=[sum(z*v for z,v in zip(row,t))%M for row in Z]+[0]*6
 assert all(sum(u[s-1]*pow(s,-k,M) for s in range(1,p))%M==t[k-1] for k in range(1,7))
 C[a]=[F(sum(u[i]*I[i,j] for i in range(n)))%1 for j in range(n)]
L=lcm(*(x.denominator for c in C.values() for x in c));T=lcm(*(v.denominator for row in mu for v in row));H=L*T;E=lcm(*(v.denominator for v in D));K=E*H*H
ci={a:tuple(int(x*L) for x in c) for a,c in C.items()};mi=[[int(x*T) for x in row] for row in mu];di=[int(x*E) for x in D]
assert all(F(ci[a][j],L)==x for a,c in C.items() for j,x in enumerate(c));assert all(F(mi[i][j],T)==x for i,row in enumerate(mu) for j,x in enumerate(row));assert all(F(x,E)==d for x,d in zip(di,D))
print(json.dumps({'det':p**21,'min_D_floor':int(min(D)),'radius':2*B*B,'scale_bits':[L.bit_length(),T.bit_length(),E.bit_length(),K.bit_length()]}),flush=True)
# Reuse previous integer GS recursion, only missing length-seven partition 1^6,2.
# Filter by exact final coordinate, not an additional heuristic.
raw=can=over=nodes=eligible=passed=0;leaves=[];z=[0]*n;st=time.monotonic()
for aa in combinations_with_replacement(range(14,26),6):
 mask=set(aa);mass0=sum(13*a-1 for a in aa);s0=[sum(ci[a][j] for a in aa)%L for j in range(n)]
 for b in range(27,39):
  y=aa+(b,);mb=mass0+13*b-1;t=[(s0[j]+ci[b][j])%L for j in range(n)];raw+=12;can+=len(mask)
  if mb>B:over+=12-len(mask);continue
  for a in range(14,26):
   if a in mask:continue
   eligible+=1;m=13*a-1;rad=((B-m)**2+(B-mb)**2)*K;s=ci[a];last=(t[-1]-s[-1])%L;h=last*T;f=(-h)//H;nodes+=1
   opts=[(v,di[-1]*(h+v*H)**2) for v in (f,f+1)];opts=[(v,cost) for v,cost in opts if cost<=rad]
   if not opts:continue
   passed+=1;c=[(v-u)%L for u,v in zip(s,t)]
   def go(i,spent):
    global nodes
    if i<0:
     u=[sum(z[j]*U[j][k] for j in range(n)) for k in range(n)];assert all(v%L==0 for v in u);u=[v//L for v in u]
     for k in range(1,7):
      mod=p**k;assert (sum(v*pow(r,-k,mod) for r,v in enumerate(u,1))+pow(a,-k,mod)-sum(pow(r,-k,mod) for r in y))%mod==0
     assert spent==K*sum((v*b0)**2 for v,b0 in zip(u,w));pos=m+sum(max(v,0)*b0 for v,b0 in zip(u,w));neg=mb+sum(max(-v,0)*b0 for v,b0 in zip(u,w));leaves.append({'A':[a],'B':y,'u':u,'mass':[pos,neg],'admissible':max(pos,neg)<=B});return
    nodes+=1;h=c[i]*T+sum(z[j]*mi[j][i] for j in range(i+1,n));f=(-h)//H
    for v in (f,f+1):
     new=spent+di[i]*(h+v*H)**2
     if new<=rad:z[i]=c[i]+v*L;go(i-1,new)
   for v,cost in opts:z[-1]=last+v*L;go(n-2,cost)
assert (raw,can,over,eligible)==(1782144,628992,1734,1151418)
print(json.dumps({'raw':raw,'common':can,'over':over,'eligible':eligible,'first_coordinate_pass':passed,'nodes':nodes,'leaves':leaves,'seconds':time.monotonic()-st}),flush=True)
