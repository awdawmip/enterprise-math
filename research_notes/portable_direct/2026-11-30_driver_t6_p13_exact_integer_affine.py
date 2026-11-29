from fractions import Fraction as F
from sympy import Matrix
from math import lcm
from itertools import combinations
import json,sys,time
p=13; B=2331; n=p-1
U=[[int(i==j) for j in range(n)] for i in range(n)]
for k in range(1,7):
 for j in range(1,k+1):
  m=p**j; a=[pow(s,-k,m) for s in range(1,p)]
  t=[sum(x*y for x,y in zip(u,a))%m for u in U]
  assert all(v%(m//p)==0 for v in t)
  t=[v//(m//p) for v in t]
  if not any(t):continue
  i=next(i for i,v in enumerate(t) if v); pivot=U[i][:]
  for h in range(n):
   if h!=i:U[h]=[x-(t[h]*pow(t[i],-1,p)%p)*y for x,y in zip(U[h],pivot)]
  U[i]=[p*x for x in pivot]
w=[p*a-1 for a in range(1,p)]
W=Matrix([[a*b for a,b in zip(u,w)] for u in U]).lll(delta=F(3,4))
U=[[int(W[i,j])//w[j] for j in range(n)] for i in range(n)]
assert all(int(W[i,j])==U[i][j]*w[j] for i in range(n) for j in range(n))
assert abs(Matrix(U).det())==p**21
for k in range(1,7):
 m=p**k;assert all(sum(a*pow(s,-k,m) for s,a in enumerate(row,1))%m==0 for row in U)
G=[[sum(a*b*c*c for a,b,c in zip(u,v,w)) for v in U] for u in U];D=[];mu=[[F(0)]*n for _ in U]
for i in range(n):
 for j in range(i):mu[i][j]=(G[i][j]-sum(mu[i][k]*mu[j][k]*D[k] for k in range(j)))/D[j]
 D.append(F(G[i][i])-sum(mu[i][k]**2*D[k] for k in range(i)))
assert min(D)>2*B*B
I=Matrix(U).inv(); M=p**6
A=[[pow(s,-k,M) for s in range(1,7)]+[int(k-1==j) for j in range(6)] for k in range(1,7)]
for i in range(6):
 j=next(j for j in range(i,6) if A[j][i]%p); A[i],A[j]=A[j],A[i]; v=pow(A[i][i],-1,M); A[i]=[x*v%M for x in A[i]]
 for j in range(6):
  if i!=j:
   v=A[j][i]; A[j]=[(x-v*y)%M for x,y in zip(A[j],A[i])]
Z=[row[6:] for row in A];C={}
for a in range(p+1,(B+1)//p+1):
 if a%p==0:continue
 t=[pow(a,-k,M) for k in range(1,7)];u=[sum(z*v for z,v in zip(row,t))%M for row in Z]+[0]*(n-6)
 assert all(sum(u[s-1]*pow(s,-k,M) for s in range(1,p))%M==t[k-1] for k in range(1,7))
 C[a]=[F(sum(u[i]*I[i,j] for i in range(n)))%1 for j in range(n)]
# Exact integer scaling, no rounding: z_i=zi/L, h_i=hi/H, squared norm=integer/K.
L=lcm(*(x.denominator for c in C.values() for x in c)); T=lcm(*(v.denominator for row in mu for v in row)); H=L*T
E=lcm(*(v.denominator for v in D));K=E*H*H
ci={a:tuple(int(x*L) for x in c) for a,c in C.items()}; mi=[[int(x*T) for x in row] for row in mu];di=[int(x*E) for x in D]
assert all(F(ci[a][j],L)==x for a,c in C.items() for j,x in enumerate(c))
assert all(F(mi[i][j],T)==x for i,row in enumerate(mu) for j,x in enumerate(row))
assert all(F(x,E)==d for x,d in zip(di,D))
print(json.dumps({'det':p**21,'min_D_floor':int(min(D)),'radius':2*B*B,'scale_bits':[L.bit_length(),T.bit_length(),E.bit_length(),K.bit_length()]}),flush=True)
def gen(q,lo=p+1,cost=0):
 if not q:yield ();return
 for a in range(lo,p*(q+1)):
  if a%p and cost+p*a-1<=B:
   for v in gen(q-a//p,a,cost+p*a-1):yield (a,)+v
def roster(q):
 R=[]
 for x in gen(q):
  m=sum(p*a-1 for a in x); sig=tuple(sum(ci[a][j] for a in x)%L for j in range(n)); mask=sum(1<<a for a in set(x)); R.append((x,m,sig,mask))
 assert len({r[0] for r in R})==len(R)
 return R
# Independent mass-budget DP for each roster. Iteration over atom types yields unique multisets.
def dp_counts(Q):
 dp=[{} for _ in range(Q+1)];dp[0][0]=1
 for a in range(p+1,(B+1)//p+1):
  if a%p==0:continue
  q=a//p;m=p*a-1
  for j in range(q,Q+1):
   for v,count in dp[j-q].items():
    if v+m<=B:dp[j][v+m]=dp[j].get(v+m,0)+count
 return [sum(d.values()) for d in dp]
def solve(A,Bb):
 x,m,s,_=A;y,mb,t,_=Bb;rad=((B-m)**2+(B-mb)**2)*K
 c=[(v-u)%L for u,v in zip(s,t)];z=[0]*n;nodes=0;leaves=[]
 def go(i,spent):
  nonlocal nodes
  if i<0:
   u=[sum(z[j]*U[j][a] for j in range(n)) for a in range(n)];assert all(v%L==0 for v in u);u=[v//L for v in u]
   for k in range(1,7):
    mod=p**k;assert (sum(v*pow(a,-k,mod) for a,v in enumerate(u,1))+sum(pow(a,-k,mod) for a in x)-sum(pow(a,-k,mod) for a in y))%mod==0
   assert spent==K*sum((v*b)**2 for v,b in zip(u,w))
   pos=m+sum(max(v,0)*b for v,b in zip(u,w));neg=mb+sum(max(-v,0)*b for v,b in zip(u,w));leaves.append({'A':x,'B':y,'u':u,'mass':[pos,neg],'admissible':max(pos,neg)<=B});return
  nodes+=1;h=c[i]*T+sum(z[j]*mi[j][i] for j in range(i+1,n));f=(-h)//H
  # D_i > original radius, so every admissible integer t has |h/H+t|<1.
  for t0 in (f,f+1):
   new=spent+di[i]*(h+t0*H)**2
   if new<=rad:z[i]=c[i]+t0*L;go(i-1,new)
 go(n-1,0);return nodes,leaves
Q=int(sys.argv[1]) if len(sys.argv)>1 else 6
R=[roster(q) for q in range(Q+1)];counts=list(map(len,R));assert counts==dp_counts(Q)
print(json.dumps({'rosters':counts,'Q':Q}),flush=True)
for a in range(Q//2+1):
 b=Q-a;count=nodes=0;leaves=[];st=time.monotonic()
 pairs=combinations(R[a],2) if a==b else ((x,y) for x in R[a] for y in R[b])
 for x,y in pairs:
  if x[3]&y[3]:continue
  count+=1;nn,ll=solve(x,y);nodes+=nn;leaves+=ll
 print(json.dumps({'split':[a,b],'pairs':count,'nodes':nodes,'leaves':leaves,'seconds':time.monotonic()-st}),flush=True)
