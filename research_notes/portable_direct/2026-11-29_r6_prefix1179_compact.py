"""PREFIX-1179 exact certificate; use frozen PREFIX-1178 inputs and quotient source."""
from hashlib import sha256
from pathlib import Path
from fractions import Fraction as F
import json,sys
sys.set_int_max_str_digits(0)
assert sha256(Path('quotient1178.py').read_bytes()).hexdigest()=='0ba1945c23c26b507f226477dc2406fdced1a10285768d6e0dd8ab756364597b'
assert sha256(Path('zero1177.json').read_bytes()).hexdigest()=='adec275219661073d0f8cf46065943ef3b7eded42aafc915ea8aadc29017adc1'
exec(Path('quotient1178.py').read_text().split('results=[]')[0])
# The preceding verified source supplies frozen hashes, C, A, B, a, b, inv, dot, and full.
# Six actual analytic changes on the 10^170 grid; other coordinates unchanged.
for j,delta in [(4,31475),(7,-40033),(8,46155),(10,-37014),(11,-44954),(12,-46854)]:
    assert abs(delta)+2424<=e[j]
    m[j]+=delta;e[j]=2424
if Path('grid1179.json').exists():
    new=json.load(open('grid1179.json'));assert (m,e,C)==(new['m'],new['e'],new['cols'])
ids=sorted(permanent+[1328,6530,1975]);assert len(ids)==388
U=C+[[e[j] if j==k else 0 for j in range(15)] for k in range(15)]
PIV=[5,0,14,3,16,17,1,19,20,21,22,23,2,4,26]
N=inv([U[j] for j in PIV]);non=[j for j in range(27) if j not in PIV]
assert all(dot(n,U[j])==int(i==k) for i,n in enumerate(N) for k,j in enumerate(PIV))
def coeff(n):
    x,y=dot(n,A),dot(n,B);z=x*r+y*u+dot(n,m)+sum(abs(dot(n,c)) for c in U)+max(0,dot(n,a))+max(0,dot(n,b))
    assert x or y
    den=lcm(x.denominator,y.denominator,z.denominator)
    return tuple(int(t*den) for t in (x,y,z))
def hit(co,i):
    q,p,h=records[i];x,y,z=co;return x*p+y*h>z*q
def prune(ids,norms):
    co=[coeff([sg*x for x in n]) for n in norms if dot(n,A) or dot(n,B) for sg in (1,-1)]
    return [i for i in ids if not any(hit(c,i) for c in co)]
rem=prune(ids,full);assert len(rem)==51
rem=prune(rem,N);assert len(rem)==9
n=[-12341451291*N[5][k]-122682732158*N[8][k]+447257155179*N[11][k] for k in range(15)]
rem=prune(rem,[n]);assert len(rem)==8
FIXED={
359:[998064116104,-998064116104,998064116104,-998064116104,998064116104,-998064116104,-998064116104,-998064116104,-998064116104,998064116104,621749654009,-535235248727],
1066:[725346677761,-725346677761,725346677761,-725346677761,725346677761,-725346677761,-725346677761,-725346677761,-413180883779,725346677761,-725346677761,-77247313466],
2013:[638877861123,638877861123,-638877861123,-638877861123,638877861123,-638877861123,-638877861123,-638877861123,638877861123,638877861123,-638877861123,67938081856],
3391:[629565421853,629565421853,-629565421853,-629565421853,629565421853,-629565421853,-629565421853,-629565421853,629565421853,-629565421853,629565421853,394399770421],
5152:[741862072667,741862072667,741862072667,741862072667,741862072667,-741862072667,-741862072667,-741862072667,-209964507257,741862072667,-741862072667,-104995019712],
5321:[-962948827973,962948827973,-962948827973,962948827973,-962948827973,-962948827973,-962948827973,-962948827973,962948827973,-962948827973,962948827973,962948827973],
6053:[-613372454588,-613372454588,-613372454588,-613372454588,-613372454588,613372454588,-613372454588,-613372454588,613372454588,-613372454588,4364337210,613372454588],
7593:[680622831133,-680622831133,680622831133,-680622831133,680622831133,-680622831133,-680622831133,-680622831133,563228516807,680622831133,-283591815926,-2170901049]}
assert set(rem)==set(FIXED)
W=[[dot(n,c) for c in U] for n in N];slack=F(1)
for i,ints in FIXED.items():
    q,p,h=records[i];v=[x*(F(p,q)-r)+y*(F(h,q)-u)-z for x,y,z in zip(A,B,m)]
    z=[F(0)]*27
    for j,k in zip(non,ints):z[j]=F(k,10**12)
    for k,j in enumerate(PIV):z[j]=dot(N[k],v)-sum(W[k][l]*z[l] for l in non)
    assert [dot(row,z) for row in zip(*U)]==v and max(map(abs,z))<1
    slack=min(slack,1-max(map(abs,z)))
qstar=min(records[i][0] for i in rem)
assert qstar==3551929155389803368623934364911746456787521939621436230639408099623174020870354751798366349609043275395
print('388 -> 51 -> 9 -> 8; permanent witnesses PASS',float(slack),'qstar',qstar)
