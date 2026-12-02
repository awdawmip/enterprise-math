# R284 — diagonal p-adic jet: proof and recovery checkpoint

Original PORTABLE worker 6aca19ad73b48191855f3936035e18f4, original slot 52bafc53-cbfc-8333-b54b-1cdb23de972a. This note is a recovery of the already begun unit, compiled by the same automation lane in platform run 6ef337d9-b6e8-832a-bb0c-a5ad76542995. Native RA/Activity unconfirmed; NOT_REVIEWED. No native task, claim, review or BRC physical execution. Frozen auxiliary arithmetic source unchanged: P000 V5 f42f2906 as inherited, LD fd82f610a40ba5249e5d5d5da05d6e58ba6bae99, LY 6d9a455c60662f43b08232e3c07a1ace8ce1da04. No native geometry transfer.

## Source and actual scope
- Exact earlier definition, eligibility, full joint residual and unit-denominator crossing: 9ae738864baa89896bc0b5ca3971e001447a5843:research_notes/portable_direct/2026-12-02_r2_r284_prime_power_lift_afb9d2f9.md.
- Its upstream checker: 5d76cd3319d0e3d19069b2b122eccda05d84a548:research_notes/portable_direct/2026-12-02_r2_r284_prime_power_lift_afb9d2f9.js, blob 8a9f26cd27ec37f71c565596772a4f34f104aed6.
- Original slot's saved new checker: 0936a66d0fc1bd3d8b56a6919dde4c25c340d113:research_notes/portable_direct/2026-12-03_r3_r284_diagonal_padic_jet_52bafc53.js, blob b57c0258a0a70cee651a228a31db0f928d91a4f7.
- Both exact immutable code texts fetched and executed together in recovery V8 by new Function(upstreamText+"\n"+downstreamText+";return r284JetReport();")(). Elapsed 32.396 s; results below. This is an author reproduction, not independent review. No new slot consumed by recovery.

## 1. Full residual and exact diagonal factorization
Use the upstream definitions: u=q+d, m=2q+d, R_n(k)=product_{i=0}^{k-1}(n-i)/(n+i+3), l=d-k. a_k=(k+1)(l+1)R_u(k)R_m(l), b_k=(k+1)l R_u(k)R_m(l-1) for l>0 and zero otherwise, v_k=(u-k)(u+k+2)/(2u(2u+1)); V=sum a_k, Q=sum b_k, A=sum v_k(a_k+b_k), E=R_u(d)q(2d+3)(m+2)/(2(2u+1)(4m+2)), W=A+E, Z=qA+Q+V. The residual is C=3q(4q+3d+1)^2 WQ-32(3q+d+1)Z^2.

Fix odd d with h=(d+3)/2 in the allowed range 3<=h<d, M-type pole x=2q+2d+2-h=2q+(3d+1)/2. Fix eligible odd prime p>2d+3 with all non-pole denominator factors and H=2u(2u+1)(4m+2) units on x=0 mod p. Scale the singular prefix by x before crossing, as in upstream. Use subscript s for x-scaled V,Q,A,E,W,Z. These are rational functions of x with p-unit denominators on the whole p-adic disk x in p Z_p, since 2 is a unit, and the crossing cancels x. Their Taylor expansions about 0 have p-integral coefficients: expand the numerator polynomial and each reciprocal denominator with unit constant coefficient. This is a rational algebra identity, not a claim about physical continuity. Since 4q+3d+1=2x, the full F=x^2 C satisfies
F(x)=L(x)x^2-B(x)Z_s(x)^2, L=12q W_s Q_s, B=32(3q+d+1).
No branch or endpoint is removed. At x=0 the M-type scaled E_s=0.

Assume L(0), B(0) p-units (as checked for the 13 cases below). F(pt) has identically zero constant and linear jet mod p^2 iff Z_s(0)=0 mod p: necessity from F(0)=-B(0)Z_s(0)^2; sufficiency because Z_s(pt) in p Z_p and x^2 in p^2 Z_p. For p>2 and finite k=v_p(Z_s(0))>=1, write c=Z_s(0)/p^k mod p and z1=Z_s'(0) mod p. Then
p^{-2k} F(p^k t) = L(0)t^2-B(0)(c+z1 t)^2 mod p.
This follows by expanding L,B,Z_s at 0. The formula works also when t=0; the original C at x=0 need not be defined.

## 2. All-depth nonvanishing and exact valuation
If L(0)/B(0) is a quadratic nonresidue mod p, for every nonzero x in p Z_p with e=v_p(x), v_p(F(x))=2 min(e,k). If e>k, Z_s(x) has valuation k by its unit-denominator Taylor expansion and the x^2 term has larger valuation. If e<=k, Z_s(x) has valuation >=e. On dividing by p^{2e}, the reduction is L(0)(x/p^e)^2-B(0)(Z_s(x)/p^e)^2, nonzero since x/p^e is a unit and the ratio is a nonsquare (also if the second term is zero). Therefore v_p(C)=2 min(e,k)-2e at nonzero x. This excludes C=0 for every integer in the eligible disk, not merely within the old finite scan.

If the ratio is square, pick its two nonzero roots s,-s in F_p. The depth-k normalized jet factors as -B(0)[c+(z1-s)t][c+(z1+s)t]. If z1 differs from both s and -s, its two roots are distinct, nonzero and simple, because c is nonzero, p odd and s nonzero. Hensel's lemma gives one p-adic root per branch of the normalized rational function p^{-2k}F(p^k t), whose Taylor coefficients are integral. If a slope vanishes, only the other finite branch is guaranteed; the two-root assertion requires the stated nondegeneracy. When k>1 the coarser depth-one jet may have a double root t=0, so it cannot be treated as a permanent zero class. This result alone neither proves absence of integer roots in square branches nor gives all possible valuations outside the nonsquare hypothesis.

## 3. Finite coverage and recovered execution evidence
The upstream scan is over d=4..35, all q in [ceil(4d^2/5),floor(4d^2/3)], 3<=h<d, U and M, every eligible prime divisor of x. Recovered program counts: 7957 integer points; 90319 U and 117287 M eligible labels; 394 U and 579 M leading zeros; 456 distinct zero-leading classes; 15 identically-zero mod p^2 classes with 37 actual labels. The higher-order scan uses exact BigInt Newton interpolation on values F(pt) mod p^4 at t=0,1,2,3; the Taylor coefficients of t^j are divisible by p^j, hence all j>=4 vanish mod p^4, and 2!,3! are units. The interpolation is exact modulo p^4. Each of the 37 labels was compared against direct recurrence, with zero mismatches and 37 nonzero mod p^3. Class count: 8 no-root, 6 two-simple-root, 1 double-root, with respectively 18,16,3 actual labels. The two U no-root classes are (d,h,p)=(26,7,109),(34,16,113); they have no general diagonal all-depth conclusion here.

The 13 M diagonal classes, shown as d,p,k,z1,L0,B0,L0/B0,depth-k roots mod p:
11,229,1,139,92,26,74,none
13,101,1,9,23,94,40,none
15,43,1,1,20,10,2,none
15,61,1,31,39,18,53,none
17,127,1,35,40,90,71,37/52
21,73,1,22,28,44,67,45/64
21,157,1,121,42,110,106,71/102
21,241,1,75,25,132,86,none
23,109,2,69,55,69,94,65/70
23,439,1,238,329,405,184,none
25,173,1,61,12,46,83,79/163
31,83,1,14,74,13,44,14/56
35,269,1,83,57,222,222,68/247

Six nonsquare classes therefore have the all-depth theorem. Seven square cases satisfy the two-simple-root criterion at depth k. Exact rational specialization diagExact and modular component recurrence independently matched Z,L,B,A,Q,V at x=0 mod p^4 for all 13 cases; every t mod p was checked against the depth-k formula (2105 total). In the unique double case d=23,h=13,p=109, exact Z_s(0)=-4466393247639301143535370/31367009 has valuation 2; its depth-one jet is 72 t^2 mod 109 and depth-two roots are 65,70. No failures in the rerun. The old 7957-point union coverage is not a new result.

## 4. Status and next question
AUTHOR_ANALYTIC_PROOF / AUTHOR_EXACT_FINITE_RECHECK / PARTIAL / NOT_REVIEWED. All-depth nonsquare theorem only within the stated diagonal hypotheses; finite classification not extrapolated. Unbounded R284 integer nonzero remains OPEN. On future equal-share allocation to R284, seek closed rational expression for Z_s(0) in variable odd d, eligible prime factor patterns, and simultaneous-class obstructions to integer roots; handle non-diagonal and square branches separately. No fresh science or protected mutation undertaken during recovery. The original slot's actual finish must be recorded separately; no invented native release or Activity.
