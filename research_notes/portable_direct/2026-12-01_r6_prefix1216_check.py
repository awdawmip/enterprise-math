"""Exact verifier, no LP; inherited input and enumeration helper modules."""
from advance1216 import *
sets=json.load(open('advance1216.json')); recs=json.load(open('diagnose1216.json'))
assert [(s['Q'],s['T']) for s in sets]==[(10**131,10**16),(10**131,10**15),(10**132,10**18),(10**132,0)]
for s in sets:
 Q,T=s['Q'],s['T'];P,J=M.polygon(F(T));active=[(x,y,z) for x,y,z in J if any(x*p+y*q==z for p,q in P)]
 assert len(P)>=3 and all(any(x*aa[0]+y*aa[1]==z==x*bb[0]+y*bb[1] for x,y,z in active) for aa,bb in zip(P,P[1:]+P[:1]))
 for aa,bb in zip(P,P[1:]+P[:1]):
  ds=[(bb[0]-aa[0])*(cc[1]-aa[1])-(bb[1]-aa[1])*(cc[0]-aa[0]) for cc in P]; assert any(ds) and (min(ds)>=0 or max(ds)<=0)
 box=[]
 for c,x,y in V:
  vals=[c+x*p+y*q for p,q in P];box.append((ceil(Q*min(0,*vals)),floor(Q*max(0,*vals))))
 axes=sorted(range(3),key=lambda i:box[i][1]-box[i][0]);rows,b1=M.enum(P,active,V,W,Q,axes[0]);other,b2=M.enum(P,active,V,W,Q,axes[1]);assert rows==other and b1==b2==box and len(rows)==s['points'] and len(set(rows))==len(rows)
 assert all(x*p+y*h<=z*q for q,p,h in rows for x,y,z in J)
 assert all(1<=row[0]<=Q for row in rows)
 assert [list(z) for z in rows if gcd(*z)==1]==s['rows'];print('cover',Q,T,len(rows),len(s['rows']),flush=True)
assert [len(s['rows']) for s in sets]==[0,7,98,94]
free=[j for j in range(27) if j not in piv];H=[[dot(row,c) for c in U1] for row in I];assert all(H[i][j]==int(i==k) for i in range(15) for k,j in enumerate(piv))
rows=sorted(set(tuple(x) for k in (1,2) for x in sets[k]['rows']));assert [tuple(x['row']) for x in recs]==rows
idx={};slacks=[]
for (q,p,h),rec in zip(rows,recs):
 v=[aa*(F(p,q)-r)+bb*(F(h,q)-u)-mm for aa,bb,mm in zip(A,B,m1)];v0=[dot(row,v) for row in I];idx[q,p,h]=rec
 if rec['kind']=='feasible':
  zf=[F(x,10**12) for x in rec['nums']];zp=[vv-sum(H[j][k]*z for k,z in zip(free,zf)) for j,vv in enumerate(v0)];z=[F(0)]*27
  for j,x in zip(piv,zp):z[j]=x
  for j,x in zip(free,zf):z[j]=x
  assert all(dot(z,c)==vi for c,vi in zip(zip(*U1),v));slack=1-max(map(abs,z));assert slack==F(rec['slack'])>0;slacks.append(slack)
 else:
  assert rec['kind']=='excluded';n=[dot(rec['w'],c) for c in zip(*I)];sg=1 if dot(n,v)>0 else -1;d=abs(dot(n,v))-sum(abs(dot(n,c)) for c in U1);ca=max(0,sg*dot(n,a));cb=max(0,sg*dot(n,b));T=rec['T'];assert d>0 and d*T*T-ca-cb*T==F(rec['margin'])>0 and d*(T-1)**2<=ca+cb*(T-1)
low=[idx[tuple(x)] for x in sets[1]['rows']];wide=[idx[tuple(x)] for x in sets[2]['rows']];assert all(x['kind']=='excluded' for x in low);Tlow=max(x['T'] for x in low);Twide=max(x['T'] for x in wide if x['kind']=='excluded');perm=[x['row'] for x in wide if x['kind']=='feasible'];assert perm==sets[3]['rows'] and len(perm)==94 and wide[0]['kind']=='feasible';assert Tlow==3953669369396465 and Twide==3273946014035371072
print('PASS exact 105 certificates; low threshold',Tlow,'wide stability',Twide,'permanent',len(perm),'min slack',float(min(slacks)),'qstar',perm[0][0])
