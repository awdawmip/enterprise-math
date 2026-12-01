"""Independent of LP: one direction excludes all 98 parent wide candidates."""
from advance1216 import *
D=json.load(open('grid1217c.json')); assert sha256(Path('grid1217c.json').read_bytes()).hexdigest()=='e5c18320185788492521640f0d85f1550ea4735be285b4382e37e04d125cd578'
m,e,C=[D[k] for k in ('m','e','cols')]; U=C+[[e[i] if i==j else 0 for i in range(15)] for j in range(15)]
A,B,a,b=[[x*10**4 for x in c] for c in (A,B,a,b)]
I=inv([U[j] for j in piv]); w=[0]*15; w[2]=77703923901; w[8]=-180982704576; w[12]=-125630557647
n=[dot(w,c) for c in zip(*I)]; cost=sum(abs(dot(n,c)) for c in U); assert cost>0
T=9361856461714327092; rows=json.load(open('advance1216.json'))[2]['rows']; assert len(rows)==98
ratios=[]; payments=[]
for q,p,h in rows:
 v=[x*(F(p,q)-r)+y*(F(h,q)-u)-z for x,y,z in zip(A,B,m)]; nv=dot(n,v); s=1 if nv>0 else -1; d=abs(nv)-cost; ca=max(0,s*dot(n,a)); cb=max(0,s*dot(n,b));assert d>0 and d*T*T>ca+cb*T
 ratios.append(abs(nv)/cost); payments.append((d*T*T-ca-cb*T)/(cost*T*T))
print('PASS one unsigned common direction, 98/98, min limit ratio',float(min(ratios)),'min normalized finite margin',float(min(payments)))
