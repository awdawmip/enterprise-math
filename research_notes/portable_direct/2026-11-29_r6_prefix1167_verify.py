import json
from fractions import Fraction as F
import fiber1154 as f
from pathlib import Path
old=json.load(open('grid1166.json'));D=old;G=D['G'];A=[-G*f.aj,-G*f.dj]+[0]*13;B=[0,G*f.am]+[0]*13
T=json.load(open('classify1166.json'));lines=T['remaining'];L=T['L'];N=15
diag=json.load(open('diag1167.json'));blind=[]
for i in [2,3,5,6,8,9]:
 e=[F(v,1000) if j==i else F(v) for j,v in enumerate(old['e'])];U=old['cols']+[[e[j] if j==k else 0 for j in range(N)] for k in range(N)]
 for rec,line in zip(diag[str(i)]['records'],lines):
  n=list(map(int,rec['normal']));assert f.dot(n,A)==f.dot(n,B)==0
  assert abs(f.dot(n,old['m']))>sum(abs(f.dot(n,c)) for c in U)
 blind.append(i)
print('parameter-blind diagnostic rows, 48 exact certificates:',blind)
for suffix,i in [('',3),('b',9)]:
 new=json.load(open('grid1167'+suffix+'.json'));R=json.load(open('refine1167'+suffix+'.json'));assert new['cols']==D['cols'] and new['G']==G
 raw0,raw1=int(R['raw_old']),int(R['raw_new']);assert raw1//10**15==raw0
 shift=G*(F(2*raw0+1,2*10**150)-F(2*raw1+1,2*10**165));pay=G*(F(1,2*10**150)-F(1,2*10**165));assert new['m'][i]-D['m'][i]==shift and D['e'][i]-new['e'][i]==pay
 assert abs(shift)+new['e'][i]<=D['e'][i] and new['e'][i]>0
 assert all(new[k][j]==D[k][j] for k in ['m','e'] for j in range(N) if j!=i)
 U=new['cols']+[[new['e'][j] if j==k else 0 for j in range(N)] for k in range(N)]
 sl=[]
 for rec,line in zip(R['fibers'][0]['records'],lines):
  assert rec['kind']=='feasible' and list(map(int,rec['line']))==line
  q,p,h=line;z=list(map(F,rec['z']));assert len(z)==27 and max(map(abs,z))<=1
  assert all(sum(z[j]*U[j][k] for j in range(27))==A[k]*(F(p,q)-f.r)+B[k]*(F(h,q)-f.u)-new['m'][k] for k in range(N))
  sl.append(1-max(map(abs,z)));assert sl[-1]==F(rec['slack'])
 print('row',i,'nested model, 8 exact zero-scale witnesses, min slack',float(min(sl)), 'min-q slack',float(sl[0]))
 D=new
print('By nesting and prior 314 separation, exact 8 survive in original finite domain for all L>=10^154; no new gap bound.')
