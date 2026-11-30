"""Independent standard-library exact checks of PREFIX-1197 primal and dual certificates."""
import json,sys
from fractions import Fraction as F
from math import gcd
from hashlib import sha256
from pathlib import Path
sys.set_int_max_str_digits(0)
import verify1197 as v
D=json.load(open('verified1197.json'));old=json.load(open('grid1195.json'));mid=json.load(open('grid1197.json'));hi=json.load(open('grid1197_hi.json'))
def nested(old,new):
 s=new['G']//old['G'];assert s*old['G']==new['G'];pay=[]
 for i in range(15):
  p=abs(new['m'][i]-s*old['m'][i])+sum(abs(c[i]-s*b[i]) for b,c in zip(old['cols'],new['cols']))+new['e'][i];assert p<=s*old['e'][i];pay.append(F(p,s*old['e'][i]))
 return pay
for oldg,newg in [(old,mid),(mid,hi)]:
 pay=nested(oldg,newg);print('nesting 15/15 max radial',float(max(pay[2:])))
assert all(gcd(*z)==1 and 1<=z[0]<=v.Q for a in D for z in a['rows'])
summary={}
for filename,grid,t,expected in [('diagnosis1197.json',old,0,107),('diagnosis_refined1197.json',mid,1,88),('diagnosis_hi1197.json',hi,1,80),('diagnosis_hi_zero1197.json',hi,0,73)]:
 rec=json.load(open(filename))['records'];rows=D[-1 if filename=='diagnosis1197.json' else 0]['rows'];assert [list(map(int,z['line'])) for z in rec]==rows
 s=grid['G']//v.G;A=[s*x for x in v.A];B=[s*x for x in v.B];m,e,C=[grid[k] for k in ('m','e','cols')];U=C+[[e[i] if i==j else 0 for i in range(15)] for j in range(15)];cols=U[:];center=list(m)
 if t:
  a=[s*x/2 for x in v.a];b=[s*x/2 for x in v.b];cols+= [a,b];center=[x+y+z for x,y,z in zip(m,a,b)]
 feasible=[];excluded=0;slacks=[];first2=[]
 for z in rec:
  q,p,h=map(int,z['line']);target=[x*(F(p,q)-v.r)+y*(F(h,q)-v.u)-c for x,y,c in zip(A,B,center)]
  if z['kind']=='feasible':
   coeff=list(map(F,z['z']));assert len(coeff)==len(cols);slack=1-max(map(abs,coeff));assert slack==F(z['slack']) and slack>0;assert all(sum(c[i]*a for c,a in zip(cols,coeff))==x for i,x in enumerate(target));feasible.append(q);slacks.append(slack);first2.append(1-max(abs(coeff[12]),abs(coeff[13])))
  elif z['kind']=='excluded':
   n=list(map(int,z['normal']));den=sum(abs(v.dot(n,c)) for c in cols);assert den>0 and abs(v.dot(n,target))>den;excluded+=1
  else:raise AssertionError(z['kind'])
 assert len(feasible)==expected;print(filename,'primal',len(feasible),'dual',excluded,'min slack',float(min(slacks)),'min first2 slack',float(min(first2)))
 summary[filename]=dict(primal=len(feasible),dual=excluded,min_q=min(feasible),min_slack=str(min(slacks)),min_first2_slack=str(min(first2)))
# On permanent witness of smallest denominator, certify first-two-row-only neighborhood.
R=json.load(open('diagnosis_hi_zero1197.json'))['records'];z=next(z for z in R if z['kind']=='feasible');coeff=list(map(F,z['z']));s=hi['G']//v.G;A=[s*x for x in v.A];B=[s*x for x in v.B];e=hi['e'];sigma=1-max(abs(coeff[12]),abs(coeff[13]));rho=min(sigma*e[i]/(2*(abs(A[i])+abs(B[i]))) for i in range(2));assert rho>0 and all(x==0 for x in A[2:]+B[2:]);print('smallest permanent q',z['line'][0],'first2 slack',float(sigma),'rho',float(rho));summary['local_floor']=dict(q=z['line'][0],sigma=str(sigma),rho=str(rho))
json.dump(summary,open('checked1197.json','w'),indent=2)
