import advance1209 as M
from advance1209 import F,dot,inv,primitive,cross,combinations,ceil,floor,gcd,json,sha256,Path
from scipy.optimize import linprog
from collections import Counter
assert sha256(Path('grid1211.json').read_bytes()).hexdigest()=='c5b43090841cc9385b1547067f9d264067dcf001aa19fcf461e785e52348dd3b'
D=json.load(open('grid1211.json'));m,e,C=[D[k] for k in ('m','e','cols')];U=C+[[e[i] if i==j else 0 for i in range(15)] for j in range(15)]
A,B,a,b,r,u=M.A,M.B,M.a,M.b,M.r,M.u
piv=[1,0,14,15,16,4,3,2,20,21,22,5,24,25,26];free=[j for j in range(27) if j not in piv];I=inv([U[j] for j in piv]);H=[[dot(row,c) for c in U] for row in I]
N=inv([c[:12] for c in C]);P=[primitive([-sum(C[j][k]*N[j][i] for j in range(12)) for i in range(12)]+[F(int(k==j)) for j in range(12,15)]) for k in range(12,15)]
V0=list(zip(*P));ns=[primitive(cross(V0[j],V0[k])) for j,k in combinations(range(15),2)];full=[primitive([sum(n[j]*P[j][k] for j in range(3)) for k in range(15)]) for n in ns if n is not None];assert all(dot(n,c)==0 for n in full for c in C)
w=[0]*15;w[8]=395250078771;w[12]=77806710631
normal=primitive([dot(w,col) for col in zip(*I)])
ns=sorted(set(primitive(n) for n in M.ns+full+inv([U[j] for j in [5,0,3,15,16,4,1,19,20,21,22,23,2,25,26]])))+[normal]
M.Jall=[]
for n0 in ns:
 for s in (1,-1):
  n=[s*x for x in n0];x,y=dot(n,A),dot(n,B);M.Jall.append((x,y,x*r+y*u+dot(n,m)+sum(abs(dot(n,c)) for c in U),max(0,dot(n,a)),max(0,dot(n,b))))
R=json.load(open('chart1209.json'))[-1];V,W=R['V'],R['W'];assert all(dot(v,w)==int(i==j) for i,v in enumerate(V) for j,w in enumerate(zip(*W)))
def enumerate_rows(Q,T):
 P,J=M.polygon(F(T));active=[(x,y,z) for x,y,z in J if any(x*p+y*q==z for p,q in P)]
 assert len(P)>=3 and all(any(x*aa[0]+y*aa[1]==z==x*bb[0]+y*bb[1] for x,y,z in active) for aa,bb in zip(P,P[1:]+P[:1]))
 box=[]
 for c,x,y in V:
  vals=[c+x*p+y*q for p,q in P];box.append((ceil(Q*min(0,*vals)),floor(Q*max(0,*vals))))
 axes=sorted(range(3),key=lambda i:box[i][1]-box[i][0]);rows,b1=M.enum(P,active,V,W,Q,axes[0]);other,b2=M.enum(P,active,V,W,Q,axes[1]);assert rows==other and b1==b2==box
 assert all(0<z[0]<=Q and all(x*z[1]+y*z[2]<=z[0]*s for x,y,s in active) for z in rows)
 prim=[z for z in rows if gcd(*z)==1];print('enum',Q,T,len(rows),len(prim),flush=True);return prim
small=enumerate_rows(10**130,10**14);large=enumerate_rows(10**131,10**17);limit=enumerate_rows(10**131,0);assert large==limit and len(small)==3 and len(large)==342
Ia,Ib,Im=[ [dot(row,c) for row in I] for c in (A,B,m)]
ineq=[[-float(s*H[j][i]) for i in free]+[-1] for j in range(15) for s in (1,-1)]+[[s*int(i==j) for j in range(12)]+[-1] for i in range(12) for s in (1,-1)]
def exact_check(row,rec):
 q,p,h=row;v0=[aa*(F(p,q)-r)+bb*(F(h,q)-u)-mm for aa,bb,mm in zip(Ia,Ib,Im)]
 if rec['kind']=='feasible':
  zfree=[F(x,10**12) for x in rec['nums']];zp=[vv-sum(H[j][k]*z for k,z in zip(free,zfree)) for j,vv in enumerate(v0)];slack=1-max(map(abs,zp+zfree));assert slack>0;return slack
 w=rec['w'];n=[dot(w,c) for c in zip(*I)];sg=1 if dot(w,v0)>0 else -1;d=abs(dot(w,v0))-sum(abs(dot(n,c)) for c in U);assert d>0;ca=max(0,sg*dot(n,a));cb=max(0,sg*dot(n,b));T=rec['T'];assert d*T*T>ca+cb*T;return d

def classify(row):
 q,p,h=row;v0=[aa*(F(p,q)-r)+bb*(F(h,q)-u)-mm for aa,bb,mm in zip(Ia,Ib,Im)];rhs=[-float(s*vv) for vv in v0 for s in (1,-1)]+[0]*24
 sol=linprog([0]*12+[1],A_ub=ineq,b_ub=rhs,bounds=[(None,None)]*12+[(0,None)],method='highs');assert sol.success
 nums=[round(x*10**12) for x in sol.x[:12]];zfree=[F(x,10**12) for x in nums];zp=[vv-sum(H[j][k]*z for k,z in zip(free,zfree)) for j,vv in enumerate(v0)];slack=1-max(map(abs,zp+zfree))
 if slack>0:rec=dict(row=row,kind='feasible',nums=nums)
 else:
  w=[round((-sol.ineqlin.marginals[2*j]+sol.ineqlin.marginals[2*j+1])*10**12) for j in range(15)];n=[dot(w,c) for c in zip(*I)];sg=1 if dot(w,v0)>0 else -1;d=abs(dot(w,v0))-sum(abs(dot(n,c)) for c in U);assert d>0;ca=max(0,sg*dot(n,a));cb=max(0,sg*dot(n,b));lo,hi=0,1
  while d*hi*hi<=ca+cb*hi:hi*=2
  while hi-lo>1:
   mid=(lo+hi)//2
   if d*mid*mid>ca+cb*mid:hi=mid
   else:lo=mid
  rec=dict(row=row,kind='excluded',w=w,T=hi)
 exact_check(row,rec);return rec
out=[]
for i,row in enumerate(small+large):
 rec=classify(row);out.append(rec)
 if i<3:print('small',rec['kind'],rec.get('T'),flush=True)
 if i%50==0:print(i,Counter(x['kind'] for x in out),flush=True)
json.dump(out,open('cert1213.json','w'));print('DONE',Counter(x['kind'] for x in out), 'maxT large',max((x['T'] for x in out[3:] if x['kind']=='excluded'),default=0),'min permanent q',min(x['row'][0] for x in out[3:] if x['kind']=='feasible'),flush=True)
