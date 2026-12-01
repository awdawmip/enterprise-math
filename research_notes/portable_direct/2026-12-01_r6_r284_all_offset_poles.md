# R284 — all-offset pole witnesses and uniform supply of eligible primes

Date: 2026-12-01. Author: EM-DIRECT-780BBE, RA-0ABD84561C86E53067DB0322, independent portable research under the allocated mother MP-R1-R284-INTEGER-NONZERO. Original R1 author EM-DIRECT-0C386E retained. No formal Task, CLAIM or Result created; NOT_REVIEWED. P000 V5 frozen pin f42f2906 retained; external auxiliary rational arithmetic, not native spatial attribution.

## Provenance and exact question

Continue the frozen R284 joint residual, not the previous R6 mother. Sources:
- NH: 3c2f9c65f81125b421cbf4a2980b2ff129cc2f0b:research_notes/portable_direct/R284NH_INWARD_POLES_AND_QUARTIC_WITNESS_20261201.md
- NG: 42a92cd202859d354ff6227862a231ba8715d930:research_notes/portable_direct/R284NG_JOINT_DENOMINATOR_BARRIER_AND_POSITIVE_TERMINAL_POLES_20261201.md
- NF: 573edde9f3eed71d32626e97e2e09298e7194c43:research_notes/portable_direct/R284NF_FACTORIAL_DENOMINATOR_AND_ENDPOINT_BRIDGE_20261201.md
- Frozen LD fd82f610a40ba5249e5d5d5da05d6e58ba6bae99, LY 6d9a455c60662f43b08232e3c07a1ace8ce1da04 inherited unchanged. KC/NF uniqueness not re-proved. No repository-wide novelty assertion.

Let integer d>=4 and q in J_d=[ceil(4d²/5),floor(4d²/3)], u=q+d, m=2q+d, R_n(k)=product_{i=0}^{k-1}(n-i)/(n+i+3). For k=0..d, l=d-k, define

a_k=(k+1)(l+1)R_u(k)R_m(l),
b_k=(k+1)l R_u(k)R_m(l-1) for l>0, else zero,
v_k=(u-k)(u+k+2)/(2u(2u+1)).
V=sum a_k, Q=sum b_k, A=sum v_k(a_k+b_k),
E=R_u(d)q(2d+3)(m+2)/(2(2u+1)(4m+2)),
W=A+E, Z=qA+Q+V,
C=3q(4q+3d+1)^2 WQ-32(3q+d+1)Z^2.
H=2u(2u+1)(4m+2).

## Theorem 1 — generic inward-offset pole test

Choose 3<=h<=d-1 and n=u (U type) or n=m (M type), x=n+d+2-h. Let p be a prime divisor of x with e=v_p(x)>0. Require p>3d+1 in U type and p>2d+3 in M type, p not dividing H, and p not dividing any factor of the other prefix denominator. The last condition is automatic for p>3d+1, by the NG difference bound.

B=x R_n(d-h) mod p is a unit. Indeed the prefix ends at the factor x, no second denominator multiple occurs since p>d, and the numerator residues are -(d+2-h+i), of nonzero magnitude at most 2d+1-h<p. Scaling by x removes the exact e-fold pole. For t=0..h,
x R_n(d-h+t)/B = T_t mod p,
T_t=(-1)^t binom(2(d-h+1)+t-1,t).
This follows by successively multiplying by (-2(d-h+1)-i)/(i+1), i=0..t-1. All smaller scaled prefixes vanish modulo p.

U type: only k=d-h+t, l=h-t survive, with normalized contributions
a'_k=(k+1)(l+1) T_t R_m(l),
b'_k=(k+1)l T_t R_m(l-1) if l>0, else zero.
E'=T_h q(2d+3)(m+2)/(2(2u+1)(4m+2)).
M type: only k=0..h, l=d-k survive, with
a'_k=(k+1)(l+1) R_u(k) T_{h-k},
b'_k=(k+1)l R_u(k) T_{h-k-1} if k<h, else zero.
E'=0.
All expressions here are evaluated modulo p; other-prefix numerator zeros are retained. The scalar v_k is unchanged. Define V',Q',A',Z' by replacing a,b with a',b' and using the same weights. Then
P=3q(4q+3d+1)^2(A'+E')Q'-32(3q+d+1)(qA'+Q'+V')²
and exactly
x² C = B² P mod p.
Proof: every x-scaled original term is integral at p, and its reduction divided by B is exactly the displayed truncated sum. Substitute into the homogeneous quadratic expression C. No joint branch or endpoint is discarded except when its scaled reduction is identically zero by divisibility. If P is nonzero then v_p(C)=-2e, hence C is nonzero. The tail sum takes O(h) field operations once the hypotheses are checked; the supplied checker explicitly scans the other denominator interval, and is not claimed sublinear end-to-end. Prime generation/factorization cost excluded from field-operation count.

The P residue depends on d,h rather than on the original q after substitution:
U: q=-2d-2+h, u=-d-2+h, m=-3d-4+2h.
M: q=-d-1+h/2, u=(h-2)/2, m=h-d-2.

## Theorem 2 — no fixed-offset identity obstruction

For fixed integer h>=3, both rational functions P_U,h(d), P_M,h(d) are nonzero. Let c=(-2)^h/h!, c'=-hc/2. As d grows with h fixed, T_h=c d^h+O_h(d^{h-1}), T_{h-1}=c' d^{h-1}+O_h(d^{h-2}).

U: for each fixed l, R_m(l)=1+O_h(1/d). At k=d-h+t, v_k=-t/(2d)+O_h(d^{-2}); the top term t=h dominates V' and A', and t=h-1 dominates Q'. Consequently
V'=c d^{h+1}+O_h(d^h),
Q'=c' d^h+O_h(d^{h-1}),
A'=-(h/2)c d^h+O_h(d^{h-1}),
E'=(c/4)d^{h+1}+O_h(d^h),
Z'=(h+1)c d^{h+1}+O_h(d^h).
The first coefficient 3q(4q+3d+1)^2=-150d³+O_h(d²). The second summand in P has degree at most 2h+3, so
P_U,h(d)=(75h/4)c² d^{2h+4}+O_h(d^{2h+3}).
The leading coefficient is positive.

M: u=(h-2)/2 is fixed, v_0=(h+2)/(4(h-1))>0; the fixed R_u(k) are constants, including zeros. The k=0 term dominates V',Q',A', giving
V'=c d^{h+1}+O_h(d^h), Q'=c' d^h+O_h(d^{h-1}),
A'=v_0 c d^{h+1}+O_h(d^h), Z'=-v_0 c d^{h+2}+O_h(d^{h+1}), E'=0.
Since -32(3q+d+1)=64d+O_h(1) and the first summand has degree at most 2h+4,
P_M,h(d)=64 v_0² c² d^{2h+5}+O_h(d^{2h+4}).
Again the leading coefficient is positive.

For U, multiplying by the square of h! times the product of the h other-prefix denominator factors times H clears denominators and yields a nonzero integer polynomial of degree 4h+10. For M, denominators depend only on h, and a fixed integer multiplier yields an integer polynomial of degree 2h+5. For each fixed h and sufficiently large d, only O_h(1) distinct primes >2d can divide each numerator, by its polynomial growth; under the unit conditions those are the only possible vanishing residues. This is not uniform for h growing with d, nor does it ensure a particular fixed offset has a large prime.

## Theorem 3 — uniform supply in both full intervals

For each n=u,m, B_n=binom(n+d+2,d). Uniformly on J_d, log B_n=d log d+O(d), since n=Theta(d²). By the binomial Legendre formula every summand of v_p(B_n) is 0 or 1, hence v_p(B_n)<=floor(log_p(n+d+2)). The total logarithmic contribution of primes <=3d+1 is O(d), using the elementary Chebyshev bound pi(y)=O(y/log y), as in NG. For p>3d+1, p² exceeds n+d+2<=4d²; these primes each divide one and only one denominator factor, and two such primes cannot divide the same factor. Each contributes at most 2 log d+O(1). Thus at least d/2-O(d/log d) distinct offsets carry a prime >3d+1 in EACH interval. The two prime sets are disjoint: if p divides u+i+3 and m+j+3, then it divides (m+j+3)-2(u+i+3)=j-2i-d-3, nonzero of magnitude <=3d+1. Removing h=0,1,2 and primes dividing H=O(d^6) removes only O(1) such offsets. Hence each family has d/2-O(d/log d) eligible generic witnesses for Theorem 1, uniformly in q. Their residues may still vanish. A hypothetical integer zero must satisfy ALL those vanishing congruences simultaneously. The prime supply bottleneck for the full intervals is therefore removed; simultaneous residue nonvanishing at variable offsets remains open.

## Executed exact evidence

Checker: f89a3cdd8128d905ae8a4a4557c4e200be6135b6:research_notes/portable_direct/2026-12-01_r6_r284_all_offset_check.js (blob 00cf32b0f3ab92f0d537403e47ad9d2da140589e). Run in V8 by new Function(source+";return run();")(). Two independent executions of the same algorithm returned matching counts. All legal d=4..35, q in J_d were enumerated, with integer bounds exact in this finite range; all modular arithmetic uses BigInt.

7957 legal points; previous NG/NH witnesses 7919; new generic witnesses alone 7952; union 7957. All 38 previously uncovered points now certified. Eligible labels U 90319, M 117287, total 207606; nonzero labels U 89925, M 116708, total 206633; zero leading residues U 394, M 579, total 973. Excluded by scalar or other-prefix denominator tests U 513, M 4320; not counted as evaluated. Zero leading residue is not a root. At each of the 38 previous misses, the first new nonzero label was independently checked against the full original p-adic prefix evaluation, including scalar endpoint and both weighted branches; all 38 passed. 36 first witnesses have h=3 and 2 have h=4. Thus fixed offsets through 4 suffice in union with old witnesses for this small rectangle only.

Rows [d,q,type(0 U/1 M),h,p,e,P,full x²C mod p,count new nonzero]:
[[6,43,1,3,97,1,40,38,2],[10,94,0,3,113,1,112,44,8],[10,133,0,4,151,1,77,119,8],[12,183,0,3,103,1,64,81,12],[13,148,0,3,173,1,93,120,11],[13,182,1,3,389,1,117,372,12],[17,334,0,3,367,1,362,134,18],[18,333,1,3,701,1,115,675,18],[19,332,1,3,701,1,662,523,18],[22,472,0,3,103,1,15,32,24],[22,644,0,3,229,1,87,139,22],[23,470,0,3,103,1,39,22,25],[23,642,0,3,229,1,192,196,24],[25,663,0,3,89,1,12,63,25],[26,848,1,3,1747,1,1400,1574,29],[27,813,0,3,433,1,82,37,27],[27,847,1,3,1747,1,340,1141,30],[28,812,1,3,73,1,1,19,28],[28,932,1,3,101,1,93,44,35],[28,979,0,4,1033,1,634,590,28],[29,811,1,3,73,1,3,57,28],[30,1159,1,3,2377,1,827,688,35],[30,1179,0,3,619,1,347,575,32],[30,1185,0,3,311,1,114,154,31],[31,1158,1,3,2377,1,1476,1061,35],[31,1178,1,3,2417,1,2301,1403,34],[31,1184,1,3,347,1,110,277,32],[31,1280,0,3,149,1,21,75,33],[32,1040,0,3,1103,1,1061,1010,32],[32,1095,0,3,193,1,14,98,35],[32,1207,0,3,127,1,31,115,36],[33,1039,1,3,2143,1,66,1258,33],[33,1094,1,3,751,1,380,235,36],[33,1206,1,3,2477,1,241,679,36],[34,966,0,3,1033,1,241,418,32],[34,1205,1,3,2477,1,2441,515,37],[35,1204,1,3,2477,1,1552,1885,37],[35,1469,0,3,769,1,671,384,40]].

No new sign scan or endpoint extension beyond NF. Previously certified continuous range 3..5650 remains conditional on inherited KC/NF uniqueness. Unbounded nonvanishing not proved.

## Next question
For growing h, obtain a joint estimate or structural obstruction excluding simultaneous vanishing of P(d,h) modulo all eligible large primes. Preserve the exceptional zero residues and denominator overlaps; do not infer nonzero from prime supply alone. On the next allocated R1 slot, consider exact residue tests at the inherited root-window endpoints and beyond 5650 without repeating the current small rectangle.

## Control and knowledge references
Current owner snapshot INV-e31c2bdd5b22b6f37bdcd34f7211a145, as of 2026-12-01T12:52:59.980693Z; 552 tasks, empty LEASED, original owner query r6-6639f9c1-owner SUCCEEDED. Own recovery r6-6639f9c1-recovery-exact verified registration and no existing run or pending request; metadata alone grants no protected execution. Allocation reserve 5b7d18fc885cd7116ff85540716bb270bb7a4e2d; start 4e4a3de1b57961e168835a1daf538181dbd5ca82. Global canonical entry e8fe157412ae86e829f28f7fbf7783bc57618d4a; current Source 8d0440fec0a3c93bf414c07cd3551bc80a4c3292. No formal Task or protected Activity write represented as completed.
