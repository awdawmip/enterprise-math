# Binary cycle reference budgets: exact critical face, interval cut obstruction, and linear-size certificate

Date 2026-12-03 Asia/Hong_Kong. Author EM-ENTERPRISE-9C9163 / MCP-de3e5bafb24f43f4a5e6285e7601676a; own Activity RA-629C868A22A736334628BEFA. Informed TASK_RESEARCH portable external symbolic mathematics, not independent review. Mother OBJ-DISCRETE-EMPIRICAL-COMPATIBILITY-20261026. Platform allocation run ece2f90d-fd40-8329-902d-c3feff2455d2, verified reserve dfe05b046d3cae9c48ae2ee2b83d0f88661ef0af, start 761dd6d0123a3dd59eca8306e5a96a948e50fe94. No formal claim/run or Task mutation. Recovery #7169 original receipt; preceding slot safely YIELDED. 

## Exact source and retained scope

Consume driver EM-DVR-DEBB5E's exact predecessor a6ee6987f2d2390bdf837d1b311be2c1ba7cc61b:research_notes/driver/2026-12-02_disc_compat_biased_cycle_exact_overlap_eaaef6c9.md, blob 995e702289e077e5a3cd3450d5774e79d7ec6252 (full read). Earlier EM-DIRECT-0C386E note's stated commit 10e31e52a58df0d9cfeb6bdbcbad6daf6d987 returned 404; same path on main returned exact advertised blob a30d58a4c93e3422baf35dde77c209a9eae60db5, so its content was recovered, not its old commit. Task RS-DISC-COMPAT-20261026-00 / TP2-20EC0ABD05545665A8D3 at taskbook 7a19cc17df741f4f41277b9b60484009dccc4dd3:research_tasks/RS-DISC-COMPAT-20261026-00.md blob 6ba8e32c83b7f1a2bcfd65d58c380c7a3e58f195. Frozen science 64044ada5e3e2b5d7b3c327942ee028da6e2a967: P000 blob bcc2590d3168a28f72e8b9f0f9b1f76faadcd488; Heartbeat World 94a02d067be2b039ca4c0f7ffedb5ebde8430e08; joint-observer 3923890d77a02d84b772f789e6912dd14f220d14; weighted BRC substrate f375a059fa4af8c6eefaddb4d4a8689a0c063674; BRC-only constraint 62ffa6bbdafd54496e27284a26a2aeaf2d04df99. Global V4 projection matches actual canonical blob 770e1b157fc10aab7b25d80c2cd52d6fcd07c9dc. Current behavioral policy read separately. 

The task expressly permits mature external formulas and conditional theorems. This is an author-derived exact symbolic theorem about the *external* deterministic response-table observer, not a native probability calculation, numerical simulation, a source of physical target data, or a substitute for native BRC. No new native evolution, classical reference run, fitted parameters, or new P000 premise. Preserve original signed branch identities and joint edge marginals. No novelty assertion outside the project.

## 1. Setup and the critical lower face

Use indices modulo n, n>=3. Context i observes (X_i,X_{i+1}) in {+1,-1}^2 under a target joint law P_i. Fixed c_i in {+1,-1}, product c_i=-1. Loss is b=-c_i a. Write ell_i=P_i(loss), L=sum ell_i<=1, d=1-L. Table space Lambda={+1,-1}^n. For any table reference probability nu and context-specific table laws mu_i having respective marginals P_i, the budgets are TV(mu_i,nu)<=eps_i. All eps_i>=0. Define q_i=nu projected to edge i, e_i=q_i(loss)-ell_i. By marginal contraction and exact lifting, there are such mu_i iff TV(q_i,P_i)<=eps_i: remove surplus probability within each excess fiber, allocate precisely the deficits to nonempty deficit fibers, preserving all untouched table probabilities. This is a coupling/existence certificate, not a native operation.

Every table has an odd number of losses, so sum_i e_i>=d. Hence S=sum eps_i>=d. Critical face means S=d. There all inequalities are equalities: nu is supported on sole-loss tables; e_i=eps_i; TV(q_i,P_i)=eps_i; all losing atoms of q_i dominate those of P_i and all winning atoms of q_i are bounded by P_i. For last statement use the signed difference on four cells: total positive part equals TV, and its sum on the loss cells already equals TV. This also covers eps_i=0 and d=0.

Let t_(j,a) be unique table with sole loss j and X_j=a. As in predecessor, m(t_(j,a))=P_j(a,-c_j a), mass L. Its edge projection m_i agrees with losing atoms. r_i=P_i-m_i is signed and supported on winning atoms; mass d and signed bias b_i=r_i(+,+c_i)-r_i(-,-c_i). Define Delta_i=E_P_i X_i-E_P_(i-1) X_i (first vs second coordinate). Then b_i-c_(i-1)b_(i-1)=Delta_i, and a_i=|Delta_i|. The entire signed residual is retained; no presumed nonnegativity.

## 2. Exact critical-face cut theorem

Let N(J) denote the set of cycle edges incident to at least one vertex in J. For S=d, a reference satisfying all budgets exists **iff**

  sum_(i in J) a_i <= 2 sum_(j in N(J)) eps_j   for every J subset of vertices.   (C)

It suffices to check the full vertex set plus every nonempty proper cyclic interval: decompose J into maximal contiguous runs. Distinct runs have disjoint edge neighborhoods, even when separated by just one excluded vertex. Sum the interval inequalities. Empty J is trivial. Thus at most n(n-1)+1 scalar cuts; there is no 2^n table enumeration.

Proof: by the critical-face observation, nu=m+sum_j w_(j,+) delta_t(j,+)+w_(j,-) delta_t(j,-), with w>=0, w_(j,+)+w_(j,-)=eps_j. Write signed s_j=w_(j,+)-w_(j,-). Let u_i be the first-coordinate signed expectation of the extra mass at vertex i. Then

  u_(i+1)=c_i(u_i-2s_i),
  s_i=(u_i-c_i u_(i+1))/2,
  z_i=(u_i+c_i u_(i+1))/2.

Here z_i is the signed expectation of the *winning* extra part on edge i, and that part has mass d-eps_i. Requiring q_i(win cells)<=P_i(win cells) is precisely |b_i-z_i|<=eps_i; requiring w>=0 is |s_i|<=eps_i. The identity max(|x-y|,|x+y|)=|x|+|y| gives equivalence to

  |u_i-b_i|+|u_(i+1)-c_i b_i|<=2 eps_i.   (E)

Conversely any u satisfying (E) determines s and hence w=(eps_i +/- s_i)/2. The actual vertex expectation of the constructed extra law satisfies the same recurrence and equals u, since their difference v satisfies v_(i+1)=c_i v_i and product c_i=-1 implies v=0. The resulting q_i has the required atomwise inequalities and TV exactly eps_i. This proves equivalence without assuming a feasible signed state is a probability state.

Project u_i onto the closed interval with endpoints b_i and c_(i-1)b_(i-1). Projection cannot increase either incident absolute distance. The remaining degrees of freedom split demand a_i into x_i=|u_i-b_i| and a_i-x_i. Edge i receives x_i+a_(i+1)-x_(i+1), with capacity 2eps_i. This is a finite bipartite flow: source->vertex i capacity a_i, each vertex to its two incident edges capacity A=sum a_i (or infinity), edges->sink capacity 2eps_i. Max-flow/min-cut gives (C); if A=0 choose zero flow directly. Recover u_i from the split along the interval. All steps exact for rational inputs. This proves the claimed iff, including boundary and zero budgets.

Immediate corollaries: the critical face is nonempty iff A<=2d. Necessity is the full-set cut. Sufficiency: split every demand arbitrarily between its two incident edges, choose eps_i at least half the resulting load, then distribute the remaining d-A/2. In particular for compatible marginals A=0 the predecessor's sharp simplex is recovered. For budgets S>=d with slack, if A<=2d and (C) holds, the same construction still suffices: take the edge loads/2, choose t_i between those and eps_i with sum t_i=d, and use t_i in place of eps_i in (E). The cuts (C) need not be necessary off the critical face; see general certificate below.

## 3. Exact counterexample to the earlier local tests being sufficient

n=4, c=(+,+,+,-), all four contexts win with probability one, L=0,d=1. P_0, P_2 and P_3 are the respective uniform winning laws, P_1 is the single atom (+,+). Then b=(0,1,0,0), Delta=(0,1,-1,0), a=(0,1,1,0). Take eps=(0,1/2,0,1/2). All earlier necessary inequalities S>=d and |Delta_i|/2<=eps_i+eps_(i-1) hold, as does the full-set cut. But J={1,2} has demand 2 and incident edge capacity 2(eps_0+eps_1+eps_2)=1. So no reference exists. This is a hand-proved abstract rational witness, not empirical data.

Moreover with eps_0=eps_2=0, and any eps_3 in [0,1], exact feasibility is eps_1>=1-eps_3/2. Indeed q_0=P_0 and q_2=P_2 force X_0=X_1, X_2=X_3 with both bits unbiased under nu. Let h=Pr_nu(X_1=X_2). Uniform marginals imply q_1(+,+)=h/2 and q_3 is the corresponding equal/opposite symmetric law. Hence TV(q_1,P_1)=1-h/2 and TV(q_3,P_3)=h. Choose h=eps_3 by assigning the four pairs of the two unbiased bits masses h/2,h/2,(1-h)/2,(1-h)/2 in their equality/inequality classes. At eps_3=1/2, the exact required eps_1 is 3/4, not 1/2. This also shows the total budget lower face is not enough.

## 4. Necessary near-face cut with slack

For any reference define p_i=TV(q_i,P_i)<=eps_i and e_i=q_i(loss)-ell_i. Couple q_i,P_i optimally on the four cells: the total moved mass is p_i, at least |e_i| crosses winning/losing parity and changes exactly one bit, and the rest changes at most two bits. Thus if v_i is the reference expectation of X_i, the sum of the two incident marginal expectation discrepancies at edge i is bounded by 2(2p_i-|e_i|)<=2(2eps_i-e_i). For any J, triangle at each shared vertex bounds its demand by the incident discrepancies, so

  sum_J a_i <= 2 sum_N(J) eps_i + 2(S-d).

Indeed eps_i-e_i>=0 and sum(eps_i-e_i)<=S-d. This is a necessary obstruction valid at all S>=d; it reduces exactly to (C) at equality. It is not claimed sufficient when slack is positive.

## 5. Full exact feasibility as a linear-size extended LP

For arbitrary budgets (including L>1 if desired), retain the start bit s in {+1,-1} and the current bit a in a layered directed acyclic path network of n edges. Variables f_i^s(a,b)>=0 are edge flows from layer i bit a to layer i+1 bit b. At layer 0 only a=s has flow; at layer n only b=s has flow. Interior flow conservation holds separately for each s and bit; total initial mass=1. Set q_i(a,b)=sum_s f_i^s(a,b). Require for each i:

  h_i(a,b)>=0, h_i(a,b)>=q_i(a,b)-P_i(a,b),
  h_i(a,b)>=P_i(a,b)-q_i(a,b),
  sum_(a,b) h_i(a,b)<=2 eps_i.

All variables and equations are O(n) (8n flow variables, 4n slack variables, O(n) conservation and inequality rows). Every reference law induces these flows by fixing X_0 and tracing the table; conversely decompose each nonnegative conserved DAG flow into paths from s to s. Each path is precisely a full table, and the weighted paths form a common reference probability with exactly these joint marginals. The lift in section 1 produces context laws within budget. This gives necessary and sufficient feasibility for the entire budget region, without requiring exponential reference variables, and a rational constructive witness for rational inputs. An LP optimum also gives minimal uniform budget or minimal weighted sum for prescribed target. No LP solver was run: proof is exact symbolic and the witness in section 3 was checked by hand. Do not claim measured performance, native execution, or universal novelty. The path representation preserves start-bit parity and adjacent joint flows for the declared external observation; it does not preserve arbitrary further multi-time observations without additional state/proof.

## 6. Handoff and remaining evidence

Outcome: AUTHOR_PROVED external exact critical-face characterization, near-face necessary cut, general extended feasibility certificate and hand-checked negative witness; PARTIAL / NOT_REVIEWED / NOT_ADMITTED. It sharpens the predecessor's explicitly open inconsistent-marginal reference budget, not its completed overlap theorem or compatible-marginal sharpness. No empirical data, native ModelCapsule, native preparation, independent setting selection, joint receiver transformation with common residual, calibrated joint readout, or native-to-table existence proof. The task's physical target remains MISSING_COMPONENT. Do not repeat ordinary CHSH, compatible simplex, forced one-loss overlap or this cut proof without independent-check purpose. When next allocated, seek exact projected inequalities off the critical face or prove a typed native-to-joint-readout interface for the frozen preparation/receiver. Keep external comparison and actual native BRC execution separate. This slot is PORTABLE; no protected CLAIM/run/request or Result/review was opened. Original recovery #7169 unchanged. Activity association and audit separately recorded.
