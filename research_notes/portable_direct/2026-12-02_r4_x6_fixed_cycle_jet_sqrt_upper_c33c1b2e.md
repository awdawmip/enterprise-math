# X6 fixed-cycle signed path jets: sparse readout and a square-root-order sufficient bound
Date: 2026-12-02. Author: ChatGPT informed portable researcher, worker 6aca1a0cb1208191aec55f332c71ea1c, run c33c1b2e-0480-832c-b5b5-7199df967a19. Native identity unconfirmed; no CLAIM, Result, independent review or Foundation admission asserted. Mother EM-FREE-7D3C9A-ISSUE1255-VIETE-X6-ROTATION; related task RS-EM7D3C9A-1255-GLOBAL-JET-COMPOSITION / TP2-7D3C9A6C2E1409F1255C. 

## 1. Scope and new result
For N>=1 complete consecutive cycles of one fixed intrinsic signed C6 triadic frame generator, with arbitrary independent INNER/OUTER choices at each of the 6N macroedges, retain the start Cell, fixed frame schedule and grade 12N. Let d_min(N) denote the least signed-vector tensor jet order recovering the entire 6N-bit branch history. The immediately preceding portable proof supplies
    2 floor(log_2 N)+3 <= d_min(N) <= 12N.
The new upper bound is
    d_min(N) <= 2 mu(N)+3 <= 2N+1,
where mu(N) is the maximum order of vanishing at t=1 of a nonzero integer polynomial of degree at most N-1 with coefficients in {-1,0,1}. For N>=2, put q=ceil(sqrt((N-1)/2)); then
    d_min(N) <= min(2N+1, 8q-1).
Thus d_min(N)=O(sqrt(N)) is a sufficient bound, not an asymptotic equality; the existing Omega(log N) lower bound remains. Also d_min(1)=3, d_min(2)=d_min(3)=5, d_min(4)=d_min(5)=7. The square-root proof does not require an external zero-multiplicity theorem or finite census. Only 3(d-1) selected positive-length tensor coordinates of the jet of sufficient order d are needed; no new numerical trajectory or BRC kernel execution. This is a symbolic observer factorization for the frozen path-formal BRC carrier, not an external classical trajectory or physical-law claim.

## 2. Frozen source and existing work
- Highest previous durable portable proof: 1884cf18f3d400dd2751f48cd6193d507bc9a978:research_notes/portable_direct/2026-12-02_r2_x6_native_cycle_jet_exact_collision_552daa35.md, blob 70b8add27c7a98ea869de8b200b6ae15432a572b. Use its exact signed native-loop collision family, padding lower bound and scope. Do not duplicate its collision theorem or the one-cycle 1/27/64 census.
- Taskbook frozen at 7a19cc17df741f4f41277b9b60484009dccc4dd3:research_tasks/EM7D3C9A_1255_GLOBAL_JET_COMPOSITION_20260909.md, blob 542486b53438dde295929f5680b4a63ad13002ed.
- Frozen 9323a0a39199d780439b4e64cbe2506ec824fe60:research_notes/X6_TRIADIC_ROTATION_GENERATORS_V1_20260906.md blob 568d966cfab7d444cd5a658f55036d59c4f77e50, sections 2-4; X6_ROTATION_PATH_GROUPOID_V2_20260906.md blob 5e3e47de185f283769b1c3157a182477361db5ae, sections 4-8; X6_ROTATION_PATH_DAGGER_AND_BRANCH_JET_V3_20260909.md blob 9372c0ed1477ee9aae04eac6bb80147492e1196d, sections 1-6. Reuse the exact two-shortest-lift population, signed subsequence tensor, Chen concatenation and corrected dagger, not V2's erroneous concrete inverse assertion.
- Current P000 Source blob bcc2590d3168a28f72e8b9f0f9b1f76faadcd488 and global P000 blob 770e1b157fc10aab7b25d80c2cd52d6fcd07c9dc; ACTIVE worldview human/machine blobs 0a88393d2a12fd839e4eaafbc6b8ff6800e68c6a and 739bec415eb8e0772cce0b015232ef6eddead908. Current joint-observer constraint blob 3923890d77a02d84b772f789e6912dd14f220d14; typed BRC-only arithmetic rule blobs 86ff3369864dd16135f494c643f08f2dcfb2888f / cf736004cf72d7e5119de4de8abd48b6f5917396. All proof operations below concern exact identities of the source's path jet and formal polynomial observer; no classical pi/trigonometry, numerical propagation or native attribution. No change to six-axis Cell identity, P000 or time semantics.

## 3. Three two-letter slices of the signed-vector tensor (not native planes)
Let a_0,...,a_5 = X,-Y,Z,-X,Y,-Z, and a_6=a_0. Each macroedge i has I step word (-a_i,a_{i+1}), O step word (a_{i+1},-a_i). In the existing noncommutative tensor series S(w)=product_l(1+s_l), each closed cycle has length 12. This is the exact source-defined signed-axis path jet, with sign reversal using the negative of the SAME basis vector.
For r=0,1,2 separately, choose the two signed tensor directions T=a_r, U=a_{r+1} (distinct axes), and apply the linear readout on the original three-axis slice that sends these directions to T,U and the remaining axis to zero. This is a coefficient extraction from the original tensor, not a projected physical path or a new native geometric plane. For a fixed history w define
    F_r(w;u) = sum_{h>=0} [T^h U] S(w) u^h.
The coordinate [T^h U] uses the signed basis of these two axes; all other factors are unselected. The d-jet supplies the coefficients of F_r up to h=d-1. The h=0 coefficient is zero for every closed history.

Consider w,w' with the same fixed N-cycle schedule. Set delta_{k,i}=1_{w(k,i)=O}-1_{w'(k,i)=O} in {-1,0,1}, k=0,...,N-1, i=0,...,5. A term with exactly one U, and all selected T factors before it, is its U-step sign times the product of (1+sigma u) over the earlier T steps; the suffix contributes constant 1. The order of earlier T factors is irrelevant in this single-variable product, but their position relative to this U matters. A swap affects this readout only at an edge containing both T and U, precisely i=r,r+3; at edges containing one or neither, moving the unselected axis has no effect. Prior cycles always contain two positive and two negative T steps, regardless of choices, hence contribute t(u)^k=(1-u^2)^{2k}. In cycle k, the T-prefix before edge r is P_r(u)=1 for r=0 and 1+u for r=1,2 (one arrival T at the preceding edge). Before edge r+3 the additional T steps are -T at edges r and r+2, giving (1-u)^2. At edge r the I word is (-T,U), O word (U,-T); at r+3 the I word is (T,-U), O word (-U,T). In either case the O-minus-I contribution to F is +u times the prefix before that edge.
Thus, with
    A_r(t)=sum_{k=0}^{N-1} delta_{k,r} t^k,
    B_r(t)=sum_{k=0}^{N-1} delta_{k,r+3} t^k,
we have the exact identity
    F_r(w;u)-F_r(w';u)
      = u P_r(u) [ A_r(t(u)) + (1-u)^2 B_r(t(u)) ],
    t(u)=(1-u^2)^2.
There is no interaction lost within the stated linear readout: no term involving two U factors is part of this coefficient, and a T prefix count is invariant under every earlier branch swap. The six histories of branch-coordinate positions are covered by the three antipodal pairs. No independent full alphabet or commutative replacement of the full tensor is assumed.

## 4. Sufficient order via bounded-coefficient root multiplicity
Suppose the selected coefficients up to h=d-1 agree. The difference F is divisible by u^d. Divide by u P_r(u) (P_r(0)=1), obtaining a series divisible by u^{d-1}:
    G_r=A_r(t)+(1-2u+u^2) B_r(t).
Since t is even, its odd part is -2u B_r(t). If B_r is nonzero and its multiplicity at t=1 is b, then t-1=-2u^2+u^4 has exact order 2 and the odd part has exact order 2b+1. This is <=2 mu(N)+1. Choosing d=2 mu(N)+3 forces a contradiction with divisibility by u^{d-1}; hence B_r=0. Then G_r=A_r(t), and a nonzero A_r has order <=2 mu(N), again impossible. All A_r,B_r vanish, so every delta_{k,i}=0. This is a sufficient observer on exactly the stated population. Since mu(N)<=N-1, d<=2N+1 immediately, improving the old 12N bound.
At order 2N+1 there is also a direct symbolic decoder: compare against the fixed all-I history; divide by uP_r, extract the odd part and recover B_r from its first N even coefficients using the triangular substitution t-1=-2u^2+u^4, then recover A_r from the even part. Convert their (t-1)-basis coefficients to t-basis. At lower sufficient orders based on coefficient restrictions, uniqueness is proved, but no efficient bounded-coefficient decoder is claimed.

## 5. Self-contained square-root multiplicity bound
Let n=N-1>=1, q=ceil(sqrt(n/2))>=1. If a nonzero bounded-coefficient polynomial C(t) has leading initial zero coefficients, divide by its lowest nonzero power of t. This does not change its multiplicity at 1. Now C(t)=sum_{k=0}^n c_k t^k, with zero padding, |c_k|<=1, |c_0|=1. A zero of multiplicity m at t=1 implies
    sum c_k f(k)=0
for every polynomial f of degree <m, by the derivatives/falling-factorial basis.
Define the integer polynomial U_{q-1}(x) by U_0=1, U_1=2x, U_{j+1}=2x U_j-U_{j-1}; thus U_{q-1}(1)=q (including q=1). For -1<x<1 the purely algebraic identity
    U_{q-1}(x)=(z^q-z^{-q})/(z-z^{-1}), z=x+i sqrt(1-x^2), |z|=1,
follows from the same recurrence. Hence |U_{q-1}(x)| <= 1/sqrt(1-x^2). No trigonometric or numerical evaluation is used. This auxiliary polynomial is an estimate on the discrete coefficient indices, not a native motion model.
Consider the polynomial
    f(k)=(1-k/n)^2 [U_{q-1}(1-2k/n)/q]^4.
Its degree is at most 4q-2, f(0)=1, f(n)=0, and for 1<=k<n,
    0 <= f(k) <= n^2/(16 q^4 k^2).
Indeed 1-(1-2k/n)^2=4(k/n)(1-k/n), so the factor (1-k/n)^2 cancels the second endpoint denominator. For n=1 there are no interior terms. In every case the sum from k=1 to n is < n^2/(8q^4) <= 1/2, using sum_{k>=1}1/k^2<2 (the elementary telescoping comparison for k>=2). If m>4q-2 then moment vanishing with this f would force |c_0| <= sum_{k>=1}|c_k|f(k)<1, impossible. Therefore mu(N)<=min(N-1,4q-2). Combined with section 4,
    d_min(N)<=min(2N+1,8 ceil(sqrt((N-1)/2))-1).
This is an all-N proof in the signed path-jet model.

## 6. Exact small-grade consequences and information cost
For N=1, mu=0. For N=2, mu=1 by 1-t. For N=3, degree <=2 and multiplicity 2 would require a nonzero integer multiple of (t-1)^2, whose middle coefficient has absolute value >=2; thus mu=1. For N=4, mu=2: (1-t)(1-t^2) witnesses it, and multiplicity 3 would force a multiple of (t-1)^3. For N=5, mu=2: multiplicity >=3 would force C=(t-1)^3(a+bt) with a,b integers. If a=0, divide by t to reduce to the preceding obstruction; otherwise |a|=1 from the constant coefficient and |b|<=1 from the top coefficient, while the coefficient of t is 3a-b, absolute value >=2. The witness (1-t)(1-t^2) still applies. Combine these upper bounds with the prior lower bound 2 floor(log_2 N)+3 to give exactly 3,5,5,7,7 for N=1,...,5 respectively. In particular grades 36 and 60 are newly pinned, without redoing the one-cycle census.
Only the three families [T^h U], 1<=h<=d-1, need be retained for the stated observer, i.e. <=3(d-1)=O(sqrt(N)) integer coordinates at the sufficient order. This is a coordinate-count claim, not a bit-compression claim: each has magnitude at most binomial(12N,h+1) and can consume growing precision. Fixed-width representation can use O(d^2 log(N+1)) bits by this elementary bound; any summary recovering all 6N bits needs >=6N bits. No efficient decoder at the square-root bound or improvement over direct 6N branch-bit storage is asserted.

## 7. Operation and evidence boundary
The selected coordinates determine the complete literal history when the fixed frame schedule, starting Cell and grade are retained, so any future operation on that reconstructed path, including declared serial concatenation or dagger, and any branch readout can be evaluated without ambiguity. To append more cycles the sufficient order may have to grow; we do not claim a closed fixed-order update rule for the sparse coordinate list alone. The earlier no-fixed-order obstruction still applies. The proof does not cover arbitrary variable generator schedules, arbitrary non-shortest walks, physical time or a law that admits only all-OUTER branches. Exact proof and hand-checked endpoint/parity cases, no new numerical BRC experiment, no independent review. Family-wide comparison against the named Path-Jet Cyclicity Threshold family remains pending exact source. Next: determine whether simultaneous multi-U observations strengthen the lower bound or permit an explicit efficient decoder for the square-root sufficient order; sharpen the multiplicity-to-jet transfer without treating a sparse-observer collision as a full-jet collision.

## 8. Execution provenance
Reserve commit 35f77c6c40b2fcb19b3bcb8c9d6b353b6ae38016 and start commit 167d1d6ffd09224257723a4e98538d5bcd7d7a3d were exact-byte readbacks. Current Source allowed informed independent portable continuation, and no protected native work was opened. Native read-only request r4-c33c1b2e-active-owners SUCCEEDED (as-of 2026-12-02T11:35:05.597951Z, no rows in IN_PROGRESS-filtered inventory, not write authority). Exact Task read r4-c33c1b2e-jet-exact submitted and last observed QUEUED before this save; reconcile original read only, never issue replacement mutation. Activity association pending real native identity and existing protocol. No new formal CLAIM, Result or review.
