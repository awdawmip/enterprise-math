# R284LG - Unbounded-gap signed kernel and eventual sign of every double fiber

2026-11-29. Author proof and exact rational author checks; NOT_REVIEWED. Auxiliary residual arithmetic, not native spatial attribution. Own existing researcher EM-DIRECT-0C386E / TASK_RESEARCH / MCP-8cd6c4fa26b9459d923ff73ba0082220 / RA-B82240E8488EF5A1DA5186C4; metadata recovered by r1-20261129-1255-recover, original registration r1-20261124-0256-r284gd-session-v1 SUCCEEDED, no run. Owner inventory r1-20261129-1255-leased-inventory SUCCEEDED, as_of 2026-11-29T04:56:40.157758Z, 550 tasks, LEASED filter empty; snapshot Source 863cb3a0d563a4619d766e645df881aba13719db, Source advanced during read. No shared Task claim or mutation. Global entry jointly verified at b67acd0bef80036cebee4741095b615887a036e8. P000 V4, V5 and ACTIVE worldview read. Frozen sources: LF db1f7a45aa3b650b6cab9f930350a61eb319a6c2:research_notes/portable_direct/R284LF_LINEAR_GAP_UNIFORM_DOUBLE_FIBER_SIGN_20261129.md; LE cd664339e520bc05aafa0951fe1f0620ca50c351:research_notes/portable_direct/R284LE_BILATERAL_TAIL_FIXED_GAP_SIGN_20261129.md; LD fd82f610a40ba5249e5d5d5da05d6e58ba6bae99:research_notes/portable_direct/R284LD_COMPLEMENTARY_DOUBLE_FIBER_DEFLATION_20261129.md and unchanged earlier scientific pins. No extension of the inherited d<=5000 positive-budget bridge.

## Theorem

Use exactly LF/LE/LD's normalization: m>=0,j>=2, r=m+j,d=3m+2j,u=2m+j,q0=-r, U=u+1,M=m+1,J=2u(2u+1), H=U+M+j-1, x=U+j-1,y=2M+1, B0=binom(2U,U)Beta(x,y). Then along every integer sequence with j->infinity and M/j->0,

Q*/(j B0) -> 1,
(Q*+V*)/(M B0) -> 1,
A*/(M B0) -> 1/4,
E*/(M B0) -> 0,
Z*/(j M B0) -> -1/4,
S/(M j^4 B0^2) -> -3.

Consequently there is an integer d0 such that for EVERY d>=d0 and every r in I_d=[ceil((d+2)/3),floor(d/2)] intersect Z, S is positive for j=3r-d=2 and negative for j>=3. All these structural fibers have exact multiplicity two by LD. This is an eventual full-family theorem, not merely density one; d0 is not made effective here. All LE/LF dependencies are inherited at their exact stated scope and are not independent review. Real nonzero does not imply a p-unit.

## Proof: exact signed kernel

LF's geometric tail proof degenerates at M/j->0. Instead use the finite polynomial
f_U(z)=sum_{b=0}^U (-z)^b binom(2U,U+b)/binom(2U,U).
Termwise beta integration proves the exact identity
f_U(z)=U integral_0^1 (1-t)^(U-1)(1-zt)^U dt.
Indeed U binom(U,b) Beta(b+1,U)= (U!)^2/((U-b)!(U+b)!). This is an exact signed transformation, not an absolute-mass approximation.

For each fixed k=0,1,2,3, f_U^(k)(z) -> (-1)^k k!/(1+z)^(k+1) uniformly on 0<=z<=1. To see this differentiate the finite polynomial inside the integral and change variable s=Ut. The integrand on 0<=s<=U is (-1)^k (U)_falling_k/U^k * s^k * (1-s/U)^(U-1)*(1-zs/U)^(U-k). Extend it by zero to s>U. For U>k+1, its absolute value is bounded by s^k exp(-s/2) (ignoring the isolated endpoint of the integration domain). For every fixed s the convergence to (-1)^k s^k exp(-(1+z)s) is uniform for z in [0,1]. Integrate the supremum of the difference using this integrable bound. The limit integral is the stated derivative. Thus D_k(z)=(z d/dz)^k f_U(z) converges uniformly for k<=3 to the corresponding derivative of 1/(1+z), and is uniformly bounded; D_1(1) tends to -1/4.

Let X have Beta(x,y) density, used only as exact finite moment notation: E[X^b]=Beta(x+b,y)/Beta(x,y). x+y=2U+1. Since E[1-X]=y/(x+y)->0, any fixed continuous function of X has expectation tending to its value at 1, by uniform continuity and Markov's inequality. Together with uniform convergence this applies to D_k and (1+X)D_k. In particular E[D_1(X)]->-1/4 and E[(1+X)D_1(X)]->-1/2.

Denote by C_Q,C_V the first (active U) mixed-sign corrections of LE, subtracted from the corresponding full bilateral sums. Let C_A denote the sum of the two v-weighted first corrections. In LF notation B_b=B0 * binom(2U,U+b)/binom(2U,U) * E[X^b]. For the Q correction the term is 2b(-1)^b(H+b)B_b, and for V it is -2b(-1)^b(H+1+b)B_b*(x+b)/(x+y+b). Therefore
C_Q=2 B0 E[H D_1(X)+D_2(X)].
The dangerous cancellation in Q+V and A can be taken BEFORE any asymptotics. Since H=x+M and y=2M+1, the exact combined factor is
(H+b)-(H+1+b)*(x+b)/(x+y+b)=M(2-y/(x+y+b)).
Beta moments satisfy E[X^b] y/(x+y+b)=E[X^b(1-X)], hence the combined factor times B_b equals M B0 binomial_ratio * E[X^b(1+X)].
With v(-b)=(U^2-b^2)/J, this proves the exact identities
C_Q+C_V=2 M B0 E[(1+X)D_1(X)],
C_A=(2 M B0/J) E[(1+X)(U^2 D_1(X)-D_3(X))].
In particular cancellation of two terms of scale j B0 is resolved at scale M B0 even when M=1.

## All remaining signed components

The LE full sums, weighted and unweighted, are bounded in magnitude by a fixed polynomial in U when M=o(U). Expand the degree-at-most-four weight in falling factorials and use LE's exact beta moment integral; each beta factor is at most 1, and each polynomial coefficient and falling factorial is polynomially bounded (u>=j>=2). The other active-M mixed-sign correction is bounded by poly(U)*4^M, by summing the binomial factors and bounding beta factors by 1. LE's exact endpoint E* is similarly bounded by poly(U)*4^(M+1), since B_m<=4^(m+1), and the remaining normalized derivative is a beta factor times a polynomially bounded rational scalar. This is an upper bound on their actual magnitudes, not an assertion of their exact vanishing.

Meanwhile B0=binom(2U,U)/(x*binom(2U,y-1)), since x+y-1=2U. The central binomial is at least 4^U/(2U+1). As y-1=2M=o(U), log binom(2U,y-1)<=2M log(eU/M)=o(U). Thus log B0=(log 4+o(1))*U (upper bound binom(2U,U)<=4^U and Beta<=1). All the remaining components are o(B0), even after multiplication by any fixed power of U; in particular o(M B0).

Subtracting the exact corrections from the full sums and including the second branch yields Q*/(j B0)->1 because H/j->2, (Q*+V*)/(M B0)->1, A*/(M B0)->1/4 because U^2/J->1/4, and E*/(M B0)->0. Z*=-r A*+Q*+V*, r/j->1 gives the claimed Z* limit. In LD's S=-3r(5m+2j+1)^2(A*+E*)Q*+32(j-1)(Z*)^2, divide by M j^4 B0^2. The first term tends to -3*1*4*(1/4)*1=-3. The second is O(M/j)->0. This proves the unbounded-gap statement, including bounded m.

## Combine the parameter regimes

Suppose the eventual full-family sign conclusion fails. There is a sequence of distinct d->infinity and offending j>=2. For j=2 or 3 infinitely often, m->infinity, contradicting LE's fixed-gap theorem. Otherwise pass to j>=4. Either j/m is bounded on an infinite subsequence (with m>0), in which case m->infinity and LF applies for some fixed C, or it tends to infinity on a subsequence (take m=0 as infinity); then j->infinity, M/j->0 and this theorem applies. Both contradict S>=0. This proves existence of one d0 with no exceptions. Exact multiplicity follows from LD's denominator unit at q0 and the nonzero second jet. The proof of eventual full-family sign is conditional on the inherited LE/LF and LD premises as stated, not on the sample checks.

## Exact computation evidence

The following reproduction uses the exact jets(m,j) and beta(a,b) functions from the pinned LF code (unchanged), and recomputes the new identities using explicit finite sums and Fraction. All pre-display arithmetic is exact. Executed 32 parameter pairs m=0..3, j=4..11; all three exact identities checked per pair and all S negative. Also executed 20 boundary sample evaluations (19 distinct pairs because (8,128) occurs twice): m in (0,1,3,8), j in (32,64,128,256), plus (4,64),(8,128),(16,256),(16,512); all S negative. Selected rounded output, columns m,j,Q/(jB0),(Q+V)/(MB0),A/(MB0),Z/(jMB0),S/(Mj^4B0^2):
0 32 1.030866554 0.9919252227 0.2597896561 -0.2287919929 -3.264204411
0 256 1.003900494 0.9990195858 0.2512211678 -0.2473187475 -3.03063017
1 256 1.009742775 0.9970797675 0.2507219996 -0.2478065396 -3.106451323
3 256 1.02140535 0.9932672616 0.2497411944 -0.2487878988 -3.262670246
8 256 1.050439322 0.9841100464 0.247386778 -0.2512734349 -3.680730009
16 512 1.048542021 0.9845932691 0.2468276591 -0.2526179897 -3.661818672

Reproduction extension (use LF's exact jets and beta, defined before this snippet):

```python
from fractions import Fraction as F
from math import comb
def correction(m,j,g):
 u=2*m+j;U=u+1;M=m+1;H=U+M+g;J=2*u*(2*u+1)
 c=w=F(0)
 for a in range(U+1,2*U+1):
  z=U-a;h=M+g+a
  term=2*(-1)**(g+a-1)*z*h*comb(2*U,a)*beta(g+a,2*M+1)
  c+=term;w+=F(U*U-z*z,J)*term
 return c,w
def check(m,j,identity=False):
 u=2*m+j;U=u+1;M=m+1;H=U+M+j-1;x=U+j-1;y=2*M+1;J=2*u*(2*u+1)
 B0=comb(2*U,U)*beta(x,y)
 v,q,a,e=jets(m,j);r=m+j;z=-r*a+q+v
 S=-3*r*(5*m+2*j+1)**2*(a+e)*q+32*(j-1)*z*z
 assert S<0
 if identity:
  D=[sum(F((-1)**b*b**k*comb(2*U,U+b),comb(2*U,U))*beta(x+b,y)/beta(x,y) for b in range(1,U+1)) for k in (1,2,3)]
  E=[sum(F((-1)**b*b**k*comb(2*U,U+b),comb(2*U,U))*(beta(x+b,y)+beta(x+b+1,y))/beta(x,y) for b in range(1,U+1)) for k in (1,3)]
  cq,cqa=correction(m,j,j-1);cv,cva=correction(m,j,j)
  assert cq==2*B0*(H*D[0]+D[1])
  assert cq+cv==2*M*B0*E[0]
  assert cqa+cva==2*M*B0*(U*U*E[0]-E[1])/J
 return [float(q/(j*B0)),float((q+v)/(M*B0)),float(a/(M*B0)),float(z/(j*M*B0)),float(S/(M*j**4*B0**2))]
for m in range(4):
 for j in range(4,12):check(m,j,True)
for m,j in [(m,j) for m in (0,1,3,8) for j in (32,64,128,256)]+[(4,64),(8,128),(16,256),(16,512)]:
 print(m,j,*check(m,j))
```

## Next

The LD real sign conjecture is now settled asymptotically for the entire family, assuming the pinned LE/LF proofs; finite exceptional d below an unspecified threshold are not settled by this statement. The important remaining problem is modular nonvanishing at eligible p: signed kernel moments give exact rational identities but real asymptotics are not p-adic estimates. Seek modular certificates or a bound on joint compatible large-prime assignments for a single positive-budget integer candidate. No new formal Task/Result/review/admission; existing d<=5000 bridge unchanged.
