import sys,json
sys.set_int_max_str_digits(0)
from fractions import Fraction as F
from class1223 import inv,dot
from scipy.optimize import linprog
D=json.load(open('grid1225.json'));G=D['G'];m,e,C=[D[k] for k in ('m','e','cols')];U=C+[[e[i] if i==j else 0 for i in range(15)] for j in range(15)]
J=json.load(open('fixture1141.json'));r,u,aj,am,dj,K,H0=[F(J[k]) for k in ('r0','u','aj','am','dj','K','H')];L=10**182;A=[-G*aj,-G*dj]+[0]*13;B=[0,G*am]+[0]*13;a=[-x*K/L**2 for x in A];b=[x*H0/L for x in B]
piv=[1,0,14,15,16,4,3,2,20,21,22,5,24,25,26];free=[j for j in range(27) if j not in piv];I=inv([U[j] for j in piv]);H=[[dot(row,c) for c in U] for row in I];Ia,Ib,Im=[[dot(row,c) for row in I] for c in (A,B,m)]
assert all(H[i][j]==int(i==k) for i in range(15) for k,j in enumerate(piv))
ineq=[[-float(s*H[j][i]) for i in free]+[-1] for j in range(15) for s in (1,-1)]+[[s*int(i==j) for j in range(12)]+[-1] for i in range(12) for s in (1,-1)]
cover=json.load(open('extend1226.json'));out=[]
for q,p,h in cover[1]['rows']:
 v0=[aa*(F(p,q)-r)+bb*(F(h,q)-u)-mm for aa,bb,mm in zip(Ia,Ib,Im)];rhs=[-float(s*vv) for vv in v0 for s in (1,-1)]+[0]*24
 sol=linprog([0]*12+[1],A_ub=ineq,b_ub=rhs,bounds=[(None,None)]*12+[(0,None)],method='highs');assert sol.success,sol.message
 nums=[round(x*10**12) for x in sol.x[:12]];zf=[F(x,10**12) for x in nums];zp=[vv-sum(H[j][k]*z for k,z in zip(free,zf)) for j,vv in enumerate(v0)];slack=1-max(map(abs,zp+zf))
 if slack>0:
  z=[F(0)]*27
  for j,x in zip(free,zf):z[j]=x
  for j,x in zip(piv,zp):z[j]=x
  v=[aa*(F(p,q)-r)+bb*(F(h,q)-u)-mm for aa,bb,mm in zip(A,B,m)];assert all(dot(row,z)==vv for row,vv in zip(zip(*U),v))
  rec=dict(row=[q,p,h],kind='feasible',nums=nums,slack=str(slack));print('feasible',q,'slack',float(slack),flush=True)
 else:
  w=tuple(round((-sol.ineqlin.marginals[2*j]+sol.ineqlin.marginals[2*j+1])*10**12) for j in range(15));sg=1 if dot(w,v0)>0 else -1;n=[dot(w,c) for c in zip(*I)];cost,ca,cb=sum(abs(dot(n,c)) for c in U),max(0,sg*dot(n,a)),max(0,sg*dot(n,b));d=abs(dot(w,v0))-cost;assert d>0;T=10**30
  while d*T*T<=ca+cb*T:T*=10
  lo=0
  while T-lo>1:
   mid=(T+lo)//2
   if d*mid*mid>ca+cb*mid:T=mid
   else:lo=mid
  assert d*T*T>ca+cb*T and d*(T-1)**2<=ca+cb*(T-1)
  rec=dict(row=[q,p,h],kind='excluded',w=w,T=T);print('excluded',q,'T',T,flush=True)
 out.append(rec)
json.dump(out,open('class1227.json','w'));print('PASS',len(out),flush=True)
