"""LP-independent sharp scale boundary and minimum denominator verifier.
Run advance1218.py first. All proof arithmetic exact Fraction; no numerical optimizer.
"""
from advance1218 import *
sets=json.load(open('advance1218.json'));assert [(s['Q'],s['T'],s['points'],len(s['rows'])) for s in sets]==[(10**132,10**18,2,2),(10**132,10**19,0,0),(10**133,10**19,2520,2095),(10**133,0,2431,2017)]
assert set(map(tuple,sets[3]['rows']))<=set(map(tuple,sets[2]['rows']))
def residual(row):
 q,p,h=row;return [aa*(F(p,q)-r)+bb*(F(h,q)-u)-mm for aa,bb,mm in zip(A,B,m1)]
# Exact facet: 14 unsaturated columns and one column combining saturated signs.
unsat=[0,1,2,3,4,5,12,15,16,19,21,22,25,26];sat=[i for i in range(27) if i not in unsat]
sign=[1,1,1,1,1,1,-1,-1,-1,1,1,-1,1];assert len(sign)==len(sat)
Rcol=[sum(sign[j]*U1[i][k] for j,i in enumerate(sat)) for k in range(15)]
J=inv([U1[i] for i in unsat]+[Rcol]);n=J[-1];assert all(dot(n,U1[i])==0 for i in unsat);assert all(s*dot(n,U1[i])>=0 for i,s in zip(sat,sign));assert sum(abs(dot(n,c)) for c in U1)==1
v=residual(sets[0]['rows'][0]);d=dot(n,v)-1;aa=dot(n,a);bb=dot(n,b);assert d>0 and bb>0;aa=max(0,aa);assert aa>0
T=9361854096846184021;TT=T-1;assert d*T*T>aa+bb*T and d*TT*TT<aa+bb*TT
# Sharp real threshold rho: unique positive root d*rho^2=aa+bb*rho.
# At rho, take both scale coefficients maximal; solve the 15-column system.
# For every unsaturated coordinate, exact interval bounds on (TT,T) show |z_i|<1.
intervals=[]
for j in range(14):
 c0,c1,c2=dot(J[j],v),dot(J[j],a),dot(J[j],b)
 x=[-c1/F(TT)**2,-c1/F(T)**2];y=[-c2/F(TT),-c2/F(T)]
 lower,upper=c0+min(x)+min(y),c0+max(x)+max(y)
 assert -1<lower<=upper<1;intervals.append((lower,upper))
assert dot(J[-1],v)==1+d and dot(J[-1],a)==aa and dot(J[-1],b)==bb
print("PASS exact root primal interval; min unsaturated slack",float(min(1-max(abs(lo),abs(hi)) for lo,hi in intervals)))
# Exact feasible witness at last integer scale: alpha=0,beta=1/TT.
vr=[x-F(y,TT) for x,y in zip(v,b)];sol=[dot(row,vr) for row in J];assert 0<=sol[-1]<=1;z=[F(0)]*27
for i,x in zip(unsat,sol):z[i]=x
for i,s in zip(sat,sign):z[i]=s*sol[-1]
assert max(map(abs,z))<=1 and all(dot(z,c)==x for c,x in zip(zip(*U1),vr))
# Second candidate excluded at Tstar using the previous common direction.
v2=residual(sets[0]['rows'][1]);n2=[dot(w,c) for c in zip(*I)];s=1 if dot(n2,v2)>0 else -1;d2=abs(dot(n2,v2))-sum(abs(dot(n2,c)) for c in U1);a2=max(0,s*dot(n2,a));b2=max(0,s*dot(n2,b));assert d2>0 and d2*TT*TT>a2+b2*TT
# Exact minimum for t>=1e19, in full auxiliary model: permanent witness for outer minimum.
row=sets[2]['rows'][0];v3=residual(row);free=[i for i in range(27) if i not in piv];nums=[653075566444,653075566444,653075566444,653075566444,653075566444,653075566444,-653075566444,8455254903,653075566444,-653075566444,-613261095437,653075566444];zf=[F(x,10**12) for x in nums];zp=[dot(row,[x-sum(U1[j][i]*z for j,z in zip(free,zf)) for i,x in enumerate(v3)]) for row in I];z3=[F(0)]*27
for i,x in zip(free,zf):z3[i]=x
for i,x in zip(piv,zp):z3[i]=x
assert all(dot(z3,c)==x for c,x in zip(zip(*U1),v3));slack=1-max(map(abs,z3));assert slack>F(1,3)
print('PASS sharp integer boundary; integer threshold',T,'last feasible',TT,'min permanent q',row[0],'slack',float(slack),'sign',sign)
json.dump(dict(T=T,last_feasible=TT,root_coefficients=[str(d),str(aa),str(bb)],root_unsaturated_intervals=[[str(lo),str(hi)] for lo,hi in intervals],row=sets[0]['rows'][0],unsat=unsat,sat=sat,sign=sign,z_at_boundary=[str(x) for x in z],alpha='0',beta=str(F(1,TT)),minimum=sets[2]['rows'][0],minimum_nums=nums,minimum_slack=str(slack)),open('exact_boundary1218.json','w'))
