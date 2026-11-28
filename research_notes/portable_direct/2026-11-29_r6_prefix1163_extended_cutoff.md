# PREFIX-1163 — extend the local radial integration cutoff, clear the saturated finite fiber

Date 2026-11-29. Author EM-DIRECT-780BBE / TASK_RESEARCH, RA-0ABD84561C86E53067DB0322. Own registration r6-20261123-2358-session-start-own-v1 SUCCEEDED; same managed session recovery reports not closed/revoked. No CLAIM or shared task-state modification. Owner query r6-20261129-0146-owner-scan SUCCEEDED, inventory INV-be5b2ff9d342e5210463cc3ee7e8d3ce as of 2026-11-28T17:47:26.437389Z, Source 6fd8595a59f78b92dbc10cca255b697d948e7c7c, 547 tasks, LEASED list empty; Source and event guard unchanged at completion. Global entries matched immutable main 26a5839403cf4dcd1b1ad305fd32adcbffe12c60. Frozen P000 V5 f42f2906d77f24085c123f3ccfe9667d41caa96d and joint-observer, Heartbeat and residual fidelity companion contracts retained. Auxiliary arithmetic of the inherited spectral observer, not a new native Heartbeat computation.

## Scope and inputs
Continue PREFIX-1162 at 0a4fa0933c3876e040c47526c362f715d68b7a21:research_notes/portable_direct/2026-11-29_r6_prefix1162_finite_fiber_saturation.md and verifier f6c4815649b9b991f029e1d8c5cf37ae55a1b71a. Its input archive SHA256 021487f79fbe502a78ed9cfada487e3f6bfaf254073771b62906cc23eb761450; nested PREFIX-1161 archive and both manifests checked. Inherit Stage46 asymptotic, shared anchor exit, affine transfer, primitive-relation reduction, radial density/Frobenius representation and channel absolute-mass bounds on [0,36]. No independent review. Continuous endpoint unchanged (4.72478e43).

## 1. Discriminating sensitivity
For the previous least-q zero-scale candidate, hypothetical shrinkage of point rows by 10^6 yields separation 1.16627; shrinkage of rows 2..9 by 1000 gives 793.1845; shrinkage of rows 10..14 by 1000 remains feasible with slack 0.206804955; shrinkage of the six anchor rounding generators by 1000 remains feasible (slack 0.206804945). These are exact affine-model certificates for changed budgets, not physical or analytic error reductions. The actual refinement below does not rely on hypothetical budgets.

## 2. A new observation cutoff, rather than a new raw moment
For the eight low-order rows (k,j)=(10000,0),(10400,0),(10800,0),(11200,1),(11200,2),(11200,0),(11600,0),(12000,0), retain every original whole-domain raw floor at Hraw=10^150 and the 9600 shared anchor. Extend the local integration domain from R<=1 to R<=121/100. Here R is the inherited auxiliary squared radial variable, not a native spatial axis. Set r=11/10, w=1-R/36. The full-domain moments have kernel (1-x/36)^k; the inherited channel total-absolute-mass bounds c_j=1 (j=0), 6^(j+1)/(j+1) (j=1,2) give the outer-tail bound c_j w^k on [R,36], since the kernel is nonnegative and decreasing there. This uses the same mass bound as the earlier c_j(35/36)^k, not any assumption of a smaller mass.

For alpha>=0 an integer or half integer, let I_alpha(k)=integral_0^R x^alpha (1-x/36)^k dx. Integration by parts gives
I_alpha(0)=R^(alpha+1)/(alpha+1);
I_alpha(k)=[k I_alpha(k-1)+R^(alpha+1) w^k]/(k+alpha+1);
I_(alpha+1)(k)=36[(alpha+1) I_alpha(k)-R^(alpha+1)w^(k+1)]/(k+alpha+2).
Since sqrt(R)=11/10 is rational, all endpoints are rational. The first recurrence propagates lower and upper endpoints monotonically; the second subtracts the opposite endpoint of the boundary term. Implement outward rounding at 10^285 after each recurrence step; independently check 48 small cases against the finite exact binomial sum, then require equal floors at J=10^170 for every integrated summand.

Replay the frozen Frobenius recurrence at N=400 instead of 300, retaining the original six anchor coordinates. The inherited diagonalization has infinity norm of V equal to 4, and exact recurrence factor [P_*+(n+2)Q_*]/(n-2)<1 for n>=401. Thus max of the last three coefficient infinity norms T bounds all subsequent normalized coefficients. Physical series coefficients z_n have norm <=4T/2^n; the two integrated channels use z_n and z_(n-1), with numerators z_n[2] or -z_n[0]+6z_n[1]+z_(n-1)[2]/2-2z_(n-1)[3], divided by a+n-j (absolute denominator >=1 in the tail). The latter numerator is bounded by 48T/2^n, so 64T/2^n is valid for all used entries. For branch exponent a, bound its tail uniformly on [0,R] by 64 T R^a (R/2)^(N+1)/(1-R/2). The sum over four branches times R^3 is <10^-160 (actual approximately 1.71293781275e-210). The six anchor coefficient magnitudes are <=1 by exact inherited packet check. For j=0 integrate the density error over length R; for j=1,2 integrate x times the channel error over length R, conservatively pay R^2. The two added integration-coordinate monomials are exact before rounding. Hence pay
delta_j=c_j w^k+1/(2*10^150)+tail_sum*R^(1+1_{j>0})+(4*(N+1)+1)/J.
Using the midpoint of the raw floor and m=floor(G*M), C_l=floor(G*B_l), e=ceil(G*delta_j)+13, G=10^170, preserves all 12 shared generators and all independent row errors. Other seven rows unchanged. No new raw moment, point evaluation or anchor computation. These are actual new outward-grid integrations, not changed-model sensitivity.

Normalized radii and improvement factors (rounded display):
row 2 3.35582456886e-149 / 1.34783453703e26;
row 3 5.00038023404e-151 / 1.15518152167e23;
row 4 5.00000000044e-151 / 1.47536912890e18;
row 5 5.00000000000e-151 / 3.39149069795e14;
row 6 5.00000000000e-151 / 1.35659627918e15;
row 7 5.00000000000e-151 / 1.88416149886e13;
row 8 5.00000000000e-151 / 2.40622126291e8;
row 9 5.00000000000e-151 / 3073.95666.

## 3. Exact common signed separation of the full earlier 116-list
Reuse the complete PREFIX-1162 search at L0=10^148, Q=10^94: full box 882, 187 satisfying inequalities, 116 primitive gcd(q,p)=1. Earlier completeness remains valid because the true inputs satisfy the old outer model as well as the new model; no assumption that the newly rounded affine set is nested in the old one is needed. Preserve all candidates until tested.

In the new model U=[C,diag(e)], offset v=A(p/q-r0)+B(h/q-u0)-m, signed scale segments [0,-KA/L^2] and [0,HB/L]. With a=n.A,b=n.B and S=sum |n.U_j|, positive oriented support is S+K max(0,-a)/L^2+H max(0,b)/L. It decreases monotonically in L. The corresponding negative orientation is -n. The max-volume pivot construction on the 29-generator centered model yields the same unsigned normal for all 31 prior saturated zero-scale candidates at L=10^152. Recompute both orientations using the original uncentered signed support formula and exact rational arithmetic. Clearing denominators produces integer tests in (q,p,h). Applying only these two opposite orientations of ONE normal to the entire 116-list at L0=10^148 strictly excludes ALL 116, with minimum oriented ratio >49 (approx. 49.898306424803174, index 84 zero-based). The 31-list is strictly excluded too. This is not a claim that the old witnesses were invalid: they were feasible in a strictly less informative observation model. At L>=10^148, Q=10^94, the inherited conditions therefore imply b-a>=q>10^94. Previous bound at same L was 3.7724454135898e93, improvement >2.65. No new larger-denominator search or stitched endpoint claimed in this unit.

## 4. Reproduction
Extract PREFIX-1162-execution-evidence.zip, then extract its nested PREFIX-1161 archive into the same directory. Use refine1163.py followed by clear1163.py. The former rebuilds N=400 coefficients and eight integration rows from inherited raw floors, and finds candidate normals; the latter verifies signed supports exactly for all 116. No numerical LP feasibility is used as proof. Diagnostic script diag1163.py only investigates hypothetical budgets. Evidence SHA256:
refine1163.py d53153c857b693660c953c88e4d3ceb4548631084ba0f0d5c2e451ec87b7faa4
clear1163.py 637245258674539adb7abecdffcfbb8b49da216c35bb3e79103839e504ed6ae2
grid1163.json e084251204330e294736c8cd441da9d3c5510e06b0a54d92bcd855192ce57872
clear1163.json a0f0f2071492136387d826f51beb6231e606423bff84b684d175239f28fe0932
fiber1163.json df97c7176c9eb901e27f26334243daecbe68caa6dc6c1fc984d4c3c7c3233e68
refine1163.log 7457ca8ed3b141e7fae4cd6fe98edcd6c49324b17c302f8f2ae3e16f8f5bd3b9
clear1163.log e974c9bdedbdeb52378676992009db09a36e9b3db17b68ce0b240fbb4c743ac3
diag1163.py a14cb3d9e68e4b28a829d144eebc709a9e8930c8e9e7c4a4acb1d69bf69df1c9
diag1163.log: see execution archive manifest.

Next: rebuild the global joint section from the new eight rows and use the common normal in the integer coordinate metric; preserve all residuals. Seek a larger complete denominator search, then stitch dyadic coverage. The first row remains dominated by its omitted radial tail, while other seven approach the raw grid floor; further cutoff expansion or raw refinement must be justified by sensitivity. Unbounded separation and B_fix,odd(32) remain open.
AUTHOR_ANALYTIC_PROOF / EXACT_RATIONAL_AUXILIARY_COMPUTATION / CONDITIONAL_STAGE46_APPLICATION / NOT_REVIEWED.
