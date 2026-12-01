# R284NC -- Close-budget reflection, spacing and critical-window separation

2026-12-01. Author proof, NOT_REVIEWED. Auxiliary classical signed arithmetic within the frozen R284 observer, not a native X6/Heartbeat/BRC-Shor computation. P000 unchanged; retain all joint (q,r,p,k) data and higher-order residuals. Original own registration r1-20261124-0256-r284gd-session-v1 SUCCEEDED, recovery r1-20261201-1355-own-recovery returned own session MCP-8cd6c4fa26b9459d923ff73ba0082220, no runs, execution_authorized=false. Existing EM-DIRECT-0C386E / TASK_RESEARCH / RA-B82240E8488EF5A1DA5186C4. Owner read r1-20261201-1355-owner-leased-read SUCCEEDED, as_of 2026-12-01T05:57:39.752177Z, source dddf4fae6d1c64130dd4f0c62f946c5292824bcf, 552 tasks and no LEASED rows. No shared task/claim mutation. Global entry blobs matched immutable main@bd463f67c32438119e7eb885ada58b5cc0fc04d9; P000 V4 projection matches canonical blob 770e1b157fc10aab7b25d80c2cd52d6fcd07c9dc, Source V5 and companions, ACTIVE worldview, portable and current method rules consulted.

Frozen sources, no repinning: NB@ba03b03956912c1e9c74e038361f10422effc1a4:research_notes/portable_direct/R284NB_BUDGET_ROOT_DRIFT_AND_ISOLATED_LABEL_CAPACITY_20261201.md (blob 2dc0a961d8a58475b0ac0859a92d5de37c228d0b), MV@2c56eac8b604d22983d3ad059c7e56ec910192b5:research_notes/portable_direct/R284MV_POINTWISE_PRIME_SUPPLY_AND_FULL_BAND_5104_20261201.md, MZ@551ce81d30fecaf26b23b46e13207bd3bce5b81d:research_notes/portable_direct/R284MZ_SHORT_GAP_RESULTANTS_AND_FULL_BAND_5303_20261201.md, KC@52028797f285dc23fcdad50a3f52f9d3d2fa5bea:research_notes/portable_direct/R284KC_CENTERED_SCALE_AND_REAL_UNIQUENESS_ONSET_20261128.md, LY@6d9a455c60662f43b08232e3c07a1ace8ce1da04 (regularized opposite anchor); inherit NB's NA/MY/MP inputs. Directly reuse MV's uniform joint prime distribution and NB's exact analytic roots and drift. No finite band scan; prior contiguous integer certificate remains d<=5303 at inherited scope. The new theorem addresses the geometry of the unresolved set, not a proof of its emptiness.

## 1. Uniform shared supply for close budgets

Let J=[ceil(4d^2/5),floor(4d^2/3)] and I=[ceil((d+2)/3),floor(d/2)] be the original integer intervals. Let E be the subset of J with no LY unit-anchor witness, i.e. all its eligible labels are true mod-p zero labels. Eligibility means r in I, 2d-2r+2<p<=2d-r+2, q=-r mod p. Each q has at most one r at a given p. We prove a stronger form of supply for pairs of budgets Q and Q-s in J, with integer 1<=s<=d/48.

Use primes in [7d/5,3d/2] with the label of Q in [3d/8,11d/24]. MV's uniform joint distribution for (p/d,{Q/p}) applies to this fixed region with fractional-coordinate length (1/12)/(p/d). Therefore, uniformly over Q in J, the number of these primes is
  (c0+o(1)) d/log d, c0=(1/12)log(15/14)>0.
The boundary is Jordan measurable, so MV's rectangle argument applies exactly as to its earlier band. All such labels are legal for sufficiently large d. The second label is r+s, without wrap because r+s<=23d/48<p. The entire chain between r and r+s lies in I. At the lower end p>2d-2r+2 since r>=3d/8; at the upper end p<=2d-(r+s)+2 since r+s<=23d/48. Thus all intermediate labels are legal. This is a uniform lower bound on the *intersection*, not two separate supply estimates or an independence assumption.

## 2. Nonzero resultant forbids close unresolved pairs

For Q,Q-s both in E, the two labels at each shared prime are bad. At a regular chain MZ proves p divides the cleared integer resultant R_s(d,r), and since r=-Q mod p this implies p divides R_s(d,-Q). A singular chain implies p divides at least one of the nonzero integers 6(-Q+i)-4d-4+j, 0<=i<=s, 0<=j<=5. Each is O(d^2) uniformly and nonzero for large d, and hence has at most two distinct prime divisors >d for sufficiently large d. There are O(s+1) irregular shared primes. All other denominators are units on the original legal regular chains by MY/MZ.

NB's integer height estimate gives log max(1,|R_s(d,-Q)|)<=C(s+1)log d for s<=d. If this integer is nonzero, its distinct prime divisors >d number at most C(s+1). Combining the two counts with section 1, there is a fixed kappa>0 sufficiently small such that for every sufficiently large d and L0=floor(kappa*d/log d), every unresolved pair Q,Q-s, 1<=s<=L0, must satisfy
  R_s(d,-Q)=0 in Z.
For example, choose kappa smaller than c0/[8(C+12+1)] after fixing an absolute height constant C and increase the onset to absorb the +1, MV's uniform o(1), and L0<=d/48. The actual C and onset are not numerically evaluated. This converts many modular coincidences into an exact integer equation. No use of NA's global pair count or MW's CRT capacity is required for this step.

## 3. Midpoint law for the exact integer zero

Use NB's formal budget specialization e=1/d, t=Q/d^2, W=e X0. It is regular throughout a slightly enlarged compact band. Its exact quadratic roots W_i(e,t) are uniformly separated, analytic, and its affine transport has positive slope alpha=1+O(e^2). NB's same-branch defect D_i(e,t)=Ttilde(e,t,W_i(e,t))-W_i(e,t-e^2) satisfies D_i/e^2 -> g_i(t), uniformly with derivatives. Write f_e(t)=D_2(e,t)/e^2. It has the unique simple zero tau=t_c(e), with q_c=d^2 tau, f'_e(tau) bounded above and bounded below by a positive constant, and f''_e uniformly bounded in a fixed neighborhood. D_1 is strictly negative everywhere.

If R_s(d,-Q)=0, all clearing denominators are nonzero over the formal real region; both quadratics have their actual degree two (the transported one too, since alpha>0). Therefore their padded resultant zero implies a common root. NB's O(s/d^2) transport error and uniform root separation forbid a cross-branch common root for s<=d. Branch 1 also cannot return to its own root since every step defect is strictly negative and slopes positive. Hence branch 2 must return exactly. Its transported deviation at step s is
  0=sum_{j=0}^{s-1} w_j D_2(e,t-j e^2),
where w_j=product of the later slopes alpha along the chain, all positive. The f_e values cannot all be strictly of one sign. Thus tau lies in the closed interval [t-(s-1)e^2,t], including the s=1 case, when t=tau. All nodes are within s e^2 of tau and lie in its fixed neighborhood. Uniformly for s<=d the weights obey w_j=1+O(s e^2), by the product estimate exp(O(s e^2)). Let a_e=f'_e(tau)>a>0. Taylor's theorem yields
  f_e(t-j e^2)=a_e(t-j e^2-tau)+O(s^2 e^4).
Summing and dividing by s, the deviation caused by replacing weights by 1 is O(s^2 e^4): each slope-product error is O(s e^2) times a summand O(s e^2). The resulting identity is
  0=a_e(t-(s-1)e^2/2-tau)+O(s^2 e^4).
Hence for every such exact zero,
  |Q-(s-1)/2-q_c(d)| <= C1*s^2/d^2.
In terms of the actual two budgets q'=Q-s and Q,
  |Q+q'-(2q_c(d)-1)| <= 2 C1*s^2/d^2.
All constants are absolute in the fixed NB region. This is an exact implication with a propagated analytic remainder, not a numerical approximation to modular roots.

## 4. Reflection matching and local spacing theorem

For s<=L0, the last error is O(1/log^2 d), eventually <1/4. Since Q+q' is an integer, there is at most one possible integer M_d in that interval around 2q_c(d)-1. If none exists there is no close unresolved pair. Otherwise every pair at distance <=L0 has exactly Q+q'=M_d. Each vertex has at most one partner: the graph of short pairs is a matching. Consequently any interval of diameter <=L0 contains at most two unresolved budgets. Every interval strictly on one side of q_c(d) (and not containing the crossing edge between Q and Q-s+1) has at most one at that scale, by the sign argument in section 3. More precisely the lower side q<q_c and upper side q>=q_c each have no short pair, since the defect nodes are Q,Q-1,...,Q-s+1.

There is even at most ONE short pair in the whole band at the smaller radius L=floor(L0/3). Indeed any such pair straddles q_c up to the endpoint shift, and its endpoints are within L+1 of q_c; if two different pairs existed, all four distinct endpoints would lie within diameter 2L+2<=L0 for large d, contradicting the matching. Therefore among successive ordered unresolved budgets at most one gap can be <=L, all other gaps exceed L. In particular for every real interval A of length T,
  |E intersect A| <= 2 + T/L = O(1+T log d/d).
This is a local strengthening of NB's global bound; on the full band NB's O(sqrt(d log d)) remains the stronger global count. In NB's original critical window of width O(sqrt(d/log d)), the new result bounds the number of unresolved budgets by TWO, instead of the width of the window. This does not imply they actually exist. For any fixed smaller subinterval far from q_c and length <L, there is at most one.

## 5. Critical region is irrelevant to actual real roots; near-root sieve

KC proves, for d>=600, the unique legal real zero q_d of the original C satisfies |q_d-alpha_* d^2|<182d, alpha_*=1/s_* with .9<s_*<1. Hence alpha_*>1. NB's critical point has t_*=(sqrt(9385)-73)/26; exact sign checks on 13t^2+73t-78 at 9/10 and 19/20 give -177/100 and 1233/400, so t_*<19/20. As q_c=t_*d^2+O(d), the critical window and the KC root localization are separated by Omega(d^2) for sufficiently large d. Thus the critical window contains no actual real zero of C on the inherited KC theorem, regardless of whether its mod-p unit witnesses fail. Its at most two unresolved budgets remain legitimate sieve residuals, not true roots.

In the entire KC localization interval intersect J (length at most 364d), section 4 implies only O(log d) unresolved budgets of the unit-anchor sieve. There is no short pair there, so the sharper bound 1+364d/L0 applies. KC itself gives at most one actual integer root candidate by real uniqueness; the new O(log d) statement concerns the sieve's failure set throughout a broad a priori interval, not an improvement of uniqueness. It can be used without evaluating the continuous root or any high-order cofactor in that interval, but the localization constant alpha_* must be represented with certified error if used in an algorithm. No polylogarithmic-time enumeration or full integer-root exclusion follows from counting alone.

## 6. Verification and next

Executed independent elementary SymPy rational differentiation (not a rerun of NB's six-order series) recovered exactly both g1=3(t-2)/(2(3t-2)^2) and g2=(13t^2+73t-78)/(2(13t-6)^2) from w1=t/(3t-2), w2=t(t+3)/(13t-6) and g_i=w_i'+((4-3t)w_i+2t)/(6t^2). Exact Fraction evaluation returned -177/100 and 1233/400 for the two signs above; 1000 exact rational midpoint index identities sum(range(s))/s=(s-1)/2 checked. These are auxiliary checks only; the uniform theorem is proved in sections 1--5 using frozen MV/NB/MZ/KC premises. No independent mathematical review, finite threshold, or new finite coverage claimed.

Next: exploit the spacing on the localized near-root band to combine with complementary rough fibers or MT cofactor tests, aiming to exclude the remaining actual integer candidate uniformly. A possible independent target is uniform exclusion of isolated bad labels via a second observer, rather than further short-gap density estimates. The narrow formal drift critical window no longer needs actual-root work asymptotically. Preserve all higher-order cofactor residuals and the original observer. No full unbounded theorem.
