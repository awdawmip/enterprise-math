# PREFIX-1194 — coefficient regrid and exclusion of the permanent boundary
2026-11-30. Informed R6 TASK_RESEARCH, existing RA-0ABD84561C86E53067DB0322 / EM-DIRECT-780BBE. External auxiliary parameter model; no new CLAIM or native transfer. AUTHOR_ANALYTIC_PROOF / EXACT_RATIONAL_AUXILIARY_COMPUTATION / CONDITIONAL_FINITE_LIST_EXCLUSION / NOT_REVIEWED.

## Inputs and result
Predecessor d51d308de4932faee372c4d02710a2496002c0cc:research_notes/portable_direct/2026-11-30_r6_prefix1193_permanent_boundary.md. Frozen P000 Source V5 f42f2906, global V4, current global snapshot 667652a8580f6c4753721f4ff7f25f45812b3b5d and control 123bd4fd86ae4e58a6c7fb404da80a3cb5f168d1. Actual mounted parent ZIP SHA256 2e43e206a428ac8f885515effa63e9b24c863fbbf9b5306576ec26c66a7f7ebd; all listed parent SHA256 entries checked. The larger PREFIX-1192 ZIP SHA256 a02adcda534a4bcd12260d257c89044d94111ba4c467896b03844db38d755264 provides the prior radial code and inputs. Retain all 15 rows and 12 shared columns. No new moment, anchor or integer enumeration. Recompute the radial coefficient grid at J=10^196 instead of 10^190, R=25/16, M=10^187, G=10^190, N=600, interval grid 10^500. All 13 row radii are exactly 514/G, versus 2919/G; improvement 2919/514, about 5.678988. The inherited Frobenius tail check gives tails*R^3 < 10^-246 (display 2.8957109021708646e-247). All same-grid nesting checks pass; max updated row payment / old radius 0.21342925659472423 (display only).

Under the PREFIX-1193 complete coverage and the inherited Stage46, radial analytic, anchor, affine-transfer and primitive-relation reduction hypotheses, L >= 6.90380251*10^176 implies b-a >= q > 10^116. The former permanent qstar is excluded already at L>=10^176, and 31 of 43 candidates have threshold t=1. All 43 have strict zero-scale separation and finite sufficient thresholds; maximum 690380251/10^8 at candidate index 15 (zero-based), inverse row 7, positive sign. This is an improvement from 5.370712312348204*10^115, not an unbounded or native result.

## Proof
Write v=A(X-r)+B(Y-u)-m=Uz+alpha*a+beta*b, U=[C,diag(e)], |z_j|<=1, 0<=alpha<=t^-2, 0<=beta<=t^-1, t=L/10^176. At equal grid G, the row inequality |m'-m|+sum|C'-C|+e'<=e implies containment by retaining the shared coefficients and paying the difference using each old independent residual. Thus the old complete finite outer enumeration covers the new model. The coefficient calculation uses the inherited exact Frobenius recurrence and directed integer integration intervals: the lower and upper endpoints yield the same floor on the new J grid for every coefficient. The row tail and raw moment half-cell and 2405/J coefficient error are retained, plus 13 final grid units. No residual direction erased.

For any signed inverse row n, define d=n.v-sum|n.U_j|, ca=max(0,n.a), cb=max(0,n.b). A feasible relation requires d*t^2<=cb*t+ca. For each of the 43 frozen primitive triples there is a tested n with d>0 and d*k^2>cb*k*10^8+ca*10^16 at its reported integer threshold k. Since ca,cb>=0, the divided bound decreases in t. Invert the new zero-model basis [5,0,3,15,16,4,1,19,20,21,22,23,2,25,26] and use both signs of each inverse row. Exact rational doubling/bisection with the predecessor grid point checked supplies each direction's first sufficient grid point; take the best of these tried directions, not a globally optimized threshold. Every candidate excluded by t=6.90380251. The old qstar is index 7 and inverse row 4, negative sign suffices at t=1; maximum zero-support ratio across tried directions approximately 3.791039065117098. The candidate with greatest sufficient threshold has q=71513357504740147966131786985631217366063723574569944268083401917971592428698648502453187158278515334456084089122120.

## Exact reproduction
Extract PREFIX-1192 and then PREFIX-1193 evidence ZIPs in the same directory; the prior evidence filenames and bytes are retained. Generate refine1194.py by the following exact transformation of refine1190.py:
```python
p=open('refine1190.py').read()
p=p.replace('J=10**190','J=10**196').replace("D=json.load(open('grid1188.json'));G=D['G'];assert G==10**184", "D=json.load(open('grid1191.json'));G=D['G'];assert G==10**190").replace('v//10**31','v//10**37').replace('10**181','10**187').replace("open('grid1190.json','w')","open('grid1194.json','w')")
open('refine1194.py','w').write(p)
```
Run python refine1194.py; the original code checks same-grid coefficient floors and nesting. Then the following equivalent compact certificate checks the recorded per-candidate thresholds (all arithmetic exact, no LP).
```python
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
```
The actual executed expanded verifier (including search over both signs, first-grid-point checks, exact d/ca/cb and ratios) and result data are in the local evidence ZIP. SHA256: refine1194.py 939f7aea18d4b52866706317eb9f7ce74e5571ed0ad430d0e4d2c4d8037375aa; verify1194.py b4c537cbf4e216d1b2dcc15b104af1aa437cafc1b50f65117c608eb988c9f329; grid1194.json 7b2b728656e15fbd165a8e9a21f3f65102faf298c6441397b2f01241b29e8205; result1194.json 06418c86d80087c7546cd08b7ef3c8d30d3c68d1c447019e3a9938378a101f41. Actual stdout: nesting max updated 0.21342925659472423; qstar (100000000,4,-1) zero max ratio 3.791039065117098; excluded 43 of 43; threshold 690380251; at t=1 31; survivors [].

## Next
Reuse grid1194 and fixed support directions at larger scale. Current dominant payment is raw moment half-cell 1/(2M); no need to increase J again without an actual budget deficit. Unbounded separation, inherited analytic/anchor transfer and native X6 transfer remain open. Owner read request r6-20261130-0854-owner-read initiated; as of last read RUNNING, no new claim or shared execution-state mutation. Own session metadata recovered by r6-20261130-0854-own-metadata, no runs, no execution authority inferred.
