# T6 p13 Q18(9,9): complete exact signed-lift join exclusion

2026-12-02. Independent informed portable research, actual TASK_RESEARCH worker 6aca19ad73b48191855f3936035e18f4, platform run b96ab499-0e7c-8332-bf2d-42189fe17e49. AUTHOR_ANALYTIC_REDUCTION / AUTHOR_EXACT_FINITE_CHECK / NOT_REVIEWED / NOT_ADMITTED. No native Task CLAIM, formal Result, Driver review, or native Activity association asserted.

## Result

The entire equal split Q18(9,9) is excluded in the frozen p=13 necessary local model: under common-atom cancellation and the prior exclusion of valuations >=2, there do not exist two distinct valuation-one multisets with each sum q=9, each residual cost at most 810, and all six signatures equal modulo 13^j, j=1,...,6. This removes all remaining seven-to-twelve residue support cases in this equal split and reproduces the zero-residue-code case. No smoothness or maximal-prime condition is imposed. Other Q18 splits and the global T6 lower bound are not concluded.

## Provenance and frozen scope

- Original science d84bd940cfb093cdc60e569f15cad58772a51dca; original EM-DIRECT-D03BC9 / RA-A468735D7C934B25C4B9614F, RR author EM-T6SM-B134BD, Driver EM-DVR-DEBB5E; preserve their contributions. Mother task at 81d91bbba1c634a636523e04e705c142b3325347:research_tasks/T6_SHAPE_MOMENT_GLOBAL_LOWER_BOUND_20260909.md, publication TP2-34B106D2512A298C9647.
- Exact prior local reduction at adeb0b5fce4acb959d93374b5548caeef5a5ea53:research_notes/driver/2026-12-01_t6_p13_q26_two_stage_exact_crosscheck.md (blob 59a3201e33a881cf0f76d910ee8b365b5dfa1f1d). Prior three-support independent note at 7af792a335500be82e884d49c45f9eb9c55b342c:research_notes/portable_direct/2026-12-01_r2_on_t6_p13_q18_three_residue_support_7247c878.md (blob 53910b175add7ad9cd1d0aeefdcddac95c82841f). Current six-support and zero-residue-code exclusion at be82b008e0cf73d8eae070d3c1cf545e1c3cbe4f:research_notes/driver/2026-12-02_portfolio_e37119_rotation4/t6.md (blob 57b7c2481a9564264af2996651e59ec7d964998d). The last note suggested the nonzero codeword lift join; the present calculation implements and exhausts that join.
- Current control at actual main, P000 V4 projection blob c6d4d2d79b09537bdae55253baef9c28583e44dc agrees canonical blob 770e1b157fc10aab7b25d80c2cd52d6fcd07c9dc. ACTIVE worldview blob 739bec415eb8e0772cce0b015232ef6eddead908. Global entry immutable snapshot f3ef44b736a6070b0151f9d8c86d7c0dd938a780; entry blobs a51caacd85a59f4764d14eac868e5197cae2438f / 108cd58e0458070b5f1a8171d2f66c8c3d0aa613. This is exact auxiliary integer arithmetic using the complete signed valuation carrier; no new native physical attribution.
- Reserve 8c385b28aff42e6d122403196757e8cb0ce8ec55, start de49db3e108d3002f93fd84143e3370d92a98e7b; both full ledger bytes read back. Started 2026-12-02T11:20:01.439Z, 75 budget-available mothers, 74 portable candidates, selected service waterline 1, X6 retained within roster (same waterline, no worker candidate; not a lower-waterline deferral). Prior own run safely yielded; prior read receipt equal-share-5523a1d1-owner-inventory SUCCEEDED. Current original owner read r3-b96ab499-owner-inventory SUCCEEDED, snapshot INV-aff4aedf22ac69b16e18ed728e336328, observed 2026-12-02T11:19:22.970271Z, 552 tasks, RUNNING filter empty. No native protected run opened or foreign ownership altered.

## Exact reduction

With p=13, b=(e+1)/13=13q+r, 1<=r<=12, q>=0, exponent e=169q+w_r where w_r=13r-1. Q=9 fixes each residual bound B=2331-169*9=810. For a side let P be the positive-q multiset and n_r its total counts including zero-q atoms. Write d_r=n_r(A)-n_r(B). The necessary signature is S_j= sum b^(-j) mod 13^j. Since the moment identities imply these congruences by the cited p-local reduction, exclusion in this enlarged local model suffices for this split.

Reducing mod 13 gives sum d_r r^(-j)=0, j=1,...,6. Write f(r)=d_r mod13 as a polynomial function of degree <=11 on F13*. Orthogonality of powers shows exactly f in span(1,r^7,r^8,r^9,r^10,r^11). The six coefficients are independent; every residue codeword appears exactly once in the 13^6 enumeration. For nonzero f choose the sign so its first nonzero residue is 1,...,6. For f=0 and d!=0 choose the sign so the first nonzero integer d is positive. For d=0 handle separately below.

Every integer lift is d_r=f(r)+13k_r. Let Pcost=sum w_r max(d_r,0), Ncost=sum w_r max(-d_r,0). Necessary Pcost,Ncost<=810. The recursive lift census enumerates all signed integers satisfying these bounds: remaining positive/negative costs bound k_r exactly; the remaining least possible absolute cost sum w_r min(f(r),13-f(r)) is an admissible combined-cost lower bound. Nothing restricts lifts to their smallest representatives. Thus all 8,311 nonzero signed-lift representatives are included (8,257 nonzero codeword lifts and 54 zero-codeword nonzero lifts).

For j=2,...,6 set
D_j(P)=sum_{(q,r) in P} [(13q+r)^(-j)-r^(-j)]/13 mod 13^(j-1).
The numerator uses its modular representative modulo 13^j and is divisible by 13. Each profile P is uniquely enumerated as a nondecreasing multiset of the 108 types (q,r), 1<=q<=9, with sum q=9. An independent coefficient DP for product_(q,r)(1-x^q)^(-1) gives the same 1,669,720 count. The D map is verified injective on this entire positive-profile roster. For d=0, equality of D forces P_A=P_B, and equal n then forces the full multisets identical, which excludes a cancellation-normalized nonempty pair at Q=9.

For d!=0 all six congruences are equivalent to the already tested mod-13 code constraint plus
D_j(P_B)=D_j(P_A)+K_j(d) mod 13^(j-1),
K_j(d)= [sum_r d_r r^(-j) mod 13^j]/13.
This retains the complete five higher-digit residual lanes. The first signature is already enforced by the code constraint. The positive multiset and total counts determine all q=0 multiplicities; no composite or valuation identity is discarded.

## Safe support pruning and exact key join

For d fixed, total counts must have the form n_A=d^+ + c, n_B=d^- + c with c_r>=0 integers. Both residual caps imply sum w_r c_r <= C=810-max(Pcost,Ncost). If positive-q profile P_A contains some residue r with d_r<=0, then c_r>=1. Consequently the sum of w_r over its support outside the positive sign mask cannot exceed C. The analogous statement holds for B and the negative sign mask. Group the complete profile roster by its support mask; choose the orientation with fewer profiles satisfying this necessary mask bound (if swapping, negate d and recompute K). Enumerate every retained source profile; the target profile roster remains unrestricted. A found match would require checking actual per-residue positive-q multiplicities with c_r=max(0,ell_A-d^+,ell_B-d^-); that check is implemented. This is only a necessary pruning, not an assumed support quotient. With zero exact signature hits, no further constraint or lower-prime completion is needed for this split.

For each source profile, add K to each of the five D lanes, reducing exactly. The preliminary 2^25-bit filter stores the deterministic hashed pair of the last two digits of every profile; a clear bit proves absence, whereas a set bit is never accepted as equality. For exact membership the five lanes a0..a4 (radices 13,169,2197,28561,371293) are encoded injectively by two integers:
lo=a2*371293+a4, hi=a3*2197+a1*13+a0.
Both fit unsigned 32 bits. The open-addressed table compares both full integers on every candidate; hash collisions cause probing, not equality or omission. There is always an empty slot since table capacity is 2^22>N. All modular products in signature construction are below (13^6)^2<2^53; the signed d dot products and counts also fit exact JS safe integers. Bit operations only address the table/filter or encode bounded masks. Every positive-profile count per residue is <=9, so the optional 4-bit multiplicity fields are exact. Exact-key injectivity check returned zero duplicates. Therefore the finite exclusion does not depend on probabilistic hash assumptions or floating approximations.

## Actual execution and exact output

Executed verifier: bf27880723336fe569a7f798b042eff7297a0056:research_notes/portable_direct/T6_P13_Q18_EQUAL_FULL_LIFT_JOIN_20261202_b96ab499.js, blob 1b6b1a1d1ce2acd6bb0a616452e13338b886b99d. The file contains the executed JS function and full output. It was committed and read back byte-identically. No separate post-publication full rerun is claimed (the original executed function is the saved one). V8 wall time measured by Date.now for the actual solver: 187769 ms.

| mod-13 support size | signed nonzero lifts | exact-join source probes | full-key matches |
|---:|---:|---:|---:|
|0|54|11597105|0|
|7|2363|207036451|0|
|8|1914|115327862|0|
|9|2366|138928792|0|
|10|1290|64414008|0|
|11|308|18060812|0|
|12|16|959735|0|
|total|8311|556324765|0|

4,826,809 codeword parameter tuples; 9,185 canonical nonzero codewords within combined absolute-cost cap, 2,876 with feasible integer lifts; 1,669,720 positive profiles, duplicate D keys 0; preliminary bit filter passes 26,976,879 probes (these are not collisions); full-key matches 0, budget hits 0. The remaining d=0 case is excluded by profile injectivity and identical total counts. Thus all distinct equal-split Q18 pairs are excluded in the necessary model. Counts are probes across lifts, not distinct full side rosters.

## Next exact frontier

Q18(9,9) need not be replayed except for independent review. The unequal splits and other remaining p13 order layers must be reconciled against their latest exact certificates. A useful extension is the same signed-lift join for asymmetric Q_A,Q_B with separate caps B_A=2331-169Q_A, B_B=2331-169Q_B, orientation chosen using support bounds and distinct positive-profile rosters. When a local match survives, retain full signed multiplicities and seek lower-prime completion. No conclusion about global T6=2332, all Q18 splits or formal task acceptance.

