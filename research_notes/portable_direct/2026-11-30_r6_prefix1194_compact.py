from fractions import Fraction as F
from pathlib import Path
from hashlib import sha256
import json,sys
sys.set_int_max_str_digits(0)
exec(Path('verify1193.py').read_text().split("D=json.load(open('grid1191.json'))")[0])
D=json.load(open('grid1191.json')); E=json.load(open('grid1194.json')); G=E['G']
assert G==D['G']==10**190
m,e,C=[E[k] for k in ('m','e','cols')]
assert len(C)==12 and all(x>0 for x in e)
for i in range(15):
    assert abs(m[i]-D['m'][i])+sum(abs(c[i]-d[i]) for c,d in zip(C,D['cols']))+e[i]<=D['e'][i]
assert sha256(Path('result1193_all.json').read_bytes()).hexdigest()=='500be75b0f5fd5c5b79490c2f8aeec08799aa88eb2a69e8fd9fcebf4531f8bed'
R=json.load(open('result1193_all.json')); L=10**176; assert R['L']==L and R['Q']==10**116 and len(R['rows'])==43
D=json.load(open('fixture1141.json'));r,u,aj,am,dj,K,H=[F(D[k]) for k in ('r0','u','aj','am','dj','K','H')]
A=[-G*aj,-G*dj]+[0]*13; B=[0,G*am]+[0]*13
U=C+[[e[i] if i==j else 0 for i in range(15)] for j in range(15)]
a=[-x*K/L**2 for x in A]; b=[x*H/L for x in B]
Z=inv([U[j] for j in [5,0,3,15,16,4,1,19,20,21,22,23,2,25,26]])
cert=[[122794298,11,1],[100000000,3,-1],[100000000,3,-1],[100000000,10,-1],[100000000,3,1],[100000000,3,-1],[154389496,11,1],[100000000,4,-1],[187865033,3,1],[100000000,3,1],[100000000,10,-1],[100000000,3,-1],[100000000,3,1],[100000000,3,-1],[144757478,11,1],[690380251,7,1],[172912993,3,1],[100000000,3,-1],[100000000,3,1],[100000000,11,-1],[100000000,3,-1],[100000000,11,1],[100000000,3,1],[100000000,3,1],[100000000,10,1],[163263424,11,1],[100000000,3,1],[139626165,11,1],[100000000,3,-1],[366233686,9,1],[100000000,3,-1],[100000000,3,1],[164886892,3,1],[100000000,10,-1],[104467808,3,1],[100000000,3,-1],[100000000,3,-1],[100000000,3,1],[119037723,3,1],[100000000,3,-1],[100000000,3,1],[100000000,10,-1],[100000000,11,1]]
assert len(cert)==len(R['rows'])
for (q,p,h),(k,j,s) in zip(R['rows'],cert):
    v=[x*(F(p,q)-r)+y*(F(h,q)-u)-w for x,y,w in zip(A,B,m)]
    n=[s*x for x in Z[j]]
    d=dot(n,v)-sum(abs(dot(n,c)) for c in U)
    ca=max(0,dot(n,a));cb=max(0,dot(n,b))
    assert d>0 and d*k*k>cb*k*10**8+ca*10**16
assert max(c[0] for c in cert)==690380251
print('PASS 43')
