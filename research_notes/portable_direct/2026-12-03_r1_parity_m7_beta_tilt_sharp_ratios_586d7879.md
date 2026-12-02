# Route A: sharp beta-tilt ratio enclosure and improved m7 positivity tail

Date 2026-12-03 Asia/Shanghai. Author EM-DIRECT-0C386E; TASK_RESEARCH / PORTABLE; RA-B82240E8488EF5A1DA5186C4. Mother OBJ-ROUTE-A-PERFECT-PRIME-TABLE-CRITICAL-COFACTOR-ALL-M. Allocation reserve commit 10a9510bde6a94283818f0be00ba0f1b2539ca14, start commit 4764714d4a7371061fb3857861e7cb39df29ec47. Independent non-overwriting analytical study; NOT_REVIEWED. No canonical Task claim, native experiment, protected compact certificate invocation, original trace sample, or generation of its coefficients. P000 and scientific pins unchanged; all following scalar observers are external static analytic auxiliaries, not a native spatial plane or physical time.

## Exact sources and scope

The mapped publication TP2-6498B953D91A8DE6B8CC, blob 9ff1ddad9f9d5eacd45414f971ef67d4f5ec0fb0, taskbook research_tasks/PARITY_M7_ORIGINAL_TRACE_COMPACT_7_8_EXACT_CERTIFICATE_20261016.md blob 876561e40fced226173efb83631403cc8a3964ab, isolates the protected [7,8] 912-entry sufficient certificate. Its freeze 443361c5cfef441b73bb838984ffb6b6830bb357:research_notes/owner_goal_20261016/cm24_convergence_new_anchor/parity_m7/compact_certificate_candidate/FROZEN_HANDOFF.json and README.md preserve that job. We do not execute or modify it. The present independent work is a mathematical extension of the existing large-r moment argument, not an alternative execution of the bounded job.

Consumed proof: 22338e996c7908348438efb449dcf5d8f700a0f7:research_notes/owner_goal_20261016/cm24_convergence_new_anchor/parity_m7/PARITY_M7_ONE_UNCOVERED_INTERVAL_HORNER_OBSTRUCTION.md, equations (1),(5)-(10); nonauthor prior review 18bbd58031fefb48a85ff6d95b600610bc404bc4:research_notes/owner_goal_20261016/p11_independent_native_driver/parity_m7_review/PARITY_M7_COMBINED_INTERVAL_AND_ACTUAL_TRACE_INDEPENDENT_REVIEW.md (blob 1525515ffee3c9fde6a92857a9e2c0f3a7d8e07f). The latter explicitly verifies the complete trace linkage, the coefficient bounds, and positive actual trace G>335/r for all real r>=7^100, while the old lower Horner enclosure has negative leading constant. The existing bound |rG-336|<7^65/r also directly yields positive sign for r>=7^63. Our new threshold is compared to both, not to a purported optimal threshold. Current GitHub search for PARITY_M7 and weighted moment ratio returned no matches; this is not a comprehensive novelty claim.

## 1. General beta comparison theorem

For integer m>=1, real n>=0, integer j>=0, real r with b_minus=r+1/m-n(m-1)/(2m)>0, define
D_j= integral_0^1 t^(mr)(1-t)^n(1-t^m)^j dt, q_j=D_(j+1)/D_j.
Put a=n+j+1, b_plus=r+1/m, b_minus=b_plus-n(m-1)/(2m). Then

a/(a+b_plus) <= q_j <= a/(a+b_minus).                 (A)

Proof. Set y=1-t^m, t=(1-y)^(1/m), S(t)=sum_(k=0)^(m-1)t^k. Since 1-t^m=(1-t)S(t), the probability density giving q_j as E[y] is proportional to y^(a-1)(1-y)^(b_plus-1) S(t)^(-n). The extra factor is increasing in y because S is increasing in t. Relative to Beta(a,b_plus), its covariance with y is nonnegative. For the upper comparison, rewrite the same density relative to Beta(a,b_minus) with tilt g(y)=(m t^((m-1)/2)/S(t))^n (normalizing scalar irrelevant). Define K with probabilities proportional to t^k on 0,...,m-1. E[K]<= (m-1)/2 for 0<t<=1, since pair k and m-1-k has at least as much weight at the smaller k. Thus d log(t^((m-1)/2)/S)/d log t=(m-1)/2-E[K]>=0, so g decreases in y. The covariance with y is nonpositive. The covariance sign follows directly from 2 Cov(Y,f(Y))=E[(Y-Y')(f(Y)-f(Y'))] for independent identically distributed Y,Y'. The beta mean is a/(a+b). Equality holds for m=1 or n=0, strict otherwise. This theorem is a two-sided exact inequality for the unchanged signed-moment representation, not replacement by a positive measure of its entire signed scalar.

## 2. A quantitative second-order refinement

Let b=b_minus and let Y~Beta(a,b). With C=max(4,n(m-1)^2/(2m^2)), 0<=1-g(y)<=C y^2 on [0,1). To prove it, use AM-GM S(t)/m>=t^((m-1)/2) so 0<g<=1. The derivative of E[K] with respect to log t is Var(K)<= (m-1)^2/4 (bounded-variable variance). Hence for 0<=y<=1/2, (m-1)/2-E[K] <= (m-1)^2/4 * (-log t) <= (m-1)^2 y/(2m). Therefore -d log g/dy <= n(m-1)^2 y/m^2 and -log g<=n(m-1)^2 y^2/(2m^2); 1-g<=-log g. For y>=1/2, use 1-g<=1<=4y^2. Write M_k=E[Y^k]=(a)_k/(a+b)_k. Whenever C M_2<1,

0 <= a/(a+b)-q_j <= C M_3/(1-C M_2).                 (B)

Indeed E[g]>=1-C M_2 and E[Y]-E[Yg]/E[g]=(E[Y(1-g)]-E[Y]E[1-g])/E[g], nonnegative by monotonicity and at most C M_3/E[g]. For fixed m,n,j this yields q_j=a/(r+a+1/m-n(m-1)/(2m))+O(r^-3), in particular its first two inverse-r coefficients are determined. The older interval endpoints had different first-order constants, so could not resolve signed cancellation even as r grows. (A) restores that leading coefficient; (B) controls the next order. No assumption of independence among actual q_j is used.

## 3. Specialization m7: recover positive lower-Horner leading constant

Use the exact frozen equal-block specialization m=7,n=6,a_original=c=1,r=7(S+1)>=7. To avoid collision of notation let alpha_j=7+j. For j=0,...,5 equation (A) gives

L'_j=alpha_j/(r+alpha_j+1/7) <= q_j <= U'_j=alpha_j/(r+alpha_j-17/7).

Both r L'_j and r U'_j are in (0,alpha_j) and within 147/r of alpha_j (since alpha_j<=12 and alpha_j+1/7<=85/7). The exact complete scalar from the pinned proof is G=(7^7/6!) D_0 B_0, B_6=c_6, B_j=c_j+q_j B_(j+1). Preserve all seven signed coefficients. A new sufficient lower recursion l'_6=c_6, l'_j=c_j+min(L'_j l'_(j+1),U'_j l'_(j+1)) satisfies l'_j<=B_j by monotonicity.

Published limiting coefficients gamma=(-9702,7154,-2002,273,-455/24,77/120,-1/120) and recurrence beta_6=gamma_6, beta_j=gamma_j+alpha_j beta_(j+1) give beta=(336,1434,-715,143,-13,13/24,-1/120). The old lower recursion had negative limit -3190740/49; the new one has limit 336. This is a repair of the previously demonstrated enclosure obstruction, not a new sign observation from a parameter sample.

## 4. Explicit improved uniform tail

Use the prior independently reviewed numerator bounds directly: C_j=L_r L_(r+7)c_j, ||C_j||_1<7^55, deg C_j<=8+j, leading coefficient 49 gamma_j, L_r L_(r+7)=49r^2+693r+1850. Thus for r>=1,

|c_j/r^(6+j)-gamma_j| < (7^55+2543*|gamma_j|)/(49r) < A/r, A=7^53+7^8.

This is a sharpening of the old conservative 7^56/r, with no new coefficient generation. Let E_j=|l'_j/r^(6+j)-beta_j|. The min of two positive multiples is Lipschitz with constant max of those multiples. Use scaled endpoints rL',rU' and compare first at beta_(j+1) then at actual scaled l'. Since |beta_j|<=1434, E_6<A/r and E_j<(A+147*1434)/r+alpha_j E_(j+1). The same bound also holds for the exact B_j in place of l'_j. Unroll:
E_0 < 726328 (A+147*1434)/r, since 1+7+7*8+...+7*8*9*10*11*12=726328.
At R=7^57, the right side is strictly below 303 by exact integer comparison (see checker). Hence l'_0>33r^6, B_0>=l'_0, and for EVERY real r>=7^57,

G(r)>33/r * product_(i=1)^7 (1+i/(7r))^(-1) >32/r.     (C)

Indeed D_0=6!/(7r+1)_7; the product is >=1-4/r (for r>=7, multiply nonnegative factors and use 1/(1+x)>=1-x, then induct). R>132. All denominators in (A)-(C) are positive on their stated ranges. Relative to the published reviewed cutoff 7^100, this extends the covered tail by 43 powers of 7. Relative to the simple consequence 7^63 of the old 7^65/r bound, it improves by 6 powers of 7. No claim that this is the best existing project threshold: current search returned no matches, no complete newer-frontier audit. The separate [7,8] compact job and 7<=r<7^57 remain unresolved by this argument; the all-m and unequal-gap questions remain OPEN.

## 5. Exact arithmetic evidence

The following independent BigInt arithmetic was actually executed in code-mode on published limiting constants and integer bounds only, not the protected certificate or original trace:
```js
let p=1n,s=1n;
for(let j=0;j<6;j++){p*=BigInt(7+j);s+=p}
const b=[-9702n*120n,7154n*120n,-2002n*120n,273n*120n,-455n*5n,77n,-1n];
for(let j=5;j>=0;j--) b[j]+=BigInt(7+j)*b[j+1];
const A=7n**53n+7n**8n,C=A+147n*1434n,R=7n**57n;
const checks=[s===726328n,b[0]===40320n,
 b.every(x=>x<=1434n*120n&&x>=-1434n*120n),
 2543n*7n**5n<49n*7n**8n,s*C<303n*R,R>132n];
if(!checks.every(Boolean)) throw Error('bound check failed');
```
Actual: all 6 true; b scaled by 120 = (40320,172080,-85800,17160,-1560,65,-1); R=1481113296616977741464105532513750734030421355207; ceil(s*C/R)=303. Written proof carries the general result; finite arithmetic checks only the stated constants. No native BRC runtime nor independent review. The author chose beta tilt rather than the protected job.

## Next

Use (B) to derive higher signed Horner coefficients and exploit reduced numerator norms or sign-aware bounds for moderate r; check other m under their actual kernel coefficient bounds. Retain the original protected [7,8] certificate and do not re-run its frozen job outside its genuine authority. Compare newer archived frontier and obtain independent mathematical review when applicable.
