import sys; sys.set_int_max_str_digits(0)
from pathlib import Path
from fractions import Fraction as F
from math import comb, factorial, prod
import json
D=json.load(open('recurrence1168.json'))
ps=[[[F(x) for x in row] for row in p] for p in D['ps']]; qs=list(map(F,D['qs'])); es=list(map(F,D['es'])); VV=[[F(x) for x in row] for row in D['V']]; nums=D['nums']; N=600
pbound,qbound=F(D['pbound']),F(D['qbound']); factor=(pbound+(N+1+2)*qbound)/(N+1-2); assert factor<1
basis=[]
for j in range(3,7):
    a=es[j];v=[[F(int(i==j)) for i in range(7)]]
    for n in range(1,N+1):
        rhs=[sum(sum(ps[k][i][l]*v[n-k][l] for l in range(7))-qs[k]*(n+a-k)*v[n-k][i] for k in range(1,min(n,3)+1)) for i in range(7)];row=[]
        for i,b in enumerate(es):
            den=n+a-b
            if den:row.append(rhs[i]/den)
            else:assert rhs[i]==0;row.append(F(0))
        v.append(row)
    T=max(abs(x) for row in v[-3:] for x in row);z=[[sum(VV[i][l]*row[l] for l in range(7))/2**n for i in range(7)] for n,row in enumerate(v)]
    h=[[],[]]
    for n,row in enumerate(z):
        prev=z[n-1] if n else [F(0)]*7;f=[row[2],-row[0]+6*row[1]+prev[2]/2-2*prev[3]]
        for k in range(2):
            den=a+n-k
            if den:h[k].append(-f[k]/den)
            else:assert f[k]==0;h[k].append(F(0))
    err=100*T*F(1,2)**N;basis.append((a,z,h,err,T))
print('basis ready',flush=True)
exec(Path('root_joint_compact.py').read_text().split('# Point enclosure')[0].split('from replay_9600_n300_gmp import *\n')[1].replace('G=10**180','G=10**300'))
D=json.load(open('fixture1141.json')); r,u=F(D['r0']),F(D['u'])
l=isqrt(floor(36*G*G/(1+r)));tr=I(F(l,G),F(l+1,G));assert tr.a**2<=36/(1+r)<=tr.b**2 and t.a<=tr.a<=tr.b<=t.b
print('point basis ready',flush=True)
fs=[]
for j in range(3):
 row=[]
 for i in range(6):
  v=grid_horner([grid_pair(a) for a in dp(pp[i],j)],tr);e=sum(comb(j,k)*rowbound[k]*tails[i][j-k] for k in range(j+1));row.append(v+I(-e,e))
 fs.append(row)
D0=198/tr**2+216/(4-tr**2)+216/(16-tr**2);alpha=36/tr**2-2+(1-tr**2/36)*D0/2;beta=9/tr-tr/4
rows=[fs[0],[beta*v+(alpha-u)*w for v,w in zip(fs[2],fs[1])]]
centers=[sum((a*v for a,v in zip(cc,row)),I(0)) for row in rows]
colI=[tuple(sum((row[i]*inv[i][j] for i in range(6)),I(0)) for row in rows) for j in range(6)]+[tuple(row[i]*dr[i] for row in rows) for i in range(6)]
mid=lambda v:(v.a+v.b)/2;rad=lambda v:(v.b-v.a)/2;S=10**170
m=[floor(mid(v)*S) for v in centers];C=[[floor(mid(v)*S) for v in row] for row in colI];e=[ceil(S*(rad(centers[i])+sum(rad(v[i]) for v in colI)))+13 for i in range(2)]
ns={};exec(Path('verify_section.py').read_text().split('assert A[1]<0')[0],ns)
T,R,C0,A,D1,s,c0=[ns[k] for k in ('T','R','C','A','D','s','c0')];mul,mag,sub=[ns[k] for k in ('mul','mag','sub')];DG=tuple(x+y for x,y in zip(D1,mul(s,A)));J=(-T[1]**3/72,-T[0]**3/72);AJ=mul(A,J);DJ=mul(DG,J);am,aj,dj=[F(D[k]) for k in ('am','aj','dj')];assert (am,aj,dj)==(sum(A)/2,sum(AJ)/2,sum(DJ)/2)
transfer=[ceil(S*mag(sub(AJ,aj))*mag(sub(R,r))),ceil(S*(mag(sub(A,am))*(mag(sub(C0,c0))+abs(u-c0))+mag(sub(DJ,dj))*mag(sub(R,r))))]
print('point errors',e,'transfer',transfer,flush=True)
E=json.load(open('grid1167b.json'));old=[F(v,S) for v in E['e'][:2]];E['m'][:2]=m;E['e'][:2]=[a+b for a,b in zip(e,transfer)];E['cols']=[v+c[2:] for v,c in zip(C,E['cols'])]
print('total errors',E['e'][:2], 'improvement',[float(a*S/b) for a,b in zip(old,E['e'][:2])],flush=True)
json.dump(dict(N=N,point_m=m,point_cols=C,point_error=e,transfer=transfer,m=E['m'],e=E['e'],cols=E['cols']),open('point1170.json','w'),indent=2)
