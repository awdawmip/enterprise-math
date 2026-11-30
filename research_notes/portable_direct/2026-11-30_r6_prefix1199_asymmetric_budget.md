# PREFIX-1199 — asymmetric nonradial error budgets and signed perturbation transfer

2026-11-30. Continue PREFIX-1198 at 517c896dfb1dea6729a46bc05387bf98fea8aeb4:research_notes/portable_direct/2026-11-30_r6_prefix1198_nonradial_budget.md. Frozen P000 V5 f42f2906d77f24085c123f3ccfe9667d41caa96d; global entry blobs verified against main and immutable e25ae90cec4bc82749fae07aee9b4650b83c3617. Existing direct TASK_RESEARCH EM-DIRECT-780BBE, RA-0ABD84561C86E53067DB0322; own managed session recovery r6-20261130-1353-own-metadata returned original registration SUCCEEDED, no runs, not closed or revoked. Owner query r6-20261130-1352-leased-read SUCCEEDED/error=null; as_of 2026-11-30T05:53:20.575953Z, 550 tasks, LEASED filter empty, Source 53f5d3802323d1c87c907d7b8d9a6390ef2ddd0a, complete event pages revalidated and source/issue unchanged at completion. No CLAIM or shared task mutation. Auxiliary algebra, not native X6 transfer.

## Input and precise result

Parent evidence PREFIX-1198-execution-evidence.zip, internal SHA256 manifest checked. Use the identical frozen grid1197_hi.json (SHA256 aff93d14946ab003469144c6e6dd0baea96b781401645416b0ecb85744188ab1), fixture1141.json, and verified1197.json's 120 primitive relations covering L>=10^180, 1<=q<=10^119 under inherited hypotheses. All 15 observation rows, 12 shared columns and 13 radial errors are retained. No new radial or point integral computation. Let t=L/10^180 and allow separate hypothetical nonradial error multipliers x,y in [0,1]. Each rectangle below consists of budgets from zero up to the indicated upper corner; each corner excludes all 120 relations, for every t>=T (T=0 in the table denotes zero-scale residual only, not t=0).

T | x | y | minimum normalized strict slack (display only)
---|---|---|---
1 | 437/10000 | 437/10000 | 9.478493701446853e-5
1 | 43/1000 | 353/5000 | 4.874205035017406e-5
2 | 18/125 | 533/10000 | 1.6317123130435469e-6
10 | 31/200 | 551/10000 | 5.115799284387293e-5
zero scale | 31/200 | 551/10000 | 5.115799284387293e-5

All 600 candidate/corner comparisons passed with exact rational arithmetic in verify1199.py. This is a sufficient budget certificate, not a global optimum. The actual analytic point rows have not been refined, so the actual inherited conditional gap remains q>=q_min approximately 2.122136855781632e118.

## Signed asymmetric budget theorem

For a candidate (q,p,h), let v=A(p/q-r)+B(h/q-u)-m, and let U_fixed contain all shared columns and all 13 radial independent columns. Keep the scale columns uncentered, with coefficients alpha in [0,t^-2] and beta in [0,t^-1]. For any signed normal n define d=n.v-sum_{c in U_fixed}|n.c|, w_i=|n_i|e_i for i=0,1, ca=(n.a)_+, cb=(n.b)_+. Feasibility implies

d <= w0*x+w1*y+ca/t^2+cb/t.

This follows directly by maximizing each bounded residual term in the linear functional. Strict reverse inequality is sufficient for exclusion. For t>=T>0 the right side is at most its value at T. For a finite candidate list and finite normal menus N_j, the certified budget domain at T is exactly the intersection over j of the unions over n in N_j of the strict halfspaces w0*x+w1*y < d-ca/T^2-cb/T. Here 'exactly' describes the domain certified by those normals, not necessarily the full infeasibility domain. It is downward closed; each corner certifies its entire subordinate rectangle. For fixed x, each candidate's upper budget for y is the maximum over positive-w1 normals of (d-ca/T^2-cb/T-w0*x)/w1, with an infinite cap if a zero-w1 normal already strictly separates. A common budget is strictly below the minimum over candidates. The cap is a finite piecewise affine envelope where finite, and scale payments decrease monotonically. Switching signed normals between candidates or between corners is allowed.

The exact grid exploration budget1199.py tested x=i/1000, 0<=i<=200, and chose y on a 1/10000 grid strictly below the computed cap (limited to 1), maximizing rectangle area in this tested grid only. At T=1 it found (0.043,0.0706); T=2 (0.144,0.0533); T=10 and zero scale (0.155,0.0551). The separate compact verifier checks just the reported corners without relying on the search. It uses six prior certificate files, both signs of each previously excluded record's normal, exact frozen target and all columns. No LP decision or new enumeration is used.

## Transfer with changed analytic center and shared columns

The previous rowwise same-center containment requirement is sufficient but not necessary. Suppose a proposed actual analytic refinement has m'=m+dm, shared columns C'_j=C_j+dc_j and new independent radii e'_i, with unchanged A,B,a,b. It is covered by the old 120-list if the original rowwise inclusion |dm_i|+sum_j|dc_ji|+e'_i<=e_i holds for all 15 rows (or coverage is established separately). This is obtained by using the same shared coefficients and absorbing differences into old independent coefficients.

For a fixed signed normal n, the *direct* refined strict separation condition at T is

n.v - n.dm - sum_j |n.C_j+n.dc_j| - sum_i |n_i|e'_i > ca/T^2+cb/T.

This pays signed center movement exactly and recomputes support of each shared column without separating its correlated coordinates. It can certify a refinement even when containment in the much smaller hypothetical budget box fails. A sufficient conservative variant adds max(0,n.dm)+sum_j|n.dc_j| to the old support plus the new independent-radius support; a sign-aware variant may use n.dm instead of max(0,n.dm). Proof is the same signed support inequality applied to v'=v-dm. If A,B,a,b change, recompute target and scale payments and prove old-list coverage independently (or certify full model inclusion). Do not infer analytic precision from a hypothetical budget. This gives a lower-cost acceptance test for the next point reconstruction while preserving all residual columns.

Normalized error caps (e0/G=1.5e-169, e1/G=9.5e-169):
T=1: 6.45e-171, 6.707e-170; T=2: 2.16e-170, 5.0635e-170; T=10: 2.325e-170, 5.2345e-170. At T=2 the first row may retain 14.4% of its original budget, rather than the 4.37% uniform requirement at T=1. The product of tested budget multipliers at T=2 is 0.0076752 (about 4.02 times the original uniform rectangle's area). This is a budget-space comparison, not a computational speed measurement.

When an actual analytic refinement is certified at one of these corners (or through the direct signed condition on the complete old list), inherited Stage46, anchor, radial representation, affine transfer and primitive-relation reduction would yield L>=T*10^180 => b-a>=q>10^119. This implication is conditional on the missing analytic refinement and inherited premises. No new actual gap is claimed.

## Reproduction

Extract the parent PREFIX-1198 evidence archive. Verify its PREFIX1198_SHA256SUMS. Save the following as verify1199.py and run with Python 3.11+ standard library. It is the executed compact verifier, SHA256 2cbe51028835facb55eb97157994e375f6c002e33c6c14d9ea76e5348d4841db. The separate local exploration program budget1199.py and exact budget output are included in the new evidence package. The verifier does not repeat the inherited coverage proof.

```python
"""Exact check of asymmetric observer budgets, on the inherited 120-list."""
import json,sys
from fractions import Fraction as F
from hashlib import sha256
from pathlib import Path
sys.set_int_max_str_digits(0)
import verify1197 as v
D=json.load(open('grid1197_hi.json'))
assert sha256(Path('grid1197_hi.json').read_bytes()).hexdigest()=='aff93d14946ab003469144c6e6dd0baea96b781401645416b0ecb85744188ab1'
s=D['G']//v.G;assert s*v.G==D['G']
A,B,a,b=([s*x for x in z] for z in (v.A,v.B,v.a,v.b));m,e,C=[D[k] for k in ('m','e','cols')]
base=C+[[e[i] if i==j else 0 for i in range(15)] for j in range(2,15)]
lines=json.load(open('verified1197.json'))[0]['rows'];assert len(lines)==120
files=[f'sensitivity1198_{k}_{signed}.json' for k in [10,1000] for signed in [0,1]]+['diagnosis_hi1197.json','diagnosis_hi_zero1197.json']
rs=[json.load(open(p))['records'] for p in files]
assert all([list(map(int,z['line'])) for z in r]==lines for r in rs)
corners=[('1','437/10000','437/10000'),('1','43/1000','353/5000'),('2','18/125','533/10000'),('10','31/200','551/10000'),('0','31/200','551/10000')]
for T,x,y in [tuple(map(F,z)) for z in corners]:
 slack=[]
 for i,(q,p,h) in enumerate(lines):
  tgt=[a0*(F(p,q)-v.r)+b0*(F(h,q)-v.u)-z for a0,b0,z in zip(A,B,m)]
  best=[]
  for R in rs:
   rec=R[i]
   if rec['kind']!='excluded':continue
   for sign in (1,-1):
    n=[sign*int(z) for z in rec['normal']]
    d=v.dot(n,tgt)-sum(abs(v.dot(n,c)) for c in base)
    w0,w1=abs(n[0])*e[0],abs(n[1])*e[1]
    if T:d-=max(0,v.dot(n,a))/T**2+max(0,v.dot(n,b))/T
    d-=w0*x+w1*y
    if d>0:best.append(d/(w0+w1) if w0+w1 else F(2))
  assert best,(T,x,y,q)
  slack.append(max(best))
 print('PASS',T,x,y,'count',len(slack),'minimum normalized slack',float(min(slack)),flush=True)
```

## Next

The PREFIX-1153 source was read at 59e745926a4ef00e9161f16d0e45979e6b180d8d. Its point-observer method explicitly uses replay_9600_n300_gmp.py, root_joint_compact.py and verify_section.py; those three scripts are absent from the mounted 1198 and 1192 evidence bundles. The PREFIX-1153 version is not the latest point-row version (the frozen current radii are 1.5e-169 and 9.5e-169). Locate the later point-row reconstruction and its exact derivative/anchor/transfer input files before running the actual precision increase. Then re-evaluate just the two point rows, verify original-model inclusion, and test the signed refined model directly at T=1,2,10 using the above formulas. Do not repeat the radial computation or complete 120-candidate enumeration. If a certificate still fails, distinguish actual feasible primal from missing separating normal and measure the directional error terms. Unbounded separation, original anchor/transfer confirmation, native X6 transfer and B_fix,odd(32) remain open.

AUTHOR_ANALYTIC_PROOF / EXACT_RATIONAL_AUXILIARY_COMPUTATION / CONDITIONAL_ASYMMETRIC_PRECISION_BUDGET / NOT_REVIEWED.
