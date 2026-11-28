import sys,json,hashlib
from pathlib import Path
from fractions import Fraction as F
from math import gcd,lcm
sys.set_int_max_str_digits(0)
D=json.load(open('grid1167b.json'));E=json.load(open('point1168.json'));G=D['G'];assert G==10**170
m,e,C=[E[k] for k in ('m','e','cols')];assert len(m)==len(e)==15 and len(C)==12 and all(len(c)==15 for c in C)
for i in range(15):
    pay=abs(m[i]-D['m'][i])+sum(abs(c[i]-d[i]) for c,d in zip(C,D['cols']))+e[i]
    assert 0<e[i] and pay<=D['e'][i]
    if i<2:print('row',i,'nested budget ratio',float(F(pay,D['e'][i])))
    else:assert pay==D['e'][i] and m[i]==D['m'][i] and all(c[i]==d[i] for c,d in zip(C,D['cols']))
    if i<2:assert e[i]==E['point_error'][i]+E['transfer'][i]
U=C+[[e[i] if i==j else 0 for i in range(15)] for j in range(15)]
fixture=json.load(open('fixture1141.json'));K,H,aj,am,dj,r,u=[F(fixture[k]) for k in ('K','H','aj','am','dj','r0','u')];assert K>=0 and H>=0
A=[-G*aj,-G*dj]+[0]*13; B=[0,G*am]+[0]*13
dot=lambda a,b:sum(x*y for x,y in zip(a,b))
# Exact max-volume pivoting; no LP or floating-point arithmetic enters the certificate.
piv=list(range(12,27));inv=[[F(int(i==j),e[i]) for j in range(15)] for i in range(15)];T=[[dot(row,c) for c in U] for row in inv]
while True:
    v,i,j=max((abs(T[i][j]),i,j) for i in range(15) for j in range(27) if j not in piv)
    if v<=1:break
    p=T[i][j];T[i]=[x/p for x in T[i]];inv[i]=[x/p for x in inv[i]]
    for k in range(15):
        if k==i:continue
        s=T[k][j];T[k]=[a-s*b for a,b in zip(T[k],T[i])];inv[k]=[a-s*b for a,b in zip(inv[k],inv[i])]
    piv[i]=j
assert all(dot(inv[i],U[j])==T[i][j] for i in range(15) for j in range(27))
assert all(T[i][j]==int(i==k) for i in range(15) for k,j in enumerate(piv))
prior=json.load(open('classify1166.json')); L,Q=prior['L'],prior['Q'];assert (L,Q)==(10**154,10**99)
lines=prior['remaining']; assert len(lines)==8 and len(set(map(tuple,lines)))==8
assert all(0<q<=Q and gcd(q,p)==1 for q,p,h in lines)
# Verify old/new common parameter coefficients, then use both signs of one normal.
def ratio(n,line):
    q,p,h=line;a,b,z=dot(n,A),dot(n,B),dot(n,m);d=a*(F(p,q)-r)+b*(F(h,q)-u)-z
    aa,bb=(a,b) if d>=0 else(-a,-b)
    S=sum(abs(dot(n,c)) for c in U)+K*max(0,-aa)/L**2+H*max(0,bb)/L
    assert S>0
    return abs(d)/S
best=max(inv,key=lambda n:min(ratio(n,line) for line in lines))
den=lcm(*(x.denominator for x in best));normal=[int(x*den) for x in best];g=gcd(*normal);normal=[x//g for x in normal]
assert dot(normal,A)!=0 or dot(normal,B)!=0
ratios=[ratio(normal,line) for line in lines];assert min(ratios)>81
for (q,p,h),v in zip(lines,ratios): print('q',q,'ratio',float(v))
json.dump(dict(L=L,Q=Q,normal=list(map(str,normal)),ratios=list(map(str,ratios)),lines=lines,point_sha256=hashlib.sha256(Path('point1168.json').read_bytes()).hexdigest()),open('certificate1168.json','w'),indent=2)
print('8/8 exact common signed exclusions; minimum',float(min(ratios)))
