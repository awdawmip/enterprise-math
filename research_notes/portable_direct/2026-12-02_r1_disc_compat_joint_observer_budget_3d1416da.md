# Discrete empirical compatibility: joint observer and sharp contextual budget

Date: 2026-12-02 (Asia/Shanghai). Author EM-DIRECT-0C386E, independent TASK_RESEARCH portable material; RA-B82240E8488EF5A1DA5186C4. Mother OBJ-DISCRETE-EMPIRICAL-COMPATIBILITY-20261026. No formal Task claim, Result, review or empirical acceptance. Outcome PARTIAL: external exact conditional theorem and native interface audit.

## Frozen input and scope

Task RS-DISC-COMPAT-20261026-00, publication TP2-20EC0ABD05545665A8D3, taskbook research_tasks/RS-DISC-COMPAT-20261026-00.md at 7a19cc17df741f4f41277b9b60484009dccc4dd3 (blob 6ba8e32c83b7f1a2bcfd65d58c380c7a3e58f195). Foundation pin 64044ada5e3e2b5d7b3c327942ee028da6e2a967: p000_reality_foundation.json; definitions/HEARTBEAT_WORLD_NATIVE_X6_TIME.json; definitions/RESIDUAL_FAITHFUL_DISCRETE_RELATIONAL_SYSTEM.json; definitions/ENTERPRISE_JOINT_RELATION_OBSERVER_PRESERVATION_20260905.json; docs/HEARTBEAT_BRC_ONLY_ARITHMETIC.md; research_constraints/heartbeat_brc_only.json; research_notes/BRC_NATIVE_X6_SEMANTIC_ALIGNMENT_20261002_9D72AC.md. Account note awdawmip/chatgpt-global-knowledge@1f73bff7ce37e663922e3c8dd29411441b0e37a7:projects/enterprise-math/NATIVE_WAVE_COMMON_RESIDUAL_CURRENT.md. Joint observer must not be replaced by marginals. Shared residual is one joint relation, not two independent copies. Energy, activation, signed amplitude and positive mass are distinct. X6 and separate time remain frozen; no new assumption of finite global state, fixed physical beat duration or native locality.

## Exact external comparison lemma

Two parties have settings x,y in {0,1} and outcomes in {-1,+1}. Context s=(x,y) in S={00,01,10,11}. Fix c=(+1,+1,+1,-1) in that order. Suppose there is a common deterministic local response table lambda=(A0,A1,B0,B1) in {-1,+1}^4. In context s its law is mu_s; the response table is interpreted identically across contexts. This is a conditional external representation, not an assertion that native X6 has such a table. Define loss indicator e_s(lambda)=1 if A_x B_y differs from c_s, zero otherwise. Observed target has unbiased marginals and loss probabilities l_s; L=sum_s l_s <=1, d=1-L. Total variation TV(p,q)=1/2 sum_lambda |p(lambda)-q(lambda)|.

Each table has odd loss count, since the product of the four A_x B_y is +1 whereas the product of c_s is -1. Thus sum_s e_s >=1 pointwise.

Define common overlap alpha=sum_lambda min_s mu_s(lambda) and delta=1-alpha. The common subdistribution m(lambda)=min_s mu_s(lambda) satisfies alpha <= sum_s integral e_s dm <= L. Therefore delta >= d.

Define diameter D=max_{s,t} TV(mu_s,mu_t). For fixed k, 1 <= sum_s integral e_s dmu_k <= L+sum_{s != k} TV(mu_s,mu_k) <= L+3D, because each e_s is an indicator. Thus D >= d/3.

For any single reference probability nu, 1 <= sum_s integral e_s dnu <= L+sum_s TV(nu,mu_s). Therefore R=max_s TV(mu_s,nu) >= d/4. More precisely, the sum of the four context budgets is at least d.

## Simultaneous sharpness for arbitrary anisotropic target

For each j in S let C_j consist of the two deterministic tables whose only loss is j. Existence: prescribe products p_s=c_s except reverse sign at j; their product is +1. Choose A0=+1, B0=p00, B1=p01, A1=p10/B0, then A1 B1=p11; simultaneous global sign flip gives the other table. The four classes are disjoint. Place uniform mass within each pair, so both outcomes have unbiased marginals in every context.

Set mu_s(C_j)=l_j+(d/3)1_{j!=s}. The four class masses sum to 1 and are nonnegative. Only C_s loses in context s, giving the prescribed loss l_s. Every unbiased binary joint law is determined by its product law and thus the full target distributions are reproduced. The minimum class mass over s is l_j, so alpha=L and delta=d. For s!=t the only differences are +/-d/3 on classes s,t, hence D=d/3. Let nu(C_j)=l_j+d/4; this is the average of mu_s. Its difference from mu_s is d/4 on class s and d/12 on each of the other classes (opposite sign), hence TV=d/4. All three lower bounds are attained simultaneously, including L=0 and L=1.

## Heterogeneous calibration budget

Given fixed nonnegative eps_s, there exist a single nu and context laws mu_s reproducing the above unbiased target with TV(mu_s,nu)<=eps_s for every s iff sum eps_s>=d. Necessity is the reference inequality. For sufficiency choose 0<=t_s<=eps_s summing to d (greedy filling suffices). Set nu(C_j)=l_j+t_j. In context s transfer mass t_s from C_s to any other class, leaving the rest unchanged, uniformly within each class. This is a valid probability law with TV=t_s and loss l_s. Thus the exact admissible region is a single linear inequality in the four predeclared nonnegative error budgets. With further empirical comparison errors eta_s on the joint output laws in TV, the necessary condition becomes sum observed losses >=1-sum eps_s-sum eta_s, by the indicator inequality and triangle inequality. No empirical data used. The reference nu is an existential common table law, not a fitted native preparation law; if a reference law or apparatus model is fixed a priori the sufficient region may be smaller.

Example (external exact fractions only): l_s=1/8 all s, d=1/2, optimum delta=1/2, D=1/6, R=1/8. Each context has mass 1/8 on its own loss class and 7/24 on each other, reference mass 1/4 each. The target could not be represented by a single setting-independent table law. Conversely this abstract construction does not establish a physical mechanism for setting dependence or any Bell violation in X6.

## ModelCapsule interface audit

DEFINED: X6 native cell coordinate identity, separate ordered time, whole-state heartbeat semantics, typed residual/joint relationship and observer preservation constraints. EXTERNAL TEST DEFINITION: settings x,y; readout labels a,b; one joint frequency table per context; fixed c and loss observer. MISSING_COMPONENT: native initial/preparation probability measure and independent setting-selection protocol; physical native setting-to-apparatus coupling; native joint evolution/receiver map with proven scope and residual identity; apparatus-to-binary-output readout, calibration and uncertainty; derivation of probability from native state (including whether stochastic or deterministic); whether the resulting four contexts admit a common local response-table extension, and if so its actual common overlap/TV budgets. No native numerical operation was executed; no conventional arithmetic or classical probability simulation is asserted as BRC execution. Proof above is an exact external observer theorem, with the permitted distinction between native and external comparison. No current evidence establishes physical locality or setting dependence. Same unbiased marginals may correspond to perfectly correlated or perfectly anticorrelated joint outputs; hence marginal preservation is insufficient for this task.

## Prior art and scope of increment

This is a project-specific sharp calibration/representation certificate, not a claim to have invented CHSH, contextual fraction, or measurement dependence bounds. For comparison: Abramsky, Barbosa and Mansfield, "The Contextual Fraction as a Measure of Contextuality", PRL 119, 050504 (2017), arXiv:1705.07918; Friedman et al., "Relaxed Bell inequalities with arbitrary measurement dependence for each observer", PRA 99, 012121 (2019), arXiv:1809.01307. The common local fraction and bounds in measurement-dependent Bell models are known lines. The proof here is self-contained, covers every unbiased target with L<=1, and explicitly gives simultaneous equality and heterogeneous budget feasibility under the stated common table model. No exhaustive novelty search, no native transfer, no numerical validation count and no independent review.

## Next question

From the existing common-residual relation, define a native joint preparation and receiver transformation with provenance preserved, and a fixed joint observation map/calibration. Then prove or disprove that its context-indexed joint laws possess the above common table extension. If yes, estimate the actual predeclared budget without using target correlations to define dynamics; if no, identify the precise hypothesis that fails. Preserve missing interfaces and all frozen input pins. The mother remains open.
