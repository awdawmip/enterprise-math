"""Reconstruct point rows with PREFIX-1206 interval algorithm, PREFIX-1200 transfer. External auxiliary only."""
import sys,json
sys.set_int_max_str_digits(0)
from fractions import Fraction as F
from math import comb,prod,floor,ceil,isqrt
from pathlib import Path
from hashlib import sha256
from dataclasses import dataclass
D=json.load(open('recurrence1168.json'));assert sha256(Path('recurrence1168.json').read_bytes()).hexdigest()=='cd27dacff0697fa1a63a464270731312ae1250943a836829a1dc73478433a1d5'
ps=[[[F(x) for x in row] for row in p] for p in D['ps']];qs=list(map(F,D['qs']));es=list(map(F,D['es']));V=[[F(x) for x in row] for row in D['V']];nums=D['nums'];N=600
pb,qb=F(D['pbound']),F(D['qbound']);assert qb<1 and (pb+(N+3)*qb)/(N-1)<1
assert max(sum(map(abs,row)) for row in V)==4
assert sum(max(sum(map(abs,row)) for row in M) for M in ps[1:])==pb
assert sum(map(abs,qs[1:]))==qb
polys=[];tails=[];tm=F(127,100);degree=2*(N+2+10)
fall=lambda n,j:prod(range(n-j+1,n+1)) if n>=j else 0
rowbound=[sum(abs(w)*fall(2*k,j)*tm**(2*k-j) for rr in nums for k,w in enumerate(rr) if 2*k>=j) for j in range(3)]
for j in range(3,7):
 a=es[j];s=[[F(int(i==j)) for i in range(7)]]
 for n in range(1,N+1):
  rhs=[sum(sum(ps[k][i][l]*s[n-k][l] for l in range(7))-qs[k]*(n+a-k)*s[n-k][i] for k in range(1,min(n,3)+1)) for i in range(7)];row=[]
  for i,b in enumerate(es):
   den=n+a-b
   if den:row.append(rhs[i]/den)
   else:assert rhs[i]==0;row.append(F(0))
  s.append(row)
 T=max(abs(x) for row in s[-3:] for x in row);z=[[sum(V[i][l]*row[l] for l in range(7))/2**n for i in range(7)] for n,row in enumerate(s)];h=[[],[]]
 for n,row in enumerate(z):
  prev=z[n-1] if n else [F(0)]*7;fs=[row[2],-row[0]+6*row[1]+prev[2]/2-2*prev[3]]
  for k in range(2):
   den=a+n-k
   if den:h[k].append(-fs[k]/den)
   else:assert fs[k]==0;h[k].append(F(0))
 pol=[F(0)]*(degree+1);off=int(2*a)
 for n in range(N+1):
  for i,c in enumerate(z[n]+[h[0][n],h[1][n]]):
   for k,w in enumerate(nums[i]):
    if c and w:pol[off+2*(n+k)]+=c*w
 polys.append(pol);p=off+2*(N+1);ts=[]
 for j in range(3):
  ratio=tm**2/2*F(p+3-j,p+1-j)**j;assert ratio<1
  ts.append(64*T*F(1,2)**(N+1)*fall(p,j)*tm**(p-j)/(1-ratio))
 tails.append([sum(comb(j,k)*rowbound[k]*ts[j-k] for k in range(j+1)) for j in range(3)]);print('branch',a,'tail',*[float(t) for t in tails[-1]],flush=True)
for j in range(2):
 pol=[F(0)]*(degree+1)
 for k,w in enumerate(nums[7+j]):pol[2*(k+j)]=F(w)
 polys.append(pol);tails.append([F(0)]*3)
IG=10**350
@dataclass(frozen=True)
class I:
 l:int;h:int
 @staticmethod
 def f(a,b=None):return I(floor(F(a)*IG),ceil(F(a if b is None else b)*IG))
 def __add__(a,b):
  if not isinstance(b,I):b=I.f(b)
  return I(a.l+b.l,a.h+b.h)
 __radd__=__add__
 def __neg__(a):return I(-a.h,-a.l)
 def __sub__(a,b):return a+-b
 def __rsub__(a,b):return -a+b
 def __mul__(a,b):
  if not isinstance(b,I):b=I.f(b)
  k=[x*y for x in (a.l,a.h) for y in (b.l,b.h)];return I(min(k)//IG,-((-max(k))//IG))
 __rmul__=__mul__
 def reciprocal(a):
  assert a.l*a.h>0
  return I(floor(F(IG*IG,a.h)),ceil(F(IG*IG,a.l)))
 def __truediv__(a,b):return a*(b if isinstance(b,I) else I.f(b)).reciprocal()
 def __rtruediv__(a,b):return a.reciprocal()*b
 def __pow__(a,n):
  assert n>=0
  r=I.f(1)
  for _ in range(n):r=r*a
  return r
 def mid(a):return F(a.l+a.h,2*IG)
 def rad(a):return F(a.h-a.l,2*IG)
def evalp(p,j,t):
 out=I.f(0)
 for k in range(len(p)-1,j-1,-1):out=out*t+I.f(p[k]*fall(k,j))
 return out
pkt=json.load(open('anchor_compact.json'));cc=[F(int(x),10**120) for x in pkt['center']];W=[[F(int(x),10**140) for x in row] for row in pkt['weighted_columns_rows']];dr=[F(int(x),10**140) for x in pkt['rounding_radii']]
assert max(abs(cc[i])+sum(map(abs,W[i]))+dr[i] for i in range(6))<1
# Immutable PREFIX-1200 reference; conservative inherited transfer upper bound.
r=F(214400367204046439832747905320189591538351105920951930768238591471337001196383230818803498411200432422501758327432453042193295154917793200373576195103388377874069834379071773536565186642463405,10**190)
u=F(991410104376806546245006442360370506919542722555360711737697284896269484488367585294222716024940782340630143852236100072580526300115557959130838622261572449713083009121878408255217753146227053,10**190)
transfer=[F(1,10**250)]*2
J=json.load(open('fixture1141.json'));r0,u0,aj,am,dj=[F(J[k]) for k in ('r0','u','aj','am','dj')]
l=isqrt(floor(36*IG*IG/(1+r)));t=I(l,l+1);assert F(l,IG)**2<=36/(1+r)<=F(l+1,IG)**2<=tm**2
fs=[[evalp(p,j,t)+I.f(-tail[j],tail[j]) for p,tail in zip(polys,tails)] for j in range(3)]
D0=198/t**2+216/(4-t**2)+216/(16-t**2);alpha=36/t**2-2+(1-t**2/36)*D0/2;beta=9/t-t/4
rows=[fs[0],[beta*a+(alpha-u)*b for a,b in zip(fs[2],fs[1])]]
centers=[sum(a*b for a,b in zip(row,cc)) for row in rows];cols=[[sum(row[i]*W[i][j] for i in range(6)) for row in rows] for j in range(6)]+[[row[i]*dr[i] for row in rows] for i in range(6)]
centers=[c+I.f(a*(r-r0)+b*(u-u0)) for c,a,b in zip(centers,[-aj,-dj],[F(0),am])]
old=json.load(open('grid1220c.json'));G=old['G'];S=G
m=[floor(S*c.mid()) for c in centers];C=[[floor(S*c.mid()) for c in col] for col in cols];e=[ceil(S*(centers[i].rad()+sum(c[i].rad() for c in cols)+transfer[i]))+13 for i in range(2)]
print('point radii',e, 'grid',len(str(G))-1,flush=True)
for i in range(2):
 pay=abs(m[i]-old['m'][i])+sum(abs(c[i]-d[i]) for c,d in zip(C,old['cols']))+e[i]
 print('nesting row',i,float(F(pay,old['e'][i])),flush=True);assert 5*pay<=3*old['e'][i]
old['m'][:2]=m;old['e'][:2]=e
for c,d in zip(C,old['cols']):d[:2]=c
json.dump(old,open('grid1222.json','w'));print('PASS actual reconstruction and 60 percent nesting',flush=True)
