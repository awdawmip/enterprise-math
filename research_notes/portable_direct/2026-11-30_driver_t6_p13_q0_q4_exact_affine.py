from fractions import Fraction as F
from sympy import Matrix
p=13; B=2331; n=p-1
U=[[int(i==j) for j in range(n)] for i in range(n)]
# each new congruence mod p^k restricted to prior lattice, add one digit at a time
for k in range(1,7):
 for j in range(1,k+1):
  m=p**j; a=[pow(s,-k,m) for s in range(1,p)]
  t=[sum(x*y for x,y in zip(u,a))%m for u in U]
  assert all(v%(m//p)==0 for v in t)
  t=[v//(m//p) for v in t]
  if not any(t):continue
  i=next(i for i,v in enumerate(t) if v); pivot=U[i][:]
  for l in range(n):
   if l!=i: U[l]=[x-(t[l]*pow(t[i],-1,p)%p)*y for x,y in zip(U[l],pivot)]
  U[i]=[p*x for x in pivot]
w=[p*a-1 for a in range(1,p)]
W=Matrix([[a*b for a,b in zip(u,w)] for u in U]); W=W.lll(delta=F(3,4)); U=[[int(W[i,j])//w[j] for j in range(n)] for i in range(n)]
assert all(int(W[i,j])==U[i][j]*w[j] for i in range(n) for j in range(n))
assert abs(Matrix(U).det())==p**21
for k in range(1,7):
 m=p**k; assert all(sum(a*pow(s,-k,m) for s,a in enumerate(row,1))%m==0 for row in U)
G=[[sum(a*b*c*c for a,b,c in zip(u,v,w)) for v in U] for u in U];D=[];mu=[[F(0)]*n for _ in U]
for i in range(n):
 for j in range(i):mu[i][j]=(G[i][j]-sum(mu[i][k]*mu[j][k]*D[k] for k in range(j)))/D[j]
 D.append(F(G[i][i])-sum(mu[i][k]**2*D[k] for k in range(i)))
print('basis',U); print('min floor',min(D).__floor__(),'radius',2*B*B);print('D floors',[d.__floor__() for d in D]); print('det',p**21)
from itertools import combinations
import json,sys
I=Matrix(U).inv(); M=p**6
# modular Gaussian elimination on first six columns
A=[[pow(s,-k,M) for s in range(1,7)]+[int(k-1==j) for j in range(6)] for k in range(1,7)]
for i in range(6):
 j=next(j for j in range(i,6) if A[j][i]%p); A[i],A[j]=A[j],A[i]; v=pow(A[i][i],-1,M); A[i]=[x*v%M for x in A[i]]
 for j in range(6):
  if i!=j:
   v=A[j][i]; A[j]=[(x-v*y)%M for x,y in zip(A[j],A[i])]
Z=[row[6:] for row in A]
C={}
for a in range(p+1,(B+1)//p+1):
 if a%p==0:continue
 t=[pow(a,-k,M) for k in range(1,7)]; u=[sum(z*v for z,v in zip(row,t))%M for row in Z]+[0]*(n-6)
 assert all(sum(u[s-1]*pow(s,-k,M) for s in range(1,p))%M==t[k-1] for k in range(1,7))
 C[a]=[F(sum(u[i]*I[i,j] for i in range(n)))%1 for j in range(n)]
def gen(q,lo=p+1,cost=0):
 if not q:yield ();return
 for a in range(lo,p*(q+1)):
  if a%p and cost+p*a-1<=B:
   for v in gen(q-a//p,a,cost+p*a-1):yield (a,)+v
R=[list(gen(q)) for q in range(5)]
print('roster counts',list(map(len,R)))
assert min(D)>2*B*B
def solve(A,Bb):
 m=sum(p*a-1 for a in A);nB=sum(p*a-1 for a in Bb);rad=(B-m)**2+(B-nB)**2
 c=[(sum((C[a][j] for a in Bb),F(0))-sum((C[a][j] for a in A),F(0)))%1 for j in range(n)]
 z=[F(0)]*n;nodes=0;leaves=[]
 def go(i,spent):
  nonlocal nodes
  if i<0:
   u=[sum(z[j]*U[j][s] for j in range(n)) for s in range(n)];assert all(a.denominator==1 for a in u);u=list(map(int,u))
   for k in range(1,7):
    mod=p**k;assert (sum(v*pow(s,-k,mod) for s,v in enumerate(u,1))+sum(pow(a,-k,mod) for a in A)-sum(pow(a,-k,mod) for a in Bb))%mod==0
   assert spent==sum((a*b)**2 for a,b in zip(u,w)); pos=m+sum(max(x,0)*y for x,y in zip(u,w));neg=nB+sum(max(-x,0)*y for x,y in zip(u,w));leaves.append({'A':A,'B':Bb,'u':u,'mass':[pos,neg],'admissible':max(pos,neg)<=B});return
  nodes+=1; h=c[i]+sum(z[j]*mu[j][i] for j in range(i+1,n)); f=(-h).__floor__()
  for t in (f,f+1):
   new=spent+D[i]*(h+t)**2
   if new<=rad:z[i]=c[i]+t;go(i-1,new)
 go(n-1,F(0));return nodes,leaves
for Q in map(int,sys.argv[1:] or ['1','2']):
 for a in range(Q//2+1):
  b=Q-a;count=nodes=0;leaves=[]
  pairs=combinations(R[a],2) if a==b else ((x,y) for x in R[a] for y in R[b])
  for x,y in pairs:
   if set(x)&set(y):continue
   count+=1;n1,l=solve(x,y);nodes+=n1;leaves+=l
  print(json.dumps({'split':[a,b],'pairs':count,'nodes':nodes,'leaves':leaves}),flush=True)
