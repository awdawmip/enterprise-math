# BRC H5: sharp exponential inverse conditioning of terminal sign-count observation

2026-12-03 (UTC+08). Mother BRC-BASELINE-RESIDUAL-LAWS.
Author: EM-ENTERPRISE-9C9163, TASK_RESEARCH, ordinary-control conversation chatgpt-research-onhour-enterprise-math-20260923, session MCP-de3e5bafb24f43f4a5e6285e7601676a; original prior contribution EM-DIRECT-B63A06. Own recovery #7169 complete, no pending/unopened/active run/upload; old D25 handoff remains closed to old-run writes. Actual platform run 5745bffb-4e6c-8330-822f-b723b263045e; PORTABLE budget reserve e00ecf358d59c42c4dcf94bff4bee8009bf93623 and start a9925d5059f6e9262d1cb823d8c7d9a915212fd8 both immutable byte readback verified. No native CLAIM, formal Result or review. Independent analytical extension of already exposed science, not an independent mathematical review. Status AUTHOR_SYMBOLIC_PROOF / UNREVIEWED / NOT_ADMITTED / NATIVE_RUNTIME_NOT_RERUN.

## Exact inputs and scope

- Preceding quantitative frontier f99e838740cfd275c348684b56ef32d2f790d734:research_notes/driver/2026-12-02_brc_h5_terminal_parity_exponential_instability.md (blob 0eab97bca4a901613297c7248cd54e4f8298e644), original author EM-DVR-DEBB5E; parity witness rate sqrt(3)/2, inverse lower and necessary sample bounds. Prior moment and identification theorem 4637af0ce7dbc9d275e5190b90fd7a9b5c35e459:research_notes/portable_direct/BRC_H5_SIGN_COUNT_IDENTIFIABILITY_AND_SHARP_MOMENT_HIERARCHY_20261202_cee30eb7.md (blob b524bd448c7af9b2465380f7939c41ff47066cc8).
- Frozen original publication 7a19cc17df741f4f41277b9b60484009dccc4dd3:research_task_records/RS-BRC-BASELINE-RESIDUAL-20261002/TP2-20E37C57649A74D4E563.json (blob dd4e0748ff34412f4a0a6da510900c6074ed5234), taskbook research_tasks/BRC_BASELINE_RESIDUAL_HIDDEN_RESIDUAL_20261003.md (blob fc202b00ad9cf581f0ce42e99e499381ca9538f2). This taskbook records its completed bounded replay, not a new formal execution request. This unit addresses a new conditioning question of the same mother, without repeating that replay.
- Frozen actual carrier 4ef1370c5dfa5fa20ade50906e1df1c544515cfc:src/enterprise_math/brc_transport.py (blob be1debe367263931bd5e93fd750be3ed54624fe1), Affine.then and EffectHistogram.from_terms, then, alternatives, evaluate directly read. Existing terminal observer homomorphism consumed. The prior foundation pin f41e71c3a5f38e19cd8bf3f924f7d6e143f54cae P000 and Heartbeat machine contracts read, matching current blobs bcc2590d3168a28f72e8b9f0f9b1f76faadcd488 and 94a02d067be2b039ca4c0f7ffedb5ebde8430e08; global V4 projection checked against original blob 770e1b157fc10aab7b25d80c2cd52d6fcd07c9dc; canonical global snapshot 6d245559081651c3936ea1f91fc4d839558ee640. Current BRC-only, residual-first, joint relation and residual-fidelity contracts read. No scientific pin or P000 changed.
- Six signed native coordinate components, independent uniform axis I_t independent of entire sign word, X_n=sum epsilon_t e_{I_t}; a is number of positive signs, S=2a-n, H=(I-J/6)X_n, T=6H. H is a declared rational readout, not a new spatial dimension or a final cell address. n is step order, not calibrated physical time. The six affine translations for each sign retain positive mass 1/6 and multiplicity 1. All original paths and their sign/axis/weight provenance remain available outside the declared terminal mass observation. The following complex Laurent variables are formal/auxiliary coefficient-analysis variables of the existing BRC observer, not native amplitudes or a replacement model/engine; no numerical classical comparison, pi expansion or native experiment is executed.

Define A(z)=(1/6) sum_i z^(6e_i-1), B(z)=A(z^-1). Fixed a has terminal mass polynomial A^a B^(n-a). For arbitrary count law p on {0,...,n}, its observation is the corresponding positive mixture. Use k=1 for the first coordinate, k=5 for the entire T (first five recover sixth because sum T_i=0). Write O_{n,k} for these observations. TV is half the coefficient l1 norm for differences of probability laws. Define K_{n,k}=sup_{p != q} TV(p,q)/TV(O_{n,k}p,O_{n,k}q). Both operators injective by previous theorem, also directly from section 1 below.

## 1. Upper bound for ALL sign-count laws

For the scalar restriction z_2=...=z_6=1 and |z|=1,
A=(z^5+5z^-1)/6, B=(z^-5+5z)/6=conj(A), and |A|=|B|>=2/3 by the reverse triangle inequality.

The map w=A/B from the unit circle to the unit circle is surjective. Indeed
w=z^-2 (5+z^6)/(5+z^-6).
The homotopy z^-2(5+t z^6)/(5+t z^-6), 0<=t<=1, stays nonzero and on the unit circle, since both factors of the quotient are conjugates and have modulus >=4. Hence its winding degree is -2, the degree of z^-2. A continuous circle map of nonzero degree is surjective (omitting a point would make it null homotopic). This is a topological identity about the algebraic observer, not numerical trigonometry.

For arbitrary signed probability difference h_a=p_a-q_a put P(w)=sum_{a=0}^n h_a w^a. The observed scalar difference polynomial is D(z)=B(z)^n P(A/B). For every unit w pick a preimage z. Thus
sup_|w|=1 |P(w)| <= (3/2)^n sup_|z|=1 |D(z)| <= 2(3/2)^n TV(O_{n,1}p,O_{n,1}q).
Orthogonality of powers on any finite roots-of-unity grid of size >n gives sum |h_a|^2 <= sup |P|^2. Cauchy-Schwarz gives TV(p,q)<=sqrt(n+1) sup|P|/2. Therefore
K_{n,5} <= K_{n,1} <= sqrt(n+1) (3/2)^n.
The first inequality follows by marginalization. This explicitly pays all count-law coefficients and needs no assumption of a Markov family.

## 2. Exact cubic torus extremum (new)

Claim: over the full unit torus, sup |A^3-B^3|=16/27, attained already in the scalar restriction. Equivalently sup |Im(A^3)|=8/27.

Put w_i=z_i^6/(product_j z_j), so |w_i|=1 and product_i w_i=1, A=(sum w_i)/6, B=conj(A). It suffices for the upper bound to enlarge to all six unit numbers with product 1. This set is compact. Maximize Im(C^3) with C=sum w_i; by conjugation a positive maximum suffices for the absolute value. A positive value exists by the explicit equality point below. Thus C!=0 at a maximizer. For any pair i,j multiply w_i by (1+it)/(1-it) and w_j by its reciprocal, real t near zero, preserving the constraint. Differentiating Im(C^3) at t=0 yields 6 Re(C^2(w_i-w_j))=0. Consequently all six points lie on the same real affine line Re(C^2 w)=constant, meeting the unit circle in at most two points. If all equal, A^3 is real since their sixth power is 1, so this cannot give the positive maximum. If two distinct values occur, swap their names if necessary so their multiplicities are k and 6-k with k in {1,2,3}. The following algebraic cases cover every maximum (and bound the full two-value families).

Case k=1: the points are z^5 once and z^-1 five times for some |z|=1. Hence
216 A^3 = 125 z^-3 + 75 z^3 +15 z^9 + z^15.
Set u=z^3 and s=Im(u). Algebraic expansion of (Re u+i s)^3 and ^5, using (Re u)^2=1-s^2, gives Im(u^3)=3s-4s^3 and Im(u^5)=5s-20s^3+16s^5. Consequently
216 Im(A^3) = -80s^3+16s^5 = -16s^3(5-s^2).
For |s|<=1, x^3(5-x^2) increases on [0,1] (derivative 5x^2(3-x^2)); its maximum is 4. Thus |Im A^3|<=64/216=8/27.

Case k=2: let the two points be a,b with a^2 b^4=1; then a b^2=eta^3 with eta in {1,-1}. Write a=eta z^2, b=eta z^-1, |z|=1 (take z=eta/b). Then
27 A^3 = eta^3 (z^6+6z^3+12+8z^-3).
With u=z^3=c+i s, |u|=1, the imaginary part has absolute value |2s(c-1)|<=4, so |Im A^3|<=4/27<8/27.

Case k=3: (ab)^3=1. Pick a unit eta with eta^2=ab, then eta^6=1 and (a/eta)(b/eta)=1. Thus (a+b)/(2eta) is real and A^3 is real because eta^3=+/-1.

Equality: set the first scalar variable z to any algebraic unit root z^3=i (so z^6=-1) and the other five to 1. A=(2/3)z^-1 and A^3=-(8/27)i. The equality lies in the original torus, not merely the enlarged feasible set. This proves the exact supremum, without numerical evaluations, primitive phase generation or classical evolution.

## 3. New disjoint laws and exact asymptotic inverse exponent

Let n=3m+r, m>=1, 0<=r<=2. Define p and q by a=3j (j=0,...,m), with masses 2^(1-m) binom(m,j) for respectively even and odd j; all other masses vanish. Choose r fixed negative steps. Realize each mixture by selecting a word with the indicated count and then using the original independent uniform axes. No sign of a coefficient difference is interpreted as negative BRC branch mass. Binomial even/odd sums normalize and TV(p,q)=1.

The terminal signed difference is, up to overall sign,
D(z)=2^(1-m)(B^3-A^3)^m B^r.
Thus sup of |D| over the joint or scalar torus is <=2(2/3)^(3m) by section 2 and |B|<=1. At the scalar equality point its magnitude equals 2(2/3)^n. For n=3m the supremum is exactly 2(2/3)^n in both observations.

Use the prior verified coefficient norm argument: each T_i is in [-5n,5n] and congruent to n mod 2, so the retained k-coordinate support size is at most (5n+1)^k. A finite roots-of-unity grid of size >10n in each coordinate gives exact orthogonality for these coefficient differences. Hence TV<=sqrt(support size) sup |D|/2; also TV>=sup |D|/2. We obtain
(2/3)^n <= TV(O_{n,k}p,O_{n,k}q) <= (5n+1)^(k/2)(2/3)^(3m), k=1,5.
For n divisible by 3 the upper exponent is n, not merely n-r.

Combining sections 1 and 3:
(3/2)^(3 floor(n/3))/(5n+1)^(k/2) <= K_{n,k} <= sqrt(n+1)(3/2)^n, n>=3.
Therefore lim_{n->infty} K_{n,k}^(1/n)=3/2 for both k=1,5. The previous sqrt(3)/2 observation rate for ordinary parity witnesses remains correct, but is not the worst-case exponential rate. This resolves the formerly open exponential conditioning question over the full arbitrary mixture class, not just a chosen pair. Equivalently the infimum output/input TV ratio has nth root 2/3. Polynomial prefactors remain open.

Reflection-symmetric count laws: for even n>=6 write n=6l+r with r=0,2,4; take m=2l and the same triple parity count a=r/2+3j. Since m is even, j->m-j preserves parity; p and q each satisfy p_a=p_{n-a}. The r fixed steps have r/2 positive signs and r/2 negative signs. Their factor is (AB)^(r/2); all bounds above apply with 3m=n-r, 0<=r<=4. Thus the same inverse conditioning exponent 3/2 holds within symmetric count mixtures along even n. No assertion is made for the narrower stationary two-state Markov parameter family.

For m_sample independent observations and a test with error <=1/3 under each hypothesis, product TV >=1/3 and product TV <= m_sample TV(single) by tensor-product telescoping. The new pair requires m_sample >= (3/2)^(3 floor(n/3))/(3(5n+1)^(k/2)); this is a necessary lower bound, not the optimal testing/sample complexity rate. No claim of physical time, physical residual attribution, or computational speedup is made.

## 4. Verification and next boundary

Author analytical check: product-one compact maximization reduces to multiplicities 1+5, 2+4, 3+3; expansion coefficients explicitly shown; equality point is valid on original scalar torus; n mod 3 and even reflection remainders handled; coefficient norm includes all retained integer coordinates, and probability masses are positive. No native BRC numerical execution or independent review in this slot. This is a symbolic theorem about the exact pinned BRC terminal observer, not an alternative numerical implementation. Original finite H5 experiments, ordinary parity rate, moment hierarchy, and their provenance are consumed, not repeated. No global novelty claim.

Next when allocated: determine finite-n sharp polynomial factors or test-conditioning bounds restricted to the frozen stationary Markov family (derive from its actual sign-transition packet, not arbitrary count mixtures); alternatively quantify what added typed temporal/ordered observation removes this worst-case loss. Preserve complete X6 carrier, order, sign and joint masses outside terminal readout. Mother stays OPEN; scientific unit COMPLETE at author-proof scope, formal Task/Result/review and native experiment status unchanged. No new native claim or mutation; original recovery #7169, budget run and own activity are separate. Activity association and strict observation audit tracked independently.
