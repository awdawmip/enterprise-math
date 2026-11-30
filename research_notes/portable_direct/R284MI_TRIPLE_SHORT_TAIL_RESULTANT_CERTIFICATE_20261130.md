# R284MI — Three consecutive short-tail observations cannot all vanish (h=1..14)

2026-11-30. Author calculation; NOT_REVIEWED. Independent auxiliary arithmetic, no new native physical attribution, no shared CLAIM or Result. Original lane registration r1-20261124-0256-r284gd-session-v1 read SUCCEEDED (EM-DIRECT-0C386E, TASK_RESEARCH, RA-B82240E8488EF5A1DA5186C4). Prior owner read r1-20261130-1755-leased-read SUCCEEDED: no LEASED entries as of 09:57:15 UTC. New owner read r1-20261130-1902-owner-readonly last RUNNING; no ownership mutation.

Frozen scientific dependency: MH 220cf61aaeec54dae36ad4aa75f6f24de9ad7f5c:research_notes/portable_direct/R284MH_ADJACENT_SHORT_TAIL_RESULTANT_20261130.md (blob b53a3f6f31bbbbf4ef93cc32b373910f6df090c5); its inherited MG, LY, LZ and MF observer pins remain unchanged. Current global entries matched main 2491a67f9b9b8bc78053a534ca7aabc0bf75e481. P000 and ACTIVE worldview read. Ordinary integer polynomial arithmetic is used only for the existing auxiliary number-theoretic observer.

## Proposition
Let h be any integer 1<=h<=14, d>=4, p a prime >d and >5. Assume all three labels j=h,h+1,h+2 are legal in the sense of MH: r_j=2d+2-p-j, ceil((d+2)/3)<=r_j<=floor(d/2), 0<=j<r_j, and the inherited LY/MG unit-denominator and observer hypotheses. Then the three rational short-tail observations F_j(d) cannot all vanish modulo p. Equivalently, if budget q activates h at p, and the next two budgets activate h+1,h+2 with all three legal, at least one of C(q,d), C(q+1,d), C(q+2,d) has a nonzero witness. This is uniform in unbounded d,p for the stated finite range of starting gaps, not a pointwise exclusion of each budget.

Proof: write F_j=N_j/B_j in reduced integer-polynomial form by the exact MH recurrence. Define G_h=gcd(|Res(N_h,N_{h+1})|,|Res(N_h,N_{h+2})|,|Res(N_{h+1},N_{h+2})|). A simultaneous root modulo p implies p divides each resultant by the Sylvester determinant identity, even with degree drop. Exact rational-function arithmetic and exact integer resultants give the following maximal prime factors of G_h, with all prime support certified by trial division up to 3h+10 and residual exactly 1:

h:       1  2  3  4  5  6  7  8  9 10 11 12 13 14
max p:   5  5  5  5  7 17 19 23 23 29 31 31 37 41

But r_{h+2}>=h+3 and r_h=r_{h+2}+2>=h+5, hence d>=2h+10, and p=2d+2-h-r_h >= (3/2)d+2-h >=2h+17. Every listed maximum is strictly below this lower bound. Contradiction. The exact computation also enumerated all possible d in [4,p-1] for each supported prime p>5, with the full three-label legal inequalities; none was legal.

For h=1 specifically, MH's residual cofactor T=259142992220865650861655339168147883244632603 satisfies gcd(T,|Res(N_1,N_3)|)=gcd(T,|Res(N_2,N_3)|)=1. Thus T need not be factored to exclude triple anomalies. This does NOT resolve the two-observation MH exception; partial factorization with limit 100000 returned T unsplit, with no primality claim.

## Reproducible exact calculation (Python/SymPy)
The field implementation normalizes fractions using polynomial gcd rather than expanding repeated symbolic sums; numerator and denominator are cleared of common rational coefficient scale without changing the fraction. The MH R12 resultant is reproduced exactly. This is a finite certificate over h, not sampling d.
```python
import sympy as S
from sympy.polys.fields import field
from math import gcd
K,D=field('D',S.QQ)
def poly(h):
 r=2*D+2-h; u=D-r; m=D-2*r
 R=M=K.one; prev=K.zero; V=Q=A=K.zero
 for s in range(h+1):
  a=(D-s+1)*(s+1)*R*M; b=(D-s+1)*s*R*prev
  V+=a; Q+=b; A+=(u-D+s)*(u+D-s+2)/(2*u*(2*u+1))*(a+b)
  if s<h:
   old=M; R=R*(h-s)/(s+1-r); M=M*(m-s)/(m+s+3); prev=old
 E=-r*(2*D+3)*(m+2)/(2*(2*u+1)*(4*m+2)); Z=-r*A+Q+V
 f=-3*r*(3*D-4*r+1)**2*(A+E)*Q-32*(D-3*r+1)*Z**2
 n,den=map(lambda p:S.Poly(p.as_expr(),S.Symbol('D')), (f.numer,f.denom))
 l=S.ilcm(n.clear_denoms()[0],den.clear_denoms()[0]);n=n.mul_ground(l);den=den.mul_ground(l)
 c=S.igcd(n.content(),den.content())
 return n.quo_ground(c),den.quo_ground(c)
ps=[poly(h) for h in range(17)]
assert abs(int(S.resultant(ps[1][0],ps[2][0])))==35928588757499024881649528651882097262611893584328454740540794132433385553920000
T=259142992220865650861655339168147883244632603
assert gcd(T,abs(int(S.resultant(ps[1][0],ps[3][0]))))==1
assert gcd(T,abs(int(S.resultant(ps[2][0],ps[3][0]))))==1
for h in range(1,15):
 A,B,C=(ps[i][0] for i in range(h,h+3))
 g=gcd(gcd(abs(int(S.resultant(A,B))),abs(int(S.resultant(A,C)))),abs(int(S.resultant(B,C))))
 assert g>0
 support=[]
 for p in S.primerange(2,3*h+11):
  e=0
  while g%p==0:g//=p;e+=1
  if e:support.append((int(p),e))
 assert g==1
 legal=[];zeros=[]
 for p,e in support:
  if p<=5:continue
  for d in range(4,p):
   rs=[2*d+2-p-j for j in range(h,h+3)]
   if not all((d+4)//3<=r<=d//2 and 0<=j<r for j,r in zip(range(h,h+3),rs)):continue
   legal.append((p,d))
   assert all(int(ps[j][1].eval(d))%p for j in range(h,h+3))
   if all(int(ps[j][0].eval(d))%p==0 for j in range(h,h+3)):zeros.append((p,d))
 print(h,support,'legal',legal,'zeros',zeros)
 assert not zeros
```
Actual exact output (support as prime/exponent pairs; all legal and zero lists empty):
```
1 [(2,35),(3,22),(5,4)]
2 [(2,91),(3,46),(5,10)]
3 [(2,187),(3,90),(5,12)]
4 [(2,270),(3,123),(5,28)]
5 [(2,333),(3,182),(5,85),(7,16)]
6 [(2,511),(3,265),(5,85),(7,28),(11,2),(17,1)]
7 [(2,631),(3,351),(5,113),(7,100),(11,4),(13,3),(19,2)]
8 [(2,872),(3,465),(5,126),(7,104),(11,4),(13,3),(23,1)]
9 [(2,1023),(3,640),(5,196),(7,112),(11,30),(13,12),(17,3),(19,1),(23,1)]
10 [(2,1189),(3,762),(5,289),(7,126),(11,51),(13,22),(17,8),(19,2),(29,1)]
11 [(2,1418),(3,857),(5,296),(7,134),(11,134),(13,34),(17,14),(19,7),(23,2),(29,1),(31,1)]
12 [(2,1741),(3,996),(5,332),(7,164),(11,139),(13,66),(17,17),(19,10),(23,8),(29,1),(31,1)]
13 [(2,1874),(3,1189),(5,373),(7,236),(11,145),(13,154),(17,26),(19,20),(23,9),(31,1),(37,1)]
14 [(2,2207),(3,1313),(5,492),(7,373),(11,149),(13,160),(17,32),(19,23),(23,10),(29,4),(37,1),(41,1)]
```
Numerator degrees h=0..16: 3,6,11,15,18,22,25,30,31,37,39,43,47,50,53,58,60. Two exact runs: resultant/factor-support calculation and independent enumeration of candidate legal labels using same polynomial generator. No independent reviewer, no native experiment. No new full-budget root certification; inherited MG author-checked 3<=d<=5100 remains unchanged.

## Next
Seek a uniform algebraic elimination certificate for arbitrary h using the common recurrence rather than computing larger resultants. In particular test whether the large-prime common-root locus of three consecutive numerators is contained in excluded denominator/parameter loci. Separately, combine different active primes at the SAME budget; a triple across adjacent budgets is not sufficient to exclude the middle integer root.
