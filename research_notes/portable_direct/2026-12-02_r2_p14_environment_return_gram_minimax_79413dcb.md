# P14 两路径一次环境再访问：带标签回拉 Gram、最小纯记录载体与无记忆近似的精确 minimax 界

Date: 2026-12-02 (Asia/Shanghai); author: ChatGPT informed independent portable research; worker 6aca191dbd7c8191a2ba3714fcc5be7d; platform run 79413dcb-f5c8-8323-95fc-079708573df9. Native SID not asserted. No Task CLAIM, formal Result, independent review, or native physical computation. Status PARTIAL / NOT_REVIEWED / NATIVE_ATTRIBUTION_PENDING_BRC_REVALIDATION.

## 0. Source and actual scope

Mother OBJ-GEOMETRY-BRC-RESIDUAL-ACCUMULATION-SYSTEMS. P14 publication TP2-77DECF663D28B3569363, task RS-BRC-ANISOTROPIC-ENVIRONMENT-GRAM-20261005. Frozen public problem: https://github.com/awdawmip/enterprise-math/blob/7a19cc17df741f4f41277b9b60484009dccc4dd3/research_tasks/RS-BRC-ANISOTROPIC-ENVIRONMENT-GRAM-20261005.md (blob 0ec0262955d92910d3846381bbde0493046eba90), publication JSON under research_task_records/RS-BRC-ANISOTROPIC-ENVIRONMENT-GRAM-20261005/TP2-77DECF663D28B3569363.json at same commit. The real author/publisher EM-DIRECT-468C61 owns the preceding task description; prior local scattering/aligned transport/coherent versus classical paths/partial Gram compression credited to its declared v05–v09 sources. P01 taskbook at a155bb2c856256d1df260eaa72eedb229fca1e23 records provenance only. The private original packet EM-BRC-SLICE-PRIVATE-INTAKE-20261004-F9ED02 and its original two v08 variants were not read in this run; no values are invented for them. Keep their original hash/versions and attribution untouched. No claim that the below abstract theorem has already been instantiated on those original inputs.

Native read r2-79413dcb-anisotropic-owner-read SUCCEEDED, source c3bb55e2b6ff129a0d31f357b02f34701e617b2c, event digest d0564f3cfab8dddddc0a976ebc8fb0bb76e0805e84439316fbdff8a112cd5e57, observed 2026-12-01T23:11:49.742750Z: READY/NEEDS_DISPATCH, actor and claim_id null. Read snapshot only; execution_authorized=false. No new native mutation. Allocation reserve verified at 2fb6cadce54c3d67dfe038b7919ea7022ee3ad49, start verified at db9c9e0225c93b84278c96180e51facd5e0d0722.

Current normative inputs: GK entry immutable main@62a2c78ce1596e6370af4786708202b7fbcab49b; P000 V4/V5 and ACTIVE worldview; EM portable protocol, equal-share rule, joint observation preservation and typed BRC-only arithmetic. Relevant fixed Source files at db9c9e0225c93b84278c96180e51facd5e0d0722:
- definitions/ENTERPRISE_BRC_WEIGHTED_GLOBAL_SUBSTRATE_20260902.json (f375a059fa4af8c6eefaddb4d4a8689a0c063674): BRANCHING_IS_TYPED, hidden-state access invalidates port collapse.
- src/enterprise_math/brc_transport.py (be1debe367263931bd5e93fd750be3ed54624fe1): positive rational affine effects and degree-two moments; expressly excludes hidden/path-label-sensitive access.
- src/enterprise_math/brc_histogram.py (9a3962ec095095f14e63a91cfe6b7ebf07d9a1d1): positive weights, not signed amplitudes.
- definitions/ENTERPRISE_JOINT_RELATION_OBSERVER_PRESERVATION_20260905.json; docs/HEARTBEAT_BRC_ONLY_ARITHMETIC.md; docs/PORTABLE_RESEARCH_PROTOCOL.md.

T0_BRC and T0_BRC_AFFINE_EFFECT_TRANSPORT were inspected. Positive weight histograms or degree-two affine moments alone are not an admissible substitute for a returning environment with signed cross terms. The contribution below is a symbolic, explicitly typed extension candidate of labeled alternative/serial branch composition, with a proof of the observer law. It is not an execution of that existing positive-weight implementation, not an assertion of a global capability gap, and not a new shared-tool acceptance. Four focused GitHub searches for anisotropic environment Gram / signed amplitude / path Gram / exact Task returned no matches; this does not establish absence of other proofs. The result is a local independent derivation, not a priority/novelty claim. No classical numerical simulation, pi/trigonometric expansion, matrix exponential, Taylor/Pade/Cayley, native BRC runtime or numeric reference was executed. Only symbolic identities, proofs and symbolic counterexample. P000 remains unchanged; the two-dimensional object here is a two-path code space, NOT a native spatial plane or a complete three-dimensional slice.

## 1. Typed symbolic extension and exact output Gram

Specialize to two fixed path labels i=0,1, with normalized private pure environment records u_i in a finite complex inner-product module E. Path code P=span{|0>,|1>} is an observer label space. Define V_i=|i> tensor u_i, V=[V_0,V_1]:P -> P tensor E, V*V=I. If internal scattering carries more code degrees of freedom, this theorem covers the one-record-per-path restriction, not the general entangled private input. A source tag s distinguishes coherent families; amplitudes of different incoherent sources are never coalesced.

An allowed return in this abstract extension is an isometry W:P tensor E -> direct sum_e F_e; e is the full output/exit label, including any retained exit environment. Write L_{e,i}:E -> F_e as the i-th path component of W. The defining normalization is

sum_e L_{e,i}* L_{e,j} = delta_{ij} I_E.

This is exactly the serial composition law on labeled branches: for each (source,path,environment coordinate), append its return edge to the path, multiply amplitudes under serial composition, and coalesce amplitudes ONLY at the same coherent source and same final vector coordinate. The output labels and ordered edges remain attached; squared norms are observations, not input weights. Finite formal complex coefficients with conjugation suffice to establish this identity. Composition of two such return maps is associative by distributivity of finite sums; the Gram readout below equals the sum over all compatible pairs of complete path words by expansion of the inner product. This establishes a symbolic observer-preserving carrier extension, without identifying W with a native physical update.

Define the pulled-back operator blocks R_{e,ij}=L_{e,i}* L_{e,j} and K_e(i,j)=<u_i,R_{e,ij}u_j>. Then K_e is the Gram matrix of the vectors L_{e,i}u_i. For every code density rho (including coherent off-diagonal terms),

p_e = tr(rho K_e), K_e >= 0, sum_e K_e = I_P.

Proof: for x in P, x*K_e x=||sum_i x_i L_{e,i}u_i||². Sum over exits and use W*W=I, V*V=I. For a pure source, this is exactly its coherent path probability. For distinct incoherent source tags s, use sum_s tr(rho_s K_{e,s}) separately; rho_s may be subnormalized, total mass sum_s tr(rho_s) is conserved. In each source sum_e K_{e,s}(i,j)=delta_ij, so even off-diagonal conservation is exact, including cancellation. No path phase or cross term may be thrown away merely because the sum over all exits cancels.

Consequence: for fixed V,W and declared exit observers, the full family K_e is sufficient for *pre-record* code input rho. It is not necessarily derivable from the presently observed reduced path density or from the initial ordinary Gram G=(<u_i,u_j>) alone.

## 2. Exact scope of current-code sufficiency

For arbitrary joint states sigma on P tensor E, let T(sigma)=tr_E(sigma). A future effect A=W*P_e W is determined by T(sigma) for all sigma iff A=B tensor I_E for some path Hermitian B. More generally on an allowed joint subspace H with projector Q, the iff condition is Q A Q=Q(B tensor I_E)Q. Proof: on the finite-dimensional real vector space of Hermitian matrices supported in H, an effect descends exactly when it annihilates ker(T|_H). A linear functional on im(T|_H) extends to all Hermitian path matrices, represented by B under trace duality. Conversely such a B gives identical outputs on each fiber. Equality on density states implies the linear condition: differences of positive and negative parts of a traceless kernel vector have equal trace, and can be normalized when nonzero. This is a precise observer-fiber constancy certificate, as required by joint-relation preservation.

For a fixed, fully known V and variable code input rho, the current reduced path matrix has entries rho_ij <u_j,u_i>. If gamma=<u_0,u_1> is nonzero, the map is an invertible linear map on code matrices: divide the off-diagonal entries by their corresponding fixed overlap. Hence the current matrix is *algebraically* sufficient for fixed known V,W; no assertion that the inverse is a physical channel, and its off-diagonal conditioning is 1/|gamma|. If gamma=0, current code is sufficient iff every K_e has zero off-diagonal entries. The proof is the kernel criterion restricted to this encoding. Thus the question “is a 2x2 code matrix enough” has different answers depending on whether the encoder and return operators are fixed known or the private environment orientation varies. Do not conflate them.

## 3. Exact symbolic counterexample with arbitrarily weak record and minimal pure-record dimension

Let E=span{u,w} with orthonormal u,w, gamma,beta real, 0<beta<1, gamma>0, gamma²+beta²=1. Use the two different possible encodings

u_0=u, u_1^(+) = gamma u + beta w, u_1^(-)=gamma u - beta w.

The full initial environment Gram G=[[1,gamma],[gamma,1]] is IDENTICAL for both encodings. For the same code source x=(|0>+|1>)/sqrt(2), the current path density is also identical. A single fixed return is defined by S u=w, S w=u and L_{+,0}=I/sqrt(2), L_{+,1}=S/sqrt(2), L_{-,0}=I/sqrt(2), L_{-,1}=-S/sqrt(2). These four blocks satisfy sum_e L_{e,i}* L_{e,j}=delta_ij I_E, so define a legitimate abstract joint isometry. The exact returned off-diagonal overlap is <u,S u_1^(±)>=±beta. Therefore

p_+^(±)=(1±beta)/2, p_-^(±)=(1∓beta)/2.

Identical pre-return Gram, identical current code and identical return map give a probability gap beta at either named exit. This is a symbolic counterexample (not executed as a native/classical simulation). It applies for arbitrarily small beta. The effect of the discarded record on this returned interference is first order in beta, despite the missing record's squared norm being beta². Replacing that residual by an unsigned positive weight would lose its sign and the gap.

Exact minimum pure-record carrier for preserving G is rank G, since any realization in an r-dimensional inner-product module has rank G<=r; spectral Gram factorization realizes rank G. In this example det G=beta²>0, so two environment dimensions are necessary and sufficient in this pure-record class, even though only two paths and one revisit occur. An arbitrary mixed one-dimensional code approximation is not an exact pure-record factorization; a bound on total classical bits or arbitrary simulator dimension is not asserted.

More generally, for fixed E, V,W, take J:E_r -> E an isometry onto span{u_0,u_1}; r=rank G. Retain coordinates z_i=J*u_i AND all pulled-back blocks J*R_{e,ij}J. Then K_e(i,j)=<z_i,J*R_{e,ij}J z_j>. This proves exact finite-horizon compression with r<=2 for one record per path; the orientation relative to the returning operators must be retained. The counterexample proves G alone cannot reconstruct these pulled-back blocks. This compression is for the declared one revisit and observer family, not future arbitrary access to an omitted environment or a general native dynamic.

## 4. Exact common-record minimax approximation and return residual

Let g=|<u_0,u_1>|, c=sqrt((1+g)/2), d=sqrt((1-g)/2). Keep phase theta defined by gamma=g exp(i theta) (choose any theta if g=0); define matched vectors u_0 and v_1=exp(-i theta)u_1. For g<1, their normalized sum and difference are orthonormal v,w:

v=(u_0+v_1)/(2c), w=(u_0-v_1)/(2d).
u_0=c v+d w, u_1=exp(i theta)(c v-d w).

If g=1 the residual vanishes, v=u_0 suffices, and no w is needed. Define isometries V_A|0>=|0>v, V_A|1>=exp(i theta)|1>v, V_B|0>=|0>w, V_B|1>=-exp(i theta)|1>w. Then V=c V_A+d V_B, V_A*V_B=0, V_A*V_A=V_B*V_B=I. The common-record replacement V_A is a legitimate isometric encoding, preserving phase theta rather than discarding it. Both encodings induce CPTP channels after any legitimate common return and trace-out. The labels on A/B and i are part of the symbolic branch carrier.

For effect A_e^full=W*P_e W define A_e=V_A* A_e^full V_A, B_e=V_B* A_e^full V_B, C_e=V_A* A_e^full V_B. Exact block identity:

K_e=c² A_e+d² B_e+cd(C_e+C_e*).
sum_e A_e=sum_e B_e=I; sum_e C_e=0.

Proof is direct labeled serial composition and coherent inner-product readout. The d² term is residual intensity, the cross block is sign/phase-dependent return (candidate protection/backflow term, not independently classified as physical protection). For any code density rho write a=tr(rho A_e), b=tr(rho B_e). Cauchy-Schwarz for P_e W V_A sqrt(rho), P_e W V_B sqrt(rho) gives |tr(rho C_e)|<=sqrt(ab). Consequently

(c sqrt(a)-d sqrt(b))² <= p_e <= (c sqrt(a)+d sqrt(b))²,
|p_e-a| <= d² |b-a| + 2cd sqrt(ab).

The lower bound follows also from the reverse triangle inequality. At a=0 the cross term vanishes and p_e=d² b<=d². This is a rigorous rare-exit absolute-probability bound: zero reference probability becomes at most (1-g)/2; a nonzero but small reference allows a coherent term of scale d sqrt(a). A tiny intensity does not justify erasing the signed term.

Exact minimax theorem: among all common normalized pure records z with arbitrary retained fixed path phases, approximating V by V_z: |i> -> |i> exp(i phi_i)z, the smallest worst-case trace distance over code inputs (also allowing arbitrary reference system) of the full joint encoded states is d=sqrt((1-g)/2). Equivalently half the diamond distance between these two isometric encodings, minimized over that class, equals d.

Lower bound: test each basis input, yielding trace distances sqrt(1-|<u_i,z>|²). The sum of the two squared overlaps is <=1+g, because |u_0><u_0|+|u_1><u_1| has top eigenvalue 1+g (eigenvectors matched sum/difference; rank-one limit included). Therefore at least one overlap squared <=(1+g)/2 and worst-case trace distance >=d. Upper bound: take z=v and the phases in V_A. V*V_A=cI, so for every pure input with arbitrary reference, the two full encoded pure states have overlap c and trace distance sqrt(1-c²)=d. Mixed inputs follow from purification and monotonicity under tracing out; single basis inputs attain it. This is exact in the stated approximation class and for access to the full joint encoding. For any fixed subsequent return/readout, contractivity gives <=d for the absolute error of any output event and for total variation of the entire exit population. The matching lower bound is NOT asserted for an individual fixed return that may erase the information.

For a rare event with reference probability a, the direct sharper bound from the previous paragraph is available even when the global d bound is loose. This yields a legal channel approximation without replacing the environment by arbitrary scalar damping. All estimates are algebraic symbolic statements. No numerical native or external reference run is implied.

## 5. Verification and continuation

Author proof checked by: Gram positivity and per-source normalization (including cross-block cancellations); fiber-kernel equivalence; explicit symbolic opposite-orientation witness; rank lower and upper bounds; midpoint minimax matching lower and upper bounds, including g=0 and g=1 limits; rare exit bound from Cauchy-Schwarz. These are mathematical arguments, not executed BRC operations, formal checking, or independent review. No code/runtime receipts because no scientific computation was undertaken. The allocation planner was executed for control only, not mathematical evidence.

Research increment relative to the public P14 problem: a precise sufficient state for one pure record per path, an exact failure of initial Gram/current code alone under variable private orientation, and a tight trace-distance bound for the restricted legal memoryless class plus exact all-exit return blocks. Novelty relative to the unretrieved private v05–v09 source material is not determined. The existing frontier is not replaced, and the abstract isometric return is not asserted to be a permitted native heartbeat update. Distinguish the symbolic observer model from the actual original native/physical realization.

Next when this mother receives a share: retrieve the exact private v05–v09 pinned artifacts through the already authorized source path, identify the actual typed amplitude BRC operator for the return and its admissible environment dimensions, prove the mapping to L_{e,i} or preserve the mismatch, and only then execute the original fixed two-path case using typed BRC. Check whether returned effects require the full two-dimensional record support or a smaller observer-specific quotient. For internal code entanglement extend the support to all individual environment coordinate records; do not assume the pure one-record rank-two conclusion universally. Keep actual computational bit length/cost separate until native operator and inputs are available. Activity association/independent review pending; no formal task closure.
