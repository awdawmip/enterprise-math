from advance1207 import *
D=json.load(open('sweep1207.json'))
assert [(d['points'],d['primitive']) for d in D]==[(9,6),(1,1),(0,0),(0,0),(9,8),(2,2)]
qstar=52020318349200516572414172751398493966116720780031201054005592197322704693951329687149616797882786524776002670836593563092070442
assert D[-1]['rows'][0][0]==qstar
assert all(gcd(*row)==1 for d in D for row in d['rows'])
def sep(row,T,i):
 q,p,h=row;x,y,s,ca,cb=Jall[i];return (x*p+y*h-s*q)*T*T>q*(ca+cb*T)
Ts=[2962545297,7051439452,4456490916,12675883938,3876396723,5151017236,2330955525522,1425155261698,3551108880272,1130830478090,1810530034117,1348686726505]
indices=[237,245,247,243,247,245,237,247,245,245,243,243]
rows=D[0]['rows']+[row for row in D[-2]['rows'] if row not in D[-1]['rows']]
assert len(rows)==len(Ts)==12
for row,T,i in zip(rows,Ts,indices):
 assert sep(row,T,i) and not any(sep(row,T-1,j) for j in range(len(Jall)))
assert [row for row in D[-2]['rows'] if row[0]<qstar]==[rows[6]]
piv=[5,0,3,15,16,4,1,19,20,21,22,23,2,25,26];free=[j for j in range(27) if j not in piv];I=inv([U[j] for j in piv])
nums=[[834265984111,-834265984111,834265984111,-834265984111,-834265984111,834265984111,834265984111,834265984111,834265984111,834265984111,-834265984111,834265984111],[665795060534,665795060534,665795060534,-665795060534,-665795060534,665795060534,665795060534,665795060534,665795060534,665795060534,-665795060534,665795060534]]
slacks=[]
for (q,p,h),num in zip(D[-1]['rows'],nums):
 v0=[aa*(F(p,q)-r)+bb*(F(h,q)-u)-mm for aa,bb,mm in zip(A,B,m)];z=[F(0)]*27
 for j,k in zip(free,num):z[j]=F(k,10**12)
 rhs=[v0[i]-sum(z[j]*U[j][i] for j in free) for i in range(15)]
 for j,n in zip(piv,I):z[j]=dot(n,rhs)
 assert all(sum(z[j]*U[j][i] for j in range(27))==v0[i] for i in range(15))
 slack=1-max(map(abs,z));assert slack>F(16,100);slacks.append(slack)
print('PASS six enumeration counts; 12 threshold certificates and predecessor failures; two exact permanent witnesses',list(map(float,slacks)))
# Fixed-centre sensitivity, using all 248 signed normals, not asserting transfer to new analytic data.
T=F(max(Ts));candidates=D[-1]['rows'];normals=[tuple(sg*x for x in n) for n in ns for sg in (1,-1)]
assert len(normals)==len(Jall)
crit={}
for name,ids in [('point',[12,13]),('radial',list(range(14,27))),('shared',list(range(12))),('all_independent',list(range(12,27))),('all',list(range(27)))]:
 bounds=[]
 for q,p,h in candidates:
  best=None
  for n,(x,y,s,ca,cb) in zip(normals,Jall):
   d=(x*p+y*h)/q-s-ca/T**2-cb/T; w=sum(abs(dot(n,U[j])) for j in ids)
   if w: val=1+d/w;best=val if best is None else max(best,val)
   elif d>0:best=F(2);break
  bounds.append(best)
 crit[name]=bounds
 print('budget',name,[float(b) if b is not None else None for b in bounds],flush=True)
assert min(crit['radial'])>F(66,100) and max(crit['point'])<0
print('PASS fixed-centre radial multiplier 33/50; point-only zero radius fails in tested directions')
