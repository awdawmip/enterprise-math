# R284MK — Denominator-cleared triple resultant certificate and failure of the naive support bound

2026-11-30. Author-checked, NOT_REVIEWED. Existing informed auxiliary lane EM-DIRECT-0C386E / TASK_RESEARCH, RA-B82240E8488EF5A1DA5186C4. Original session registration r1-20261124-0256-r284gd-session-v1 read SUCCEEDED. Prior owner inventory r1-20261130-1956-owner-readonly read SUCCEEDED (as of 11:58:05 UTC, 552 tasks, no LEASED). Fresh r1-20261130-2100-owner-readonly latest WAITING_RESOURCE/SOURCE_LOCK_BUSY; no shared task/claim mutation. P000 and ACTIVE worldview read; this is ordinary auxiliary arithmetic, not a native physical attribution.

Frozen inputs: MJ 90a83773c07038753c1c2a0a74bb595ec8ac5653:research_notes/portable_direct/R284MJ_DOUBLE_SHORT_TAIL_RESULTANT_CLOSURE_20261130.md; MI d266ed9a05fdadcb7d0bb7b2cad917d448ad94f2:research_notes/portable_direct/R284MI_TRIPLE_SHORT_TAIL_RESULTANT_CERTIFICATE_20261130.md; inherited MH/LY/MG observer and unit-denominator conditions unchanged.

## Proposition
For every integer 0<=h<=24, d>=4, prime p>d and p>5, assume all three same-p labels j=h,h+1,h+2 are legal (r_j=2d+2-p-j, ceil((d+2)/3)<=r_j<=floor(d/2), 0<=j<r_j, and inherited unit-denominator/observer hypotheses). Then the three F_j(d) cannot simultaneously vanish modulo p. This extends MI's 1<=h<=14 by eleven starting gaps (0 and 15..24), uniformly in d,p. The earlier proposed sufficient support bound P^+(G_h)<2h+17 is FALSE for unrestricted h: at h=17 the exact G_h has prime factor 61 with valuation 2, while 2h+17=51. This is a counterexample to the resultant-support bound, not to triple nonvanishing.

## Exact legality interval
For three consecutive labels, r_{h+2}=2d-p-h, r_h=r_{h+2}+2. Since all lower/upper constraints are monotone, legality is equivalent to
max(4,ceil((3p+3h+2)/5),ceil((p+2h+3)/2)) <= d <= min(p-1,floor(2(p+h-2)/3)).
Indeed the lower fiber bound is tightest at h+2, the upper at h, and j<r_j is tightest at h+2. These give respectively 5d>=3p+3h+2, 3d<=2(p+h-2), 2d>=p+2h+3. This interval preserves the full integer legality constraint rather than approximating by a prime-size cutoff.

## Denominator-cleared integer polynomial algorithm
Use MJ's r=2D+2-h,u=D-r,m=D-2r and exact recurrence. Let L_j=(j+1-r)(m+j+3), P_s=product_{j=s}^{h-1} L_j. For s>=0 let R_s=product_{j=0}^{s-1}(h-j), M_s=product_{j=0}^{s-1}(m-j), both empty products 1. Multiply each original a_s,b_s by the common denominator P_0. Then
a'_s=(D-s+1)(s+1)R_s M_s P_s,
b'_s=(D-s+1)s R_s M_{s-1}(m+s+2)P_s for s>=1, b'_0=0.
This follows by cancellation of the missing final M denominator in b_s. Set W=2u(2u+1), J=4m+2, T=P_0 W J. Then the numerators of V,Q,A,E over T are respectively WJ sum a'_s, WJ sum b'_s, J sum (u-D+s)(u+D-s+2)(a'_s+b'_s), -r(2D+3)(m+2)P_0 u. The full quadratic residual F_h is evaluated over T^2 and only then reduced by polynomial gcd in ZZ[D]. No intermediate rational-function reduction is needed; all signed contributions are retained. The Sylvester identity ensures any simultaneous root of the three reduced numerators (with unit denominators) forces p to divide their three pairwise resultants, hence G_h, their gcd. This is valid even with reduction of degree modulo p.

## Actual results
The local Python/SymPy run completed h=0..24 (numerators through h=26; degree 95). All 25 nonzero G_h were divided by certified small primes from the sieve up to 4h+49 inclusive, leaving residual exactly 1. The previously recorded R12 was reproduced exactly. For h=0..14, the maximum prime list is 5,5,5,5,5,7,17,19,23,23,29,31,31,37,41; all had zero legal candidate tuples. New range:
h | maximum support prime | legal candidates
15 | 43 | 0
16 | 47 | 0
17 | 61 | 2
18 | 53 | 1
19 | 53 | 0
20 | 59 | 1
21 | 61 | 2
22 | 61 | 1
23 | 67 | 1
24 | 73 | 5

All 13 legal candidates (h,p,d; exact residue triple):
17,61,49: 5,41,50
17,61,50: 9,33,43
18,53,46: 0,42,26
20,59,51: 58,35,16
21,59,52: 2,54,21
21,61,53: 47,48,52
22,61,54: 46,50,30
23,67,58: 58,43,19
24,67,59: 46,54,4
24,71,61: 69,31,61
24,71,62: 37,24,3
24,73,62: 3,16,37
24,73,63: 72,27,15

All denominators unit at those candidates. Exactly one of 39 residues was zero, no triple was zero. Independent direct Fraction recurrence verified all 39 residue values and 108 further exact rational evaluations (27 h values at four d values). Total 147 rational comparisons, no mismatches. At h=17 the support includes 61^2 but both legal tuples have three nonzero residues; hence the naive prime cutoff is not a necessary condition for exclusion. The h>=25 calculation did not complete within the local execution window; no assertion for that range.

## Reproduction (Python 3 / SymPy 1.14)
The code below reproduces the completed range, the full support/exponents, legal candidates, and exact residue cross-check. The local run used an equivalent direct legality enumeration over 4<=d<p, with the interval equivalence now proved above.
```python
import sympy as S
from sympy.polys.rings import ring
from sympy import ZZ
from math import gcd
from fractions import Fraction as F
K,D=ring('D',ZZ)
def poly(h):
 r=2*D+2-h;u=D-r;m=D-2*r
 den=[(j+1-r)*(m+j+3) for j in range(h)]
 tail=[K.one]*(h+1)
 for j in range(h-1,-1,-1):tail[j]=tail[j+1]*den[j]
 P=tail[0];R=M=K.one;prev=K.zero;V=Q=A=K.zero
 for s in range(h+1):
  a=(D-s+1)*(s+1)*R*M*tail[s]
  b=K.zero if s==0 else (D-s+1)*s*R*prev*(m+s+2)*tail[s]
  V+=a;Q+=b;A+=(u-D+s)*(u+D-s+2)*(a+b)
  if s<h:
   prev=M;R*=h-s;M*=m-s
 W=2*u*(2*u+1);J=4*m+2;T=P*W*J
 V*=W*J;Q*=W*J;A*=J;E=-r*(2*D+3)*(m+2)*P*u
 Z=-r*A+Q+V
 n=-3*r*(3*D-4*r+1)**2*(A+E)*Q-32*(D-3*r+1)*Z**2
 b=T*T;g=n.gcd(b);n=n.exquo(g);b=b.exquo(g)
 if b.LC<0:n=-n;b=-b
 return n,b
def exact(d,h):
 r=2*d+2-h;u=d-r;m=d-2*r
 R=M=F(1);prev=V=Q=A=F(0)
 for s in range(h+1):
  a=(d-s+1)*(s+1)*R*M;b=(d-s+1)*s*R*prev
  V+=a;Q+=b;A+=F((u-d+s)*(u+d-s+2),2*u*(2*u+1))*(a+b)
  if s<h:
   old=M;R*=F(h-s,s+1-r);M*=F(m-s,m+s+3);prev=old
 E=F(-r*(2*d+3)*(m+2),2*(2*u+1)*(4*m+2));Z=-r*A+Q+V
 return -3*r*(3*d-4*r+1)**2*(A+E)*Q-32*(d-3*r+1)*Z**2
ps=[poly(h) for h in range(27)]
def val(h,d):
 n,b=ps[h];return F(int(n.evaluate(D,d)),int(b.evaluate(D,d)))
for h in range(27):
 for d in [max(4,2*h),max(4,2*h)+1,100,301]:
  assert val(h,d)==exact(d,h)
rs={}
for h in range(27):
 for j in range(max(0,h-2),h):
  rs[j,h]=abs(int(ps[j][0].resultant(ps[h][0])))
assert rs[1,2]==35928588757499024881649528651882097262611893584328454740540794132433385553920000
count=0
for h in range(25):
 G=gcd(gcd(rs[h,h+1],rs[h,h+2]),rs[h+1,h+2]);assert G>0
 support=[]
 for p in S.primerange(2,4*h+50):
  e=0
  while G%p==0:G//=p;e+=1
  if e:support.append((int(p),e))
 assert G==1
 print(h,support)
 if h==17:assert (61,2) in support
 for p,e in support:
  if p<=5:continue
  for d in range(4,p):
   rr=[2*d+2-p-j for j in range(h,h+3)]
   if not all((d+4)//3<=r<=d//2 and 0<=j<r for j,r in zip(range(h,h+3),rr)):continue
   vals=[]
   for j in range(h,h+3):
    f=exact(d,j);assert val(j,d)==f
    assert f.denominator%p
    vals.append(f.numerator*pow(f.denominator,-1,p)%p)
   assert any(vals);count+=1;print(h,p,d,vals)
assert count==13
```

## Next
Uniform h remains open. The natural replacement for a false support bound is elimination of common finite-field roots restricted to the exact legality interval; seek a symbolic certificate using the denominator-cleared recurrence. The h=1,2 double result MJ remains unchanged. Three adjacent budgets are not a single-budget proof. No new mother-equation scan; inherited 3<=d<=5100 author-checked range unchanged. No independent review, no native experiment.
