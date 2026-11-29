"""Fixed exact verification of PREFIX-1180; run with PREFIX-1179 evidence files."""
from pathlib import Path
from hashlib import sha256
from fractions import Fraction as F
import json,sys
sys.set_int_max_str_digits(0)
assert sha256(Path('compact1179.py').read_bytes()).hexdigest()=='0850db0af335ffe63ef4620a61a3648628aba15930889d95435a06e835a34957'
exec(Path('compact1179.py').read_text())
assert set(rem)=={359,1066,2013,3391,5152,5321,6053,7593}
for i,delta in [(2,-36285),(5,-29104),(13,40776),(14,-23025)]:
    assert abs(delta)+2424<=e[i]
    m[i]+=delta;e[i]=2424
if Path('grid1180.json').exists():
    D=json.load(open('grid1180.json'));assert (m,e,C)==(D['m'],D['e'],D['cols'])
for i,delta in enumerate([107,107,107,108,10,107,109,107,108,110,110,109,10],2):
    assert abs(delta)+19<=e[i]
    m[i]+=delta;e[i]=19
if Path('grid1180_tight.json').exists():
    D=json.load(open('grid1180_tight.json'));assert (m,e,C)==(D['m'],D['e'],D['cols'])
U=C+[[e[j] if j==k else 0 for j in range(15)] for k in range(15)]
cols=U+[[x/2 for x in a],[x/2 for x in b]]
piv=[5,0,3,15,16,4,1,19,20,28,22,23,2,25,26]
N=inv([cols[j] for j in piv]); ratios=[]
for i in sorted(rem):
    q,p,h=records[i];v=[x*(F(p,q)-r)+y*(F(h,q)-u)-z for x,y,z in zip(A,B,m)]
    w=[x-y/2-z/2 for x,y,z in zip(v,a,b)]
    ratio,n=max((abs(dot(n,w))/sum(abs(dot(n,c)) for c in cols),tuple(n)) for n in N if dot(n,A) or dot(n,B))
    if dot(n,w)<0:n=tuple(-x for x in n)
    assert dot(n,v)>sum(abs(dot(n,c)) for c in U)+max(0,dot(n,a))+max(0,dot(n,b))
    assert ratio>13
    ratios.append(ratio)
    print(i, 'PASS',float(ratio))
print('all eight excluded for L>=10^158, q<=10^103; min centered support ratio',float(min(ratios)))
