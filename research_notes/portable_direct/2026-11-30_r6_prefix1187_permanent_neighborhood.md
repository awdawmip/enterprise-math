# PREFIX-1187 — Scale-only frontier and permanent neighborhood obstruction

2026-11-30. Continuation of R6 PREFIX-1186, immutable source 3984a366e44a8e7a0e53bbc622af631e700bacd6. Historical R6 Activity RA-0ABD84561C86E53067DB0322 / EM-DIRECT-780BBE; this is independent informed continuation, not an authenticated new CLAIM. External auxiliary spectral observer; retain all 15 observations and 12 shared columns, frozen P000 V5 f42f2906 and Stage46, radial representation, anchor, affine transfer and primitive reduction hypotheses. AUTHOR_ANALYTIC_PROOF / EXACT_RATIONAL_AUXILIARY_COMPUTATION / COMPLETE_FINITE_ENUMERATION / CONDITIONAL_STAGE46_APPLICATION / NOT_REVIEWED.

## Fixed input and search

Inherited archive PREFIX-1186-execution-evidence.zip SHA256 60bc2ffb54699e56004287d91faf34a641ba71e9c1d7117d11bacdb44defede4; incremental manifest verified; grid1185.json SHA256 87f9baa3730ebd909a651bd129755771143aa983ae1b63e4de124a29f3e518bc. At L0=10^166, t=L/L0>=1, v=A(X-r)+B(Y-u)-m with X=p/q,Y=h/q, U=[C,diag(e)], a=-KA/L0^2,b=HB/L0. Feasible means v=Uz+alpha*a+beta*b, ||z||inf<=1, 0<=alpha<=t^-2, 0<=beta<=t^-1. Use all original columns, never identify auxiliary fibers with native states.

For every signed direction n, feasibility implies n.A X+n.B Y<=n.A*r+n.B*u+n.m+sum|n.U_j|+(n.a)_++(n.b)_+. Reuse 91 quotient normals and inverse pivot directions (zero-based pivots [5,0,3,15,16,4,1,19,20,21,22,23,2,25,26]). Exact intersection yields a 5-vertex external section (widths about 2.8709200364e-161 and 1.3772348535e-160). Recenter with S0=10^166. For Q=10^109 coordinate box is [-292,193] x [-26,87] x [-162,163], volume 18061704; previous coordinates volume 432879928620258880992. Check V W=I with integer V,W. For each row of V, the two extremes of its affine form on the section have nonnegative two-active-constraint dual certificates. Multiplication by 1<=q<=Q gives the exact integer box; clear all rational denominators, intersect integer third-coordinate intervals. Alternate eliminated-coordinate order gives the identical 28 points, all primitive. This proof does not depend on LLL quality. The wider Q=3*10^109 exploratory exact search returned 1208 points, 1052 primitive; this larger list has not received the alternate enumeration or full fiber classification.

## Classification and certified bound

At Q=10^109, 21 signed-model feasible and 7 strictly excluded; at alpha=beta=0, 12 feasible and 16 strictly excluded. All 56 signed/zero fiber witnesses checked by exact rational arithmetic, strict inside box or strict support separation with nonzero parameter response. Nine finite-only, twelve permanent, seven all-scale excluded. Permanent indices (sorted by q): 9,12,15,16,18,19,20,22,23,25,26,27.

For each finite-only candidate orient its zero-scale normal so d=n.v-sum|n.U_j|>0. aa=(n.a)_+,bb=(n.b)_+. Feasibility implies d*t^2<=bb*t+aa. Exact bisection at step 10^-8 yields strict sufficient endpoints, indices and integer numerators: (3,178569794),(5,175298661),(6,7759934664),(8,106804146),(10,1794961821),(11,983347541),(14,201809494),(21,711716169),(24,208855397). Each endpoint passes the strict quadratic and preceding grid point fails it; these are not globally optimal thresholds. Uniform sufficient threshold 77.59934664 leaves precisely 12 permanent fibers in the stated finite range.

Conditional on the inherited analytic reduction, the exact gap lower bound is the minimum remaining denominator. At t>=1:
6622016743162087292257743612624978828823152016123067543276468362767651779776945169977684469833143562269378150.
At t>=1.78569794:
7100874868766817538449924066206483814518586642869710375744312582821225938884170679524563969736255672499310818.
At t>=77.59934664:
7524162631037653552344697110667867111277059607636376817836182524221467816993556325381438428625921318938816847.
In particular the last bound holds at L>=7.759934664*10^167; approximately 7.52416263104e108. No new raw moments, radial integration or anchor calculations.

## Permanent-neighborhood lemma and global consequence for this model

If an exact rational parameter pair (X0,Y0) has a zero-scale witness U z0=v0 with sigma=1-||z0||inf>0 and e_i>0, set D=max_i (|A_i|+|B_i|)/e_i. For D>0, rho=sigma/(2D). For any |delta X|,|delta Y|<=rho keep the shared coefficients unchanged and add (A_i delta X+B_i delta Y)/e_i to the independent coefficient i. This restores the exact equation, and all coefficients have absolute value <=1-sigma/2. The entire parameter square is therefore zero-scale feasible, hence feasible at every t>=1. No observation or shared residual is discarded. If X0 is not an integer, shrink rho if necessary so the X interval avoids integers; if X0 is integer, one can choose an interior noninteger X first. For every prime q>ceil(1/rho), rounding qX0,qY0 to nearest integers gives a pair within the square, with p not divisible by q, so gcd(q,p,h)=1. Thus there are primitive auxiliary relations at arbitrarily large prime denominators; pure scale growth with this fixed observer cannot yield unbounded separation. This is a model-specific obstruction, not a counterexample to the mother number-theoretic conjecture.

Exact test at index 9 yields sigma=0.012361281597 (minimum slack of that witness), rho approximately 9.50341372170171e-182. All 15 inequalities rho*(|A_i|+|B_i|)<=sigma*e_i/2 and positivity of X,Y and avoidance of integer X are verified using rational numbers. ceil(1/rho) has 182 digits. The bound is conservative; a larger certified neighborhood using the shared-column inverse remains a possible improvement. This strengthens the earlier finite-list permanent obstruction to an infinite-family obstruction at the fixed observer, with an explicit witness. It does not change the inherited native geometry transfer obligation.

## Reproduce and preserve

Extract inherited archive, verify PREFIX1186_SHA256SUMS. From search1186.py replace 1186 by 1187, 10**164 by 10**166, 10**107 by 10**109. Execute search1187.py with Q=10**109; optional separate exploratory run Q=3*10**109 before main run. Generate classify1187.py and classify1187_zero.py by replacing 1186 with 1187 and 10**164 with 10**166. Execute both. From verify1186.py replace 1186 by 1187; 10**164 by 10**166; 3*10**108 by 10**109; pivot list as above; len(P)==8 by len(P)==5; expected box as above; len(rows)==25 by len(rows)==28; '25 primitive' by '28 primitive'; (19,6) by (21,7); (0,25) by (12,16); len(threshold)==19 by len(threshold)==9; ceil(F(d,j)) by -((-d)//j) (same exact ceiling for j<0, avoids Fraction normalization). Run verifier. A first run with fraction ceilings timed out; exact integer-ceiling version completed and passed all checks. Scale script computes the endpoints and neighborhood by the stated formulas from the frozen certificates. Executed SHA256:
search1187.py 5f75152e70154bf71d39eea3b80b127f480cd3574759055462b116e5314c5544
search1187.json 1fe9fc5cb2649e32e68eaf311faf5ff96f8f2f7ef4ffd73fe8593ba678cf6535
classify1187.py 1e66d9bcb8715ed9c634868e566a90421c22a273ad1d6a0b8a6f2fae66f0c8d8
classify1187.json 9528f6f65d076c27f13c051d6f6dbda128156b70bfe4957ae5b9f84c8e610d2f
classify1187_zero.py edeeaf9d8663969b8a717e5d613fb8a625b12f6fb4d7132d4954817d199bcbe2
classify1187_zero.json d15c5cadafd795db0fe176a29b688624fd4a140fff72613d9a0a8103c9a6c232
verify1187.py c1709ddcc0b69e44df67a922c8aa3002bbb9d6586c1b73204ec2ad83bee1419a
verify1187.log 38040c94e4a5ae12650935cdf4b0eebe2f7d3ca6cab139064e5e1f266205a853
scale1187.py 8093448c35c30d6fba169e9f5ceb73ecbd1e03f164b7abe0e0346175168d6862
scale1187.json 3b0fb04db124478ee757d022c43e65e90d9d60c46abb02efb8eb22914cf849ca

## Control and next

Owner query r6-20261130-0149-live-owner-read SUCCEEDED/error=null; snapshot as_of 2026-11-29T17:50:09.303181Z, 550 tasks, LEASED filter empty, complete event pages revalidated, source 80369eb5c4b82ddff315dd9da5e61bc4f5db29a7 unchanged at completion. No shared task mutation or authenticated claim. Current account entry snapshot 4f110e28dce3b44e0858bfca0e8c4d5fa0251fc9. Next: raise raw moment precision M beyond 10^175, diagnose shared-coefficient and final-grid payments, and use the actual centers to eliminate 12 permanent plus nine finite candidates at L0=10^166. Keep Q=10^109 certified search; no repeat of 28-fiber classifications. The wider list requires full verification before claims. Native transfer, inherited anchor confirmation, independent scientific review and B_fix,odd(32) remain open.
