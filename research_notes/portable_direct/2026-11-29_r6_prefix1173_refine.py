import json,sys
from fractions import Fraction as F
from collections import Counter
sys.set_int_max_str_digits(0)
import fiber1154 as f
D=json.load(open('grid1171.json'));G=D['G'];m,e,C=[D[k] for k in ('m','e','cols')];rows={r['i']:r for r in json.load(open('grid1163.json'))['rows']}; R=json.load(open('section1171.json'))['runs'][0]; f.lines=R['records']; L=R['L']; assert len(f.lines)==12 and L==10**156 and R['Q']==10**102
f.A=[-G*f.aj,-G*f.dj]+[0]*13;f.B=[0,G*f.am]+[0]*13;f.scale=[[-a*f.K/(2*L**2) for a in f.A],[b*f.H/(2*L) for b in f.B]]
updates=[];runs=[]
for i,new in zip((5,6,8),map(int,open('moment1173.txt')),strict=True):
 row=rows[i];old=int(row['raw']);assert new//10**15==old
 shift=G*(F(2*old+1,2*10**150)-F(2*new+1,2*10**165));pay=G*(F(1,2*10**150)-F(1,2*10**165));assert shift.denominator==pay.denominator==1
 old_e=e[i];m[i]+=int(shift);e[i]-=int(pay);assert e[i]>0 and abs(shift)+e[i]<=old_e
 updates.append(dict(i=i,k=row['k'],channel=row['channel'],raw_old=str(old),raw_new=str(new),shift=str(shift),old_e=old_e,new_e=e[i]));print('update',i,old_e,e[i],float(F(old_e,e[i])),flush=True)
 f.m,f.e,f.C=m,e,C;f.U=C+[[e[j] if j==k else 0 for j in range(15)] for k in range(15)]
 res=[f.solve(False),f.solve(True)];runs.append(res);print('classification',i,[dict(Counter(r['kind'] for r in x['records'])) for x in res],flush=True)
 json.dump(dict(updates=updates,runs=runs),open('refine1173.json','w'));json.dump(dict(G=G,m=m,e=e,cols=C),open('grid1173.json','w'))
