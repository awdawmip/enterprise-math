"""Exact scale envelope and permanent-neighborhood certificate from verified 1187 fibers."""
from fractions import Fraction as F
import json,sys
from math import ceil
sys.set_int_max_str_digits(0)
D=json.load(open('grid1185.json'));G=D['G'];m,e,C=[D[k] for k in ('m','e','cols')]
D=json.load(open('fixture1141.json'));r,u,aj,am,dj,K,H=[F(D[k]) for k in ('r0','u','aj','am','dj','K','H')]
A=[-G*aj,-G*dj]+[0]*13; B=[0,G*am]+[0]*13; L=10**166
a=[-x*K/L**2 for x in A];b=[x*H/L for x in B];U=C+[[e[i] if i==j else 0 for i in range(15)] for j in range(15)]
dot=lambda x,y:sum(a*b for a,b in zip(x,y))
E=json.load(open('search1187.json'));S=json.load(open('classify1187.json'))['records'];Z=json.load(open('classify1187_zero.json'))['records'];assert E['L']==L and E['Q']==10**109
bounds={}; permanent=[]; den=10**8
for i,(line,s,z) in enumerate(zip(E['records'],S,Z)):
 assert line==list(map(int,s['line']))==list(map(int,z['line']))
 q,p,h=line;v=[x*(F(p,q)-r)+y*(F(h,q)-u)-w for x,y,w in zip(A,B,m)]
 if s['kind']=='excluded':
  n=list(map(F,s['normal']));vc=[x-y/2-w/2 for x,y,w in zip(v,a,b)];assert abs(dot(n,vc))>sum(abs(dot(n,c)) for c in U)+abs(dot(n,a))/2+abs(dot(n,b))/2
  continue
 if z['kind']=='feasible':
  coeff=list(map(F,z['z'])); slack=1-max(map(abs,coeff));assert slack>0 and all(dot(row,coeff)==x for row,x in zip(zip(*U),v));permanent.append(i);continue
 n=list(map(F,z['normal']));n=[-x for x in n] if dot(n,v)<0 else n
 d=dot(n,v)-sum(abs(dot(n,c)) for c in U);aa=max(0,dot(n,a));bb=max(0,dot(n,b));assert d>0
 lo=den;hi=den
 while d*hi*hi<=bb*hi*den+aa*den**2:hi*=2
 while lo<hi:
  k=(lo+hi)//2
  if d*k*k>bb*k*den+aa*den**2:hi=k
  else:lo=k+1
 assert d*lo*lo>bb*lo*den+aa*den**2
 if lo>den:assert d*(lo-1)**2<=bb*(lo-1)*den+aa*den**2
 bounds[i]=lo
steps=[]
for t in sorted({den,*bounds.values()}):
 rem=sorted(permanent+[i for i,k in bounds.items() if k>t]);i=rem[0]
 if not steps or steps[-1]['index']!=i:steps.append(dict(t_num=t,index=i,q=E['records'][i][0]))
i=permanent[0];q,p,h=E['records'][i];X,Y=F(p,q),F(h,q);z=list(map(F,Z[i]['z']));slack=1-max(map(abs,z));Dmax=max((abs(x)+abs(y))/w for x,y,w in zip(A,B,e));rho=slack/(2*Dmax);assert rho>0
assert all(rho*(abs(x)+abs(y))<=slack*w/2 for x,y,w in zip(A,B,e))
assert X-rho>0 and Y-rho>0
assert X.numerator//X.denominator < X-rho < X+rho < X.numerator//X.denominator+1
prime_cutoff=ceil(1/rho)
print('finite thresholds',[(i,k/den) for i,k in bounds.items()]);print('permanent',permanent);print('steps',[(x['t_num']/den,x['index'],x['q']) for x in steps]);print('first permanent',i,'slack',float(slack),'rho',float(rho),'prime cutoff digits',len(str(prime_cutoff)))
json.dump(dict(den=den,bounds=bounds,permanent=permanent,steps=steps,neighborhood=dict(index=i,slack=str(slack),rho=str(rho),prime_cutoff=prime_cutoff)),open('scale1187.json','w'))
