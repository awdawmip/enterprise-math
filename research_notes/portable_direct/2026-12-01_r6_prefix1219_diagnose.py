from advance1216 import *
from scipy.optimize import linprog
D1=json.load(open('grid1217c.json'));m1,e1,C1=[D1[k] for k in ('m','e','cols')];U1=C1+[[e1[i] if i==j else 0 for i in range(15)] for j in range(15)]
A,B,a,b=[[x*10**4 for x in c] for c in (A,B,a,b)]
sets=json.load(open('advance1218.json'));rows=sorted(set(map(tuple,sets[3]['rows'])));piv=[1,0,14,15,16,4,3,2,20,21,22,5,24,25,26];free=[j for j in range(27) if j not in piv];I=inv([U1[j] for j in piv]);H=[[dot(row,c) for c in U1] for row in I]
Ia,Ib,Im=[[dot(row,c) for row in I] for c in (A,B,m1)]
ineq=[[-float(s*H[j][i]) for i in free]+[-1] for j in range(15) for s in (1,-1)]+[[s*int(i==j) for j in range(12)]+[-1] for i in range(12) for s in (1,-1)]
out=[]
for q,p,h in rows:
 v0=[aa*(F(p,q)-r)+bb*(F(h,q)-u)-mm for aa,bb,mm in zip(Ia,Ib,Im)];rhs=[-float(s*vv) for vv in v0 for s in (1,-1)]+[0]*24
 sol=linprog([0]*12+[1],A_ub=ineq,b_ub=rhs,bounds=[(None,None)]*12+[(0,None)],method='highs');assert sol.success
 nums=[round(x*10**12) for x in sol.x[:12]];zfree=[F(x,10**12) for x in nums];zp=[vv-sum(H[j][k]*z for k,z in zip(free,zfree)) for j,vv in enumerate(v0)];slack=1-max(map(abs,zp+zfree));
 if slack>0: rec=dict(row=[q,p,h],kind='feasible',nums=nums,slack=str(slack))
 else:
  w=[round((-sol.ineqlin.marginals[2*j]+sol.ineqlin.marginals[2*j+1])*10**12) for j in range(15)];n=[dot(w,c) for c in zip(*I)];sg=1 if dot(w,v0)>0 else -1;d=abs(dot(w,v0))-sum(abs(dot(n,c)) for c in U1);assert d>0;ca=max(0,sg*dot(n,a));cb=max(0,sg*dot(n,b));T=10**17
  while d*T*T<=ca+cb*T:T*=10
  lo=0
  while T-lo>1:
   mid=(T+lo)//2
   if d*mid*mid>ca+cb*mid:T=mid
   else:lo=mid
  rec=dict(row=[q,p,h],kind='excluded',w=w,T=T,margin=str(d*T*T-ca-cb*T))
 out.append(rec)
 if len(out)%50==0 or len(out)==1: print(len(out),sum(x['kind']=='feasible' for x in out),flush=True)
json.dump(out,open('diagnose1219.json','w'));print('PASS',len(out),sum(x['kind']=='feasible' for x in out), 'min slack',min([float(F(x['slack'])) for x in out if x['kind']=='feasible'],default=None),flush=True)
