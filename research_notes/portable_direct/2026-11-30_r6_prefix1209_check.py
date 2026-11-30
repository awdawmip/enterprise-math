"""PREFIX-1209 exact check, requiring advance1209 and the parent frozen input files.
The saved integer chart is independently checked; no LLL or LP is needed.
"""
from advance1209 import *
V=[[-547674996303735209184581723353823624361807608564897611401848292834, 715441116516721502625922507872112848172632044390219323392341127535, -149195663306254552594295541949102798714608790738832546407577681967], [1002842428284153087803108756552680627413101434598375193877994982368, -1291741149847473076935846002737193623583085195460947579424525158678, 269234044921116441489456252137865280377245612793655200444906644561], [701165308531824958411398221930962505732954639035460332855437247807, -906532428219573102373281891883905372358584647401094054352238938486, 188972486340655677648643458738430160641543535323722486685306649472]]
W=inv(list(zip(*V)));assert all(x.denominator==1 for row in W for x in row);W=[list(map(int,row)) for row in W]
assert all(dot(v,w)==int(i==j) for i,v in enumerate(V) for j,w in enumerate(zip(*W)))
qstar=138184930195555265715956331517197534214663579058626818542435942682081105743185711942904732689811205398987303662237393780763584254
cases=[(129,10**13,795,667),(129,10**14,418,355),(129,0,370,315),(130,10**15,381500,317361),(130,0,377281,313908)]
base=None
for k,t,count,pc in cases:
 P,J=polygon(F(t));Q=10**k;assert len(P)>=3
 active=[(x,y,z) for x,y,z in J if any(x*p+y*q==z for p,q in P)]
 orient=[]
 for aa,bb in zip(P,P[1:]+P[:1]):
  assert aa!=bb and any(x*aa[0]+y*aa[1]==z==x*bb[0]+y*bb[1] for x,y,z in active)
  ds=[(bb[0]-aa[0])*(cc[1]-aa[1])-(bb[1]-aa[1])*(cc[0]-aa[0]) for cc in P];assert all(x>=0 for x in ds) or all(x<=0 for x in ds);assert any(ds);orient.append(1 if max(ds)>0 else -1)
 assert len(set(orient))==1
 # Active edge halfplanes cut out P; all original constraints hold on its vertices.
 rows,box=enum(P,active,V,W,Q,0);other,b2=enum(P,active,V,W,Q,1);assert rows==other and box==b2 and len(set(rows))==len(rows)==count
 prim=[z for z in rows if gcd(*z)==1];assert len(prim)==pc and prim[0][0]==qstar and all(0<z[0]<=Q for z in rows)
 if k==129 and t==0:base=prim[:12]
 print('PASS',k,t,count,pc,box,flush=True)
piv=[1,0,14,15,16,4,3,2,20,21,22,5,24,25,26];free=[j for j in range(27) if j not in piv];I=inv([U[j] for j in piv])
nums={0:[-942355591986,-942355591986,942355591986,-942355591986,-942355591986,942355591986,942355591986,942355591986,942355591986,-942355591986,-942355591986,942355591986],1:[-920859487926,-920859487926,920859487926,920859487926,920859487926,920859487926,920859487926,920859487926,920859487926,-920859487926,920859487926,-920859487926],2:[760720336871,760720336871,-760720336871,760720336871,760720336871,-760720336871,-760720336871,-760720336871,-760720336871,760720336871,760720336871,-760720336871],4:[685369414157,685369414157,-685369414157,685369414157,685369414157,-685369414157,-685369414157,-685369414157,-685369414157,685369414157,-685369414157,685369414157],8:[525924629414,525924629414,-525924629414,525924629414,525924629414,-525924629414,-525924629414,-525924629414,-525924629414,525924629414,525924629414,-525924629414],11:[642947216469,642947216469,-642947216469,642947216469,642947216469,-642947216469,-642947216469,-642947216469,-642947216469,642947216469,-642947216469,642947216469]}
for ix,nn in nums.items():
 q,p,h=base[ix];v0=[aa*(F(p,q)-r)+bb*(F(h,q)-u)-mm for aa,bb,mm in zip(A,B,m)];z=[F(0)]*27
 for j,k in zip(free,nn):z[j]=F(k,10**12)
 rhs=[v0[i]-sum(z[j]*U[j][i] for j in free) for i in range(15)]
 for j,n in zip(piv,I):z[j]=dot(n,rhs)
 assert all(sum(z[j]*U[j][i] for j in range(27))==v0[i] for i in range(15));delta=1-max(map(abs,z));assert delta>F(5,100)
 print('PASS permanent',ix,float(delta),flush=True)
 if ix==0:
  g=gcd(q,h);assert g==2;w=[F(0)]*27
  for j,n in zip(piv,I):w[j]=dot(n,A)
  assert all(sum(w[j]*U[j][i] for j in range(27))==A[i] for i in range(15))
  N=floor(max(map(abs,w))/(q*delta))+1;assert N==51985117941730296861014683206893428770178167526114700034201363876523
  n0=((N+g-1)//g)*g
  for n in (n0,n0+g,n0+2*g):
   row=(n*q,n*p+1,n*h);assert gcd(*row)==1;zn=[a+b/(n*q) for a,b in zip(z,w)];assert max(map(abs,zn))<1
   assert all(sum(zn[j]*U[j][i] for j in range(27))==A[i]*(F(row[1],row[0])-r)+B[i]*(F(row[2],row[0])-u)-m[i] for i in range(15))
  print('PASS infinite primitive family threshold',N,'gcd',g,flush=True)
print('PASS five exact complete outer enumerations and six permanent primal witnesses',flush=True)
