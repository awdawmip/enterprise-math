"""Exact certificate verifier, no LP and no numerical decision. Run beside frozen PREFIX-1176 inputs."""
from fractions import Fraction as F
from hashlib import sha256
from pathlib import Path
from math import lcm
import json,sys
sys.set_int_max_str_digits(0)
HULL = [
    (5329, [9933339924, -9933339924, 9933339924, -9933339924, 9933339924, -9933339924, -9933339924, 9933339924, 353392677, 9933339924, 4695334135, -5274586011]),
    (4121, [-9786614421, 9786614421, -9786614421, 9786614421, -9786614421, 9786614421, -9786614421, 9786614421, 9786614421, -9786614421, -2494094264, 9786614421]),
    (1141, [-9735145144, -9735145144, -9735145144, -9735145144, -9735145144, 9735145144, -9735145144, 9735145144, 9735145144, -9735145144, -9735145144, 9735145144]),
    (5834, [-9994944411, -9994944411, -9994944411, -9994944411, -9994944411, 9994944411, -9994944411, 9994944411, 9994944411, -9994944411, -9994944411, 9994944411]),
    (7698, [-9692557558, -9692557558, -9692557558, -9692557558, -9692557558, 9692557558, -9692557558, 9692557558, 9692557558, -9692557558, -9692557558, 9692557558]),
    (6736, [-9753367329, -9753367329, -9753367329, -9753367329, -9753367329, 9753367329, -9753367329, 9753367329, 9753367329, -9753367329, -9753367329, 9753367329]),
    (2546, [9927494716, 9927494716, -9927494716, -9927494716, -9927494716, 9927494716, -9927494716, 9927494716, 9927494716, -9927494716, -5542367294, 9927494716]),
    (4143, [9970966139, 9970966139, 9970966139, -9970966139, -9970966139, 9970966139, -9970966139, 9970966139, 9970966139, -9970966139, 9970966139, 9970966139]),
    (1638, [9999741533, 9999741533, 9999741533, -9999741533, -9999741533, 9999741533, -9999741533, 9999741533, 9999741533, -9999741533, 9999741533, 9999741533]),
    (7019, [9927177519, 9927177519, 9927177519, 9927177519, 9927177519, -9927177519, -9927177519, 9927177519, -2183265716, 9927177519, 9927177519, -5253662350]),
    (4967, [9905142629, 9905142629, 9905142629, 9905142629, 9905142629, -9905142629, -9905142629, 9905142629, -9905142629, 9905142629, 9905142629, -5219767379]),
    (378, [9986221330, 9986221330, 9986221330, 9986221330, 9986221330, -9986221330, -9986221330, 9986221330, -9986221330, 9986221330, 9986221330, -5359006016]),
    (359, [9381825528, -9381825528, 9381825528, -9381825528, 9381825528, -9381825528, -9381825528, 9381825528, -9381825528, 9381825528, 8948081908, -4346871569]),
    (3849, [9879755176, 9879755176, 9879755176, 9879755176, 9879755176, -9879755176, -9879755176, 9879755176, -9879755176, 9879755176, 9879755176, -5183953213]),
    (3908, [9917586254, -9917586254, 9917586254, -9917586254, 9917586254, -9917586254, -9917586254, 9917586254, -3687983476, 9917586254, 6880818240, -5248074680]),
]
LAM = [[0, 0, -4495734223, 0, 0, -14576049, 0, 0, 0, 0, 0, -4980657827, 0, 0, 0], [0, 0, -1441949455, 0, 0, -539, 0, 0, 3817426268, 0, -3538650413, 0, 1201904863, 0, 0], [0, 0, 0, 0, 0, 0, 0, -7819204502, 0, 0, 0, 1888512501, 0, 0, 0], [0, 0, -2460144937, 0, 0, -5218367, 0, 0, 4913842989, 0, -2591177230, 0, 0, 0, 0], [0, 0, 0, 0, 0, 0, 0, 0, 2243296699, 0, -4834315210, 0, 2876570339, 0, 0]]
PIV = [5, 0, 14, 3, 16, 17, 1, 19, 20, 2, 22, 23, 24, 4, 26]
for p,h in [('grid1175.json','29f3d0415ec9b87b520c203636325baba8cba5453060a450028d60e82cce9874'),('section1171.json','6a4b8e85a39baf6285a29a40bce03a3cb0e34c72dfdf76dc6b52213dfb47fa73'),('fixture1141.json','cb38649b5a98a767b9658c9792af8d21f66b1c2f9290d1e7160b6cc602b6481a'),('threshold1176.json','b368bc14aa2a56096cf3ff0caa4b58c6fce171ab4bce635c7e238ffeb42ec61e')]:
    assert sha256(Path(p).read_bytes()).hexdigest()==h
D=json.load(open('grid1175.json'));G=D['G'];m,e,C=[D[k] for k in ('m','e','cols')];U=C+[[e[j] if j==k else 0 for j in range(15)] for k in range(15)]
D=json.load(open('fixture1141.json'));r,u,aj,am,dj,K,H=[F(D[k]) for k in ('r0','u','aj','am','dj','K','H')];assert K>=0 and H>=0
A=[-G*aj,-G*dj]+[0]*13;B=[0,G*am]+[0]*13
R=json.load(open('section1171.json'))['runs'][1];L=R['L'];records=R['records'];assert (L,R['Q'],len(records))==(10**158,10**103,7768)
a=[-x*K/L**2 for x in A];b=[x*H/L for x in B]
def dot(x,y):return sum(a*b for a,b in zip(x,y))
def inv(cols):
    d=len(cols);T=[[F(cols[j][i]) for j in range(d)]+[F(int(i==j)) for i in range(d)] for i in range(d)]
    for k in range(d):
        j=next(j for j in range(k,d) if T[j][k]);T[k],T[j]=T[j],T[k];p=T[k][k];T[k]=[x/p for x in T[k]]
        for j in range(d):
            if j!=k:
                p=T[j][k];T[j]=[x-p*y for x,y in zip(T[j],T[k])]
    assert all(T[i][j]==int(i==j) for i in range(d) for j in range(d));return [row[d:] for row in T]
N=inv([U[i] for i in PIV]);W=[[dot(n,col) for col in U] for n in N];non=[j for j in range(27) if j not in PIV]
assert all(W[i][j]==int(i==k) for k,j in enumerate(PIV) for i in range(15))
def target(i):
    q,p,h=records[i];return [x*(F(p,q)-r)+y*(F(h,q)-u)-z for x,y,z in zip(A,B,m)]
def icoeff(n):
    A0=dot(n,A);B0=dot(n,B);Z=A0*r+B0*u+dot(n,m)+sum(abs(dot(n,col)) for col in U)+max(0,dot(n,a))+max(0,dot(n,b));den=lcm(A0.denominator,B0.denominator,Z.denominator);return tuple(int(x*den) for x in (A0,B0,Z))
def hit(co,i):
    q,p,h=records[i];x,y,z=co;return x*p+y*h>z*q
oldn=list(map(F,json.load(open('threshold1176.json'))['normal']));old=[icoeff([sg*x for x in n]) for n in [oldn]+N for sg in (1,-1)]
rem=[i for i in range(len(records)) if not any(hit(co,i) for co in old)];assert len(rem)==403
for lam in LAM:
    n=[sum(lam[j]*N[j][i] for j in range(15)) for i in range(15)];assert dot(n,A) or dot(n,B);co=icoeff(n);rem=[i for i in rem if not hit(co,i)]
assert len(rem)==388
# Exact zero-scale certificates at 15 convex hull vertices.
slack=F(1)
for i,ints in HULL:
    v=target(i);w=[dot(n,v) for n in N];z=[F(0)]*27
    for j,k in zip(non,ints):z[j]=F(k,10**10)
    for row,j in enumerate(PIV):z[j]=w[row]-sum(W[row][k]*z[k] for k in non)
    assert [dot(row,z) for row in zip(*U)]==v and max(map(abs,z))<1
    slack=min(slack,1-max(map(abs,z)))
def point(i):
    q,p,h=records[i];return F(p,q),F(h,q)
def cross(a,b,c):return (b[0]-a[0])*(c[1]-a[1])-(b[1]-a[1])*(c[0]-a[0])
hull=[point(i) for i,_ in HULL];edges=list(zip(hull,hull[1:]+hull[:1]));assert all(cross(hull[i-2],hull[i-1],hull[i])>0 for i in range(len(hull)))
trans=[1328,6530,1975];assert set(trans)<=set(rem)
permanent=[i for i in rem if i not in trans];assert len(permanent)==385
assert set(i for i,_ in HULL)<=set(permanent)
assert all(cross(a0,b0,point(i))>=0 for i in permanent for a0,b0 in edges)
print('exact permanent hull PASS',len(permanent),'vertices',len(hull),'min vertex slack',float(slack))
# Exact parametric facet proof from PREFIX-1176, including equality.
free0=[0,1,2,3,4,5,14,16,19,20,22,23,25,26];free1=[0,1,2,3,4,5,14,15,16,20,22,23,25,26]
for i,free,lo,hi in [(1328,free0,683943794,683943795),(6530,free0,319658378,319658379),(1975,free1,109589806,109589807)]:
    fixed={j:(1 if j in [6,7,8,9,10,18,21] else -1) for j in range(27) if j not in free};v=target(i);M=inv([U[j] for j in free]+[b]);n=M[-1];assert dot(n,b)==1 and all(dot(n,U[j])==0 for j in free) and all(s*dot(n,U[j])>=0 for j,s in fixed.items())
    d=dot(n,v)-sum(abs(dot(n,col)) for col in U);c=dot(n,a);assert d>0
    base=[x-sum(s*U[j][k] for j,s in fixed.items()) for k,x in enumerate(v)]
    for alpha in (0,1):
        x=[dot(w,[y-alpha*aj for y,aj in zip(base,a)]) for w in M];assert x[-1]==d-alpha*c and x[-1]>0 and max(map(abs,x[:-1]))<=1
        z=[F(fixed[j]) if j in fixed else x[free.index(j)] for j in range(27)];assert [dot(row,z)+alpha*aj+x[-1]*bj for row,aj,bj in zip(zip(*U),a,b)]==v
    def sep(t):return d*t*t>t+max(0,c)
    assert not sep(F(lo,10**8)) and sep(F(hi,10**8)) and not sep(F(1))
    print('exact transition PASS',i,lo,hi)
assert all(records[i][0]<=records[i+1][0] for i in range(len(records)-1));assert min(rem)==19 and min(permanent)==19
print('complete inherited list PASS: 7380 excluded, 385 permanent, 3 finite-only; minimum q',records[19][0])
