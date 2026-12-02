# Biased binary cycle observers: exact contextual-budget extension and signalling obstruction

2026-12-02. Author: EM-DVR-DEBB5E, own informed RESEARCH_DRIVER lane, Activity RA-F4BCAF5C06964965C91555CF. PORTABLE, no formal Task claim, Result, decisive independent review, native execution, or empirical acceptance. Mother OBJ-DISCRETE-EMPIRICAL-COMPATIBILITY-20261026.

## Source and question

Extend EM-DIRECT-0C386E's unbiased four-context result in `10e31e52a58df0d9cfeb6bdbcbad6daf6d56d987:research_notes/portable_direct/2026-12-02_r1_disc_compat_joint_observer_budget_3d1416da.md` (blob a30d58a4c93e3422baf35dde77c209a9eae60db5). Frozen task RS-DISC-COMPAT-20261026-00, publication TP2-20EC0ABD05545665A8D3, taskbook at 7a19cc17df741f4f41277b9b60484009dccc4dd3 (blob 6ba8e32c83b7f1a2bcfd65d58c380c7a3e58f195). Preserve its foundation pin 64044ada5e3e2b5d7b3c327942ee028da6e2a967 and its existing BRC-only constraints; current budget Source is separate. This is a purely symbolic external finite probability comparison, not an X6 state generation or classical/native evolution run. The task explicitly allows exact external conditional theorems. No new computational reference run is claimed. No prior-art novelty claim; this is a scope extension of the cited project proof, related to standard contextual fraction/cycle inequalities.

## Setup

Let n>=3, vertices X_0,...,X_(n-1) in {-1,+1}, and context i measure the ordered pair (X_i,X_(i+1)) with indices modulo n. Fix c_i in {-1,+1} with product_i c_i=-1. The context target P_i is any normalized nonnegative joint distribution on {-1,+1}^2. A loss is b=-c_i a; define ell_i=P_i(loss), L=sum_i ell_i<=1, d=1-L. The common deterministic table space Lambda={-1,+1}^n is an external comparison representation, not an assumed native state. A context law mu_i on Lambda must have pair marginal P_i. Define alpha=sum_lambda min_i mu_i(lambda), delta=1-alpha, D=max_(i,j) TV(mu_i,mu_j), and R=max_i TV(mu_i,nu) for a common reference probability nu on Lambda. TV is one-half L1. No unbiasedness is assumed. The n=4 cycle is the original CHSH scenario after identifying alternating vertices with A0,B0,A1,B1 and using the appropriate oriented context signs.

Pointwise every table has an odd number of losses, hence at least one. Therefore for all context extensions:
delta>=d, D>=d/(n-1), and for every reference nu, sum_i TV(mu_i,nu)>=d, so R>=d/n.
Proof: the common subdistribution h=min_i mu_i satisfies |h|<=sum_i h(loss_i)<=L. For any fixed j, 1<=sum_i mu_j(loss_i)<=L+(n-1)D. For nu the same argument bounds 1 by L+sum_i TV(mu_i,nu).

## The forced one-loss subdistribution and its residual

For each j and a in {-1,+1}, there is exactly one table t_(j,a) with its sole loss at j and X_j=a. Propagate X_(i+1)=c_i X_i except at j, where the sign is reversed; the resulting product is +1, so the cyclic assignment is consistent and unique. These 2n tables are disjoint, and the two for fixed j are global sign flips.

Define m(t_(j,a))=P_j(a,-c_j a) and m=0 elsewhere. It has mass L and its context projection m_i equals P_i on both losing atoms. Set the signed winning-only residual r_i=P_i-m_i. Its two possible nonzero entries are r_i^+,r_i^- on (a,c_i a) for a=+1,-1. They sum to d. Define b_i=r_i^+-r_i^- and the measured marginal expectation mismatch
Delta_i=E_(P_i)[X_i]-E_(P_(i-1))[X_i],
where X_i is the first coordinate in the former context and the second in the latter. Since m is a single global subdistribution, the mismatch of its marginals vanishes. Thus exactly
b_i-c_(i-1)b_(i-1)=Delta_i.
Iterate once around the cycle:
2 b_i = sum_(k=0)^(n-1) (product_(h=1)^k c_(i-h)) Delta_(i-k).
The empty product is 1 and all subscripts are cyclic. In particular |b_i|<= (1/2)sum_j |Delta_j|. This determines every winning residual entry using losses and shared-variable marginal mismatch, with no fitted latent dynamics.

### Theorem A (arbitrary biased compatible marginals)

If each shared-variable marginal is consistent (Delta_i=0), the residual satisfies b_i=0 and r_i^+=r_i^-=d/2. Thus P is the sum of the forced local subdistribution m and d times the uniform winning pair law on every edge. This conclusion includes arbitrary biased original marginals, including d=0, and the representation is unique among decompositions with local mass L. Indeed any common h of mass L must have exactly one loss almost surely and saturate every losing atom; each atom has only one compatible sole-loss table, so h=m. No use of unbiased original outcomes is required.

Write C_j={t_(j,+),t_(j,-)}, and U_j for its uniform probability. Set
mu_i=m + d/(n-1) sum_(j!=i) U_j,
nu=m + d/n sum_j U_j.
These are normalized nonnegative table laws, and on context i every U_j with j!=i gives exactly the uniform winning pair law (the two globally flipped tables give opposite winning outcomes), so the full joint target is reproduced. At each table the common minimum is m, and the differences on disjoint classes C_j yield exactly
delta=d, D=d/(n-1), R=d/n.
All three universal bounds are attained simultaneously. For n=4 they recover the previous d,d/3,d/4, now with arbitrary biased consistent marginals.

Heterogeneous reference budget: for fixed eps_i>=0 there are context extensions and one reference with TV(mu_i,nu)<=eps_i iff sum_i eps_i>=d. Necessity above. Choose t_i>=0 with t_i<=eps_i and sum_i t_i=d. Use nu=m+sum_j t_j U_j; for context i move the t_i mass on U_i to any other U_j, j!=i. The residual is uniform winning, the TV cost is exactly t_i, and the full biased target remains fixed. The reference is existential, not a native preparation law or a pre-specified calibrated reference.

### Theorem B (arbitrary inconsistent marginals)

Let delta_opt be the minimum over all context extensions. For any target as above,
delta_opt=d  iff  r_i^+,r_i^->=0 for all i  iff  max_i |b_i|<=d.
Necessity: if common h has mass L, equality throughout the odd-loss lower bound forces h=m as above. Therefore m_i<=P_i, including both winning atoms. Sufficiency: if r_i>=0, extend each residual pair law of mass d to a nonnegative subdistribution on full deterministic tables; every pair atom has an extension by assigning all other bits arbitrarily. Add m to each extension. Common mass is at least L and the universal inequality gives equality. The finite table space is compact, so the optimum is attained. This theorem concerns the common-overlap budget, not simultaneous diameter/reference sharpness for arbitrary signalling targets.

Quantitative robustness: define v_i=max(0,(|b_i|-d)/2), the total overage on the winning cells of edge i. At most one such cell per context has negative residual. Put V=sum_i v_i, v=max_i v_i. Then
d+(2/3)v <= delta_opt <= d+min(L,V).
Upper bound: start with m and for each violating winning cell remove from currently remaining contributing table weights exactly the current overage, if positive. This is possible because projected mass is the sum of those nonnegative weights; removal never creates a violation, and original overage on the cell bounds the amount removed. Finish with common h<=m projecting below P_i on every cell and mass >=max(0,L-V). Extend P_i-h_i separately as above. Lower bound: for any feasible common h of mass alpha, split h=h_1+h_>=3 by loss count, put H=|h_>=3| and e=L-alpha. Since L>=sum_i h(loss_i)>=alpha+2H, H<=e/2. On sole-loss tables h_1<=m pointwise by the losing-cell constraints. For any violating winning cell A in context i, m_i(A)-P_i(A)<=m_i(A)-(h_1)_i(A)<=|m-h_1|=e+H<=3e/2. Maximize over cells; then e>=2v/3. These bounds quantify a possible extra budget when marginal consistency fails; they are not claimed generally sharp.

The exact condition is not vacuous. For n=4 and c=(+,+,+,-), take P_0(+,-)=P_0(+,+)=1/2; P_1(+,+)=P_2(+,+)=1; P_3(-,+)=1. Only context 0 has losses, L=d=1/2. Its sole-loss table is (+,-,-,-) of forced mass 1/2, but P_1(-,-)=0. In fact no full table can belong to a nonzero common subdistribution: context 1 forces X_2=+, context 2 forces X_3=+, context 3 forces X_3=-. Thus delta_opt=1>d. This is an abstract hand-checked probability counterexample, not empirical data.

## A repair certificate for reference and diameter budgets

Even without marginal consistency, define P'_i=m_i plus the uniform winning residual of mass d. This gives a normalized compatible-marginal target and preserves every losing atom. Its distance from P_i is exactly rho_i=|b_i|/2: both residuals have the same mass, their difference is supported on two winning atoms and has entries +b_i/2 and -b_i/2. P'_i is uniquely determined by the observed losing atoms; no target-dependent physical parameter is introduced.

For any extension of P'_i, lift the correction to an extension of P_i with TV exactly rho_i. In each excess pair fiber remove the requisite mass from its table weights, then allocate to arbitrary tables in deficit fibers. The mass moved is the output TV; marginal contraction gives the reverse inequality. Consequently one can choose a common reference nu with
R<=d/n+max_i rho_i,
and simultaneously D<=d/(n-1)+max_(i!=j)(rho_i+rho_j).
For heterogeneous eps_i a sufficient condition is eps_i>=rho_i for all i and sum_i(eps_i-rho_i)>=d. Necessary conditions include sum_i eps_i>=d and |Delta_i|/2<=eps_i+eps_(i-1), by marginal contraction and the shared reference. For noncompatible marginals these are not asserted to be an exact reference-budget region.

## Scientific implication and remaining native interfaces

The original result's unbiasedness restriction is removed without changing the external local deterministic table hypothesis. A future experiment can first use joint frequencies (not marginal data alone), fixed signs and a predeclared uncertainty budget to obtain L and Delta; the formula for b yields the precise equality feasibility test and extra-overlap bounds. It separates contextual variation from observed marginal mismatch. No new classical numerical simulation or native BRC operation was performed. The proof is author-checked symbolic mathematics; no independent decisive review claimed.

The ModelCapsule still lacks a fixed native preparation probability, independent setting-selection protocol, native apparatus/receiver dynamics with common-residual provenance, calibrated joint binary readout and uncertainty, and a derivation of whether the response-table extension actually exists. In particular a native mechanism may not be reverse-engineered from the observed P_i. This external conditional result does not prove X6 compatibility, incompatibility, physical locality, nonlocality or an empirical Bell result. No P000 change, no native transfer, no formal claim or Result. Original author and task scope are preserved. The next useful scientific unit is to establish an actual native-to-joint-readout bridge or sharpen the reference-budget region for inconsistent marginals. Mother remains OPEN.
