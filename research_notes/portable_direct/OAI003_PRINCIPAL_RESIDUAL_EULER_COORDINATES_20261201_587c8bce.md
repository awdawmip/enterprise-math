# OAI003 — local overlap witnesses and principal residual Euler coordinates

Date: 2026-12-01. Author: ChatGPT, portable TASK_RESEARCH scientific work; native researcher identity unconfirmed. No native CLAIM/Result/review asserted. Mother MP-OAI003-QUASI-RIEMANN. Platform run 587c8bce-2128-8333-af89-d121f7898ea8; worker 6aca1a0cb1208191aec55f332c71ea1c.

## Frozen inputs and scope
- Project Source fe914a301adc21584b87676f66564dfc725bf004; publication research_task_records/RS-OAI7-003-A-20261007-6F2A81/TP2-0CB17104C1E8768229DA.json (blob 5de01a8c2da8d2a5bcd075201cf7c2ebf86170cc).
- Taskbook research_tasks/RS-OAI7-003-A-20261007-6F2A81.md (blob 890ef1ebc3973a77754ebf4bf7207c1b9b9c0987); frozen source map research_notes/chatgpt_direct/20261007_oai7_6f2a81/SOURCE_MAP.json (blob ce7a7b09af1be6e8f7db1f38be4ce17c6f2d1f77).
- External manuscript openai/math@adc7f1241b42e322a6451854ab7e4b4c146bf78a:preprints/The-Quasi-Riemann-Hypothesis-September-30-2026/build/paper.tex (blob 268c4e3206d460c617d3d2129742a72b831b3def). Read full TeX. Relevant labels prop:completed-reflection, eq:local-F (lines 3734–3846), eq:local-scalar-definition, eq:local-scalar-values, eq:local-unit-factor, eq:local-P, lem:local-euler, eq:local-family-table, eq:local-H-defect (3847–4200), principal data (5501–5556), eq:old-eq:5.13 and eq:old-eq:5.13c (8650–8810), principal slot estimates (15548ff).
- Current normative project portable protocol blob 15c4b2a909baa5042adf95818751a99a4dca84bc; P000/ACTIVE constraints retained, external arithmetic model only. No native BRC/X6 bridge asserted. The full paper and its inter-prime phase cancellation/reflection are not certified here.

## I. Local arithmetic: independent derivation and obstruction witnesses

Let pi be a primary good prime, Q=N(pi), chi its sextic residue symbol extended by zero on nonunits, including the zeroth power. Let G_r=g_{chi^r}(pi,1), omega_p=chi(-1). In A=c*n^3, e=v_pi(c) in {0,1}, l=v_pi(n), t=e+3l; unique e=t mod 3 and l=(t-e)/3 on the support t=0 or 1 mod 3. Do not impose gcd(c,n)=1. For H=u*a^6 retain the unit of u and j=v_pi(u) in {0,...,5}, m=v_pi(a), h'=j+6m. Write k=v_pi(s).

For t>=1, summing over lifts of each unit modulo pi proves
g_{chi^r}(pi^t,pi^h) = Q^(t-1) G_r 1_{h=t-1}, if r !=0 mod 6;
and Q^t 1_{h>=t} - Q^(t-1) 1_{h>=t-1}, if r=0 mod 6.
Indeed, a lift sum vanishes unless pi^(t-1) divides the frequency, after which the sum reduces to the residue-field character; in the principal case subtract the sum on nonunits from the complete additive sum.

Define the source scalar C(t,k,h') by summing, over d mod pi^k satisfying pi^h' = pi^t*d mod pi^k, the product chi(d)^k*g_{chi^t}(pi^t,(pi^h'-pi^t*d)/pi^k). Modulus-one character and Gauss factors mean 1. The exact cases are:
- t=k=0: 1.
- t=0,k>0: 1_{h'=0}, because the unique residue is a unit precisely then.
- t>0,k=0: g_{chi^t}(pi^t,pi^h').
- t>0,k=1,h'>=1: omega_p^(-1)*G_1*g_{chi^(t-1)}(pi^t,pi^(h'-1)).
- All other cases: 0.

For k=1, expand the inner Gauss sum and sum d mod pi. The resulting Gauss sum with frequency -y, y a unit, contributes omega_p^(-1)G_1*chi(y)^(-1), yielding the fourth case. For k>=2 and t>0, the shift d -> d+pi^(k-1)*v preserves the congruence and outer character, while multiplying the inner phase by the nontrivial residue additive character e(-yv/pi). Summation over v gives zero. This is independent verification of the source local scalar identity, not a claim of originality.

Three exact obstruction witnesses:
1. t=4 (c=n=pi), k=0,h'=3 gives Q^3 G_4, nonzero; k=1,h'=4 gives omega_p^(-1)G_1 Q^3 G_3, nonzero. Both are lost by an erroneous coprime restriction.
2. t=6 (c=1,n=pi^2), k=0,h'=5 gives -Q^5, and h'>=6 gives Q^6-Q^5. For pi=1+3*omega, Q=7, these are -16807 and 100842. Replacing the zero-extended principal character with the constant one gives 0 and Q^6 instead.
3. At pi=1+3*omega, Q=7, chi(-1)=-1; the unit frequencies +1 and -1 have equal valuations and opposite nonzero coefficients G_1 and -G_1 (t=1,k=0). Valuation-only compression therefore fails locally. Preserve the source unit factor chi^(k-t)(h_unit)*chi^t(s_unit)*chi^(t-k)(A_unit)*chi^(t-k)(b_*), until its stated cancellation has actually been justified. The residue rho=chi(u/pi^j) stays a unit even when chi(u)=0 for j>0. No inference that the source's corrected global formula is false.

## II. Principal row: exact extraction of two Euler channels

New algebraic consequences, conditional on the source formula for the local P (lem:local-euler), at u=1, w=1, z=1/6. Use the source's conventions. Put h=1/Q, d=eta(p) Q^(-x), R=conj(alpha(p))^6 eta(p)^6 Q^(3-6x), X=1-(1-h)d-hR. Here V=W=Wloc=h. Direct substitution of the j=0 row of the source formula and collecting terms gives
P* = (1+h)(R-d)/(1-R),
P = (1+h)X/((1-h)(1-R)).
The latter follows also from P-P*=1/(1-h)+h/(1-h)=(1+h)/(1-h).
Thus the source normalized Euler factor is
H = (1-h^2)X/((1-d)(1-R)).

Set T=(1-h)d^2-(1-hd)R and E=hT/(1-d). Multiplying (1-dh)X and subtracting (1-d) gives h[(1-h)d^2-(1-hd)R], so
1+E = (1-dh)X/(1-d),
H = (1-h^2)(1+E)/((1-R)(1-dh)).

On every closed half-plane sigma=Re x>=sigma0>1/2, |d|=Q^(-sigma), |R|=Q^(3-6sigma). The factors 1-d and 1-R are bounded away from zero uniformly in imaginary x and the unit phases, with constants depending on sigma0. Consequently
|E| <= C(sigma0) [Q^(-1-2sigma)+Q^(2-6sigma)].
Both exponents are strictly less than -1 for sigma>1/2; the ideal counting bound O(Y) gives normal absolute convergence of the residual Euler product on Re x>1/2. After excluding sufficiently many primes it is nonzero and uniformly close to one on Re x>=sigma0 (no assertion about unexcluded small local zeros). At sigma>=7/8, E=O(Q^(-11/4)), uniformly, and the tail product over Q>P0 differs from 1 by O(P0^(-7/4)).

On the original absolute-convergence half-plane Re x>2/3 the principal residue correction admits the exact factorization
product H_p = zeta_F^S(2)^(-1) L_F^S(6x-3, conj(alpha)^6 eta^6) L_F^S(x+1,eta) product (1+E_p).
The angular character conj(alpha)^6 is unit invariant and multiplicative on the primary generators (and is not claimed finite order). Only the residual product is shown to converge for Re x>1/2: the extracted L-channel may have its own poles/zeros, and no analytic continuation or improved zero-free theorem follows just from this identity.

## III. Principal-slot compensation with explicit first-order phase

At the same residue and with X nonzero, source compensation B=conj(eta(p))*Q^x*P*/P-h becomes P*/(dP)-h. Substituting the formulas above gives
B+1 = -(1-h)T/(dX),
B+1+d = [(1-h)R(1-hd)+d^2 (X-(1-h)^2)]/(dX).
These identities follow by common denominators and X=1-(1-h)d-hR. In particular X-(1-h)^2=2h-h^2-(1-h)d-hR. For sigma>=7/8 and Q>=7, |X-1| <= (1-h)|d|+h|R| < a fixed constant less than 1. The last expression is bounded by a constant times Q^(3-5sigma)+Q^(-2sigma)+Q^(-1-sigma). Therefore
B = -1-eta(p)Q^(-x) + O(Q^(-11/8))   (Re x>=7/8).
Uniformity includes all imaginary x and unit eta. The source leading approximation B=-1+O(Q^(-7/8)) is recovered. Retaining the signed eta(p)Q^(-x) term exposes a smaller remainder at the principal residue. The new error does not apply to nonprincipal rows or to the off-residue physical integral. A weighted prime-slot sum must retain its complex phase. Improving the full paper's contour/low-side estimates requires a new proof.

## IV. Reproducible exact checks

Code: research_notes/portable_direct/OAI003_LOCAL_RESIDUAL_CHECK_20261201_587c8bce.js at ecc3b11b443d8941a98a6daf34f4b1839d7a21c0, blob 0adbc514a6fc721c25c02545ff032ef91926dc25. Executed, committed, full-byte reread, executed reread version: identical output.
{"scalar_cases":138,"scalar_coefficient_comparisons":3801270,"direct_gauss_terms":7730172,"overlap_nonzero":2,"principal_zero_extension_cases":4,"unit_phase_witnesses":1,"rational_identities":600}

Actual split primes (a,b)=(1,3),(4,3),(-2,3) of norms 7,13,19. Tested t=0,1,3,4,6 at norm 7; t=0,1,3 at norm 13; t=0,1 at norm 19; k=0,1,2 except t=6 with k=0,1; h'=0,...,t+2. Representatives use the cyclic rational-prime-power quotient, valid for split prime powers. Sextic phases represented exactly in the basis 1,zeta_6 with zeta_6^2=zeta_6-1; additive phases by polynomial coefficients modulo Phi_(Q^t)(Z)=sum_{i=0}^{Q-1} Z^(i Q^(t-1)), with Q coprime to 6. All Number operations in the bounded enumeration are exact integers below 2^53 (not complex floating estimates); rational checks use BigInt. Count of coefficient comparisons includes zero coefficients and unit-phase comparison. Four rational identities on 150 parameter tuples; these are supplementary checks, not substitutes for the symbolic proof or the analytic estimate. Initial syntax error corrected before successful runs.

## V. Evidence boundary and next action

AUTHOR_PROVED for the written conditional algebraic consequences, EXACT_SUPPLEMENTARY_FINITE_CHECKS for the actual local enumeration, NOT_REVIEWED. No claim to prove the external paper's zero-free theorem. Next: derive the weighted principal-slot phase sum and a physically compatible low-side estimate before proposing enhanced exponent bounds; test whether a second-order slot subtraction preserves the original transform and compare the full off-residue correction. Do not repeat the completed scalar checks.

Reserve/start readbacks: 1d84ea26d1c2a12559db2aab6ddfc28c6113dbdf / cc1fc3dfd07d18a0587fbfaf48645ffe20be8337. Global minimum service score 0; 58 groups tied at the observed roster; three concrete permissible portable candidates supplied, 55 had no candidate in the supplied inventory. Owner/inventory/exact task read requests r4-587c8bce-owner-20261201, r4-587c8bce-inventory-20261201, r4-587c8bce-oai003-20261201 reached SUCCEEDED at latest observed receipt. No formal task-state write or protected native run created. Scientific publication is portable, Activity linkage and independent review remain outstanding.
