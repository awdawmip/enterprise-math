"""Exact conditional affine transfer rebasing, frozen 1197 outer section."""
from fractions import Fraction as F
from itertools import product
from math import floor,ceil
import json
import verify1197 as v
# PREFIX-1134 outward intervals, denominator 10^105.
def iv(a,b):return F(a,10**105),F(b,10**105)
T=iv(1266599956442196041639964782853890216131258487697770259410853077627591217922599737089303517988420000000000,1266599956442196041639964782853890216131258487697770259410853077627591217922599737089303525815110000000000)
R=iv(21440036720404643983274790532018959153835110592095193076823859147133700119638323081880349841100411496668818,21440036720404643983274790532018959153835110592095193076823859147133700119638323081880349841139672589734734)
C=iv(99141010437680654624500644236037050691954272255536071173769728489626948448836758529422271602430720014911701,99141010437680654624500644236037050691954272255536071173769728489626948448836758529422271602557424935226385)
A=iv(-9569233600936582651958077026760045106904115554464390107913128343202144076190498406799965404961218882392108605446650,-9569233600936582651958077026760045106904115554464390107913128343202144076190498406799957851945437938653159896284406)
D=iv(1022656134196769356309490282207209548354199598073097791755934704095168649257657053637392827497261861295742685585890653,1022656134196769356309490282207209548354199598073097791755934704095168649257657053637394722629298357953257238280672252)
s=iv(-86475396331027825912741807900989865704039534679276297351988810794235233872300871520614479281357363745438052,-86475396331027825912741807900989865704039534679276297351988810794235233872300871520614479281357363745438051)
c0=F(99141010437680654624500644236037050691954272255536071173769728489626948448836758529422271602132720000000000,10**105)
def mul(a,b):
 z=[x*y for x,y in product(a,b)];return min(z),max(z)
def mid(a):return sum(a)/2
def mag(a):return max(map(abs,a))
def sub(a,x):return a[0]-x,a[1]-x
DG=tuple(x+y for x,y in zip(D,mul(s,A)));J=(-T[1]**3/72,-T[0]**3/72);AJ=mul(A,J);DJ=mul(DG,J)
assert (v.am,v.aj,v.dj)==(mid(A),mid(AJ),mid(DJ))
# Coarse inherited F'' jet valid for actual density over the wider 8800 interval.
T8=tuple(F(x,10**85) for x in (12665999564421960416399647828538902161312584876977702594108530776275912179225997236195,12665999564421960416399647828538902161312584876977702594108530776275912179225997505753))
F2=tuple(F(x,10**85) for x in (429882176651344883611298491573554677298743896928210022757085440384882789051434226072560438796362,429882176651344883611298491573554677298743896928210022757085440384882789051434245527385599578969))
assert T8[0]<=T[0]<=T[1]<=T8[1] and mag(F2)<10**11
# No-scale actual rho,c polygon, not the p/q,h/q scale envelope.
P,forms=v.polygon(F(0));assert len(P)==13
assert all(R[0]<=x<=R[1] and C[0]<=y<=C[1] for x,y in P)
S=10**190
ref=[F(floor(S*sum(p[i] for p in P)/len(P)),S) for i in range(2)];r,u=ref
assert all(a*r+b*u<=h for a,b,h in forms)
assert T[0]**2<=36/(1+r)<=T[1]**2
assert all(T[0]**2<=36/(1+x)<=T[1]**2 for x,y in P)
# For F(r_ref), and G_u(t(r_ref)), keep the old midpoint linear coefficients.
# New second derivative wrt rho differs from the c0 derivative by (c0-u)*F''*J.
DJnew=tuple(x+y for x,y in zip(DJ,mul(mul((c0-u,c0-u),F2),J)))
B0=max(abs(k*(x-r)) for (x,y),k in product(P,sub(AJ,v.aj)))
B1=max(abs(k*(y-u)+j*(x-r)) for (x,y),k,j in product(P,sub(A,v.am),sub(DJnew,v.dj)))
# Conservative 10^-173 final point grid: 13 floor errors + one interval radius unit.
assert B0<F(1,10**250) and B1<F(1,10**250)
assert F(14,10**173)+B0<F(645,10**173) and F(14,10**173)+B1<F(6707,10**173)
res=dict(reference=[str(x) for x in ref],vertices=len(P),widths=[str(max(p[i] for p in P)-min(p[i] for p in P)) for i in range(2)],transfer=[str(B0),str(B1)],old_offset=[str(r-v.r),str(u-v.u)],point_grid='10^173',conditional_only=True)
json.dump(res,open('transfer1200.json','w'),indent=2)
print('reference numerator',*[floor(x*S) for x in ref],sep='\n')
print('widths',*[float(F(x)) for x in res['widths']]);print('old offset',*[float(F(x)) for x in res['old_offset']]);print('new transfer',float(B0),float(B1));print('strict target budget passed if point payment <= 14/10^173')
# Narrowing the section with the old reference does not lower the historical integer transfer payments.
oldP=[(x-v.r,y-v.u) for x,y in P]
old0=max(abs(k*x) for (x,y),k in product(oldP,sub(AJ,v.aj)))
old1=max(abs(k*y+j*x) for (x,y),k,j in product(oldP,sub(A,v.am),sub(DJ,v.dj)))
assert (ceil(old0*10**170),ceil(old1*10**170))==(1,81)
print('old-reference transfer arithmetic',float(old0),float(old1))
# Exact permanent obstruction in the actually unchanged high-grid model.
from hashlib import sha256
from pathlib import Path
assert sha256(Path('grid1197_hi.json').read_bytes()).hexdigest()=='aff93d14946ab003469144c6e6dd0baea96b781401645416b0ecb85744188ab1'
M=json.load(open('grid1197_hi.json'));m,e,cols=[M[k] for k in ('m','e','cols')];factor=M['G']//v.G;AA,BB=[[factor*x for x in l] for l in (v.A,v.B)]
U=cols+[[e[i] if i==j else 0 for i in range(15)] for j in range(15)]
rec=json.load(open('diagnosis_hi_zero1197.json'))['records'][0];q,p,h=map(int,rec['line']);assert [q,p,h]==json.load(open('verified1197.json'))[0]['rows'][0] and rec['kind']=='feasible'
z=list(map(F,rec['z']));assert len(z)==len(U) and max(map(abs,z))<1
assert all(v.dot(z,row)==a*(F(p,q)-v.r)+b*(F(h,q)-v.u)-c for row,a,b,c in zip(zip(*U),AA,BB,m))
print('minimum q permanent witness',q,'slack',float(1-max(map(abs,z))))
