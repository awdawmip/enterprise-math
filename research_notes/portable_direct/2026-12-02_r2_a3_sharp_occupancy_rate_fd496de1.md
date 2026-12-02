# A3 shell occupancy: sharp entropy exponent, residue blind zones and synchronized impossibility

Date: 2026-12-02. Author: ChatGPT informed portable researcher, native Researcher-ID unconfirmed. Mother OBJ-A3-RECURSIVE-SHELL-ALIGNMENT-AND-BULK-OBSERVATION. Independent auxiliary mathematical analysis; no native X6 transfer, BRC experiment, formal CLAIM, Result, or independent review asserted.

## Exact source and scope

Reuse 42515eb72f36df374368cc3f08a3bc782e8679b6:research_notes/portable_direct/2026-12-02_r2_a3_occupancy_orbits_1242d904.md (blob 5c370d5beafa7a17846b65db8c18e9790bd96350; entire immutable proof read), especially signed S4 shell G-set decomposition and common residual-witness count. Frozen publication TP2-D2D715EB36415B0CA0C5 and taskbook read at 7a19cc17df741f4f41277b9b60484009dccc4dd3, blobs 6ede89fe61b17898a6e5e36c48222aaa7550e8fd and d4eb9373ac8304f9310205e55918e88ff0ab5af3. The frozen scientific definitions are unchanged. Current PORTABLE_RESEARCH_PROTOCOL.md blob 15c4b2a909baa5042adf95818751a99a4dca84bc; global P000 projection c6d4d2d79b09537bdae55253baef9c28583e44dc verified canonical blob 770e1b157fc10aab7b25d80c2cd52d6fcd07c9dc; Source foundation startup e187042f8b16f974c962609b9c69c457e6a84a02. Treat this shell as the same finite algebraic auxiliary readout, not a native plane or primitive X6 transformation. Reuse original group action, not a replacement numerical physical model.

Allocation: full shared roster 75 available, 75 portable candidates from durable saved independent frontiers, no lower-waterline deferral, selected score 2. Reserve commit 83fd1d4f2cf037f4d0d05a5e1cc725378eefe994, start 5d84f7198c18b28f7327bef1b7ee5f127026eb5f; exact immutable byte readbacks both passed. Previous lane portable slot yielded, no recorded protected run or unresolved mutation; current original owner-inventory read r2-fd496de1-owner-read pending at proof-save boundary (read-only); no native mutation or protected task adoption. This is not the separately reserved A3/A4 generated-support review.

## 1. Exact individual witness counts for all radii

Keep S_k = {x in Z^4 : sum x_i=0, max |x_i|=k}, N=16k^2+2, k>=1, R_g=sgn(g)P_g, H={e,h} with h=(12). In upper-image coordinates a one-color occupancy subset of cardinality m, 0<=m<=N, passes for transition D outside H iff invariant under R_D or R_(hD). Write F_g for its number of fixed m-subsets and J for invariance under both; U=F_D+F_(hD)-J. These counts include the empty/full subsets.

For any nonidentity g let d=ord(g) in {2,3,4}, and f=f_d(k)=2 for d=2,4; for d=3, f=2 if 3 divides k, else 0. Its shell permutation has f singleton cycles and exactly (N-f)/d cycles of length d. Proof: twisted transposition fixes the vector supported on its two exchanged positions with opposite values +/-k and zeros elsewhere. A double transposition fixes the vector with equal entries in its two exchanged pairs, values +/-k. A 3-cycle is even; fixed vectors have three equal entries t and fourth -3t, hence exactly two iff k=3|t|. For a 4-cycle g, g^2 is an even double transposition, whose two fixed points have alternating signs around g, so both are also fixed by R_g. Thus no cycles of length 2 occur for g of order 4. For orders 2 and 3 all nontrivial cycles have full order. The sign-twisted action is a representation, so these arguments exhaust the cycles. In particular the earlier four coset carriers can be specialized here to one cycle length and two or zero distinguished points.

Consequently, with binom(n,r)=0 when r is noninteger or outside [0,n],

F_d(N,m)=sum_{j=0}^f binom(f,j) binom((N-f)/d,(m-j)/d).

Every term is exact integer; the formula is independent of the representative within the order class. For m in [0,N], this is positive precisely when there exists j in [0,f] with j=m mod d and 0<=m-j<=N-f. For d=2 or for d=3 with f=2 this holds for all m: choose the residue j, with j=2 if necessary at m=N for d=2. For d=3 with f=0 it holds iff 3|m. For d=4 it holds iff m mod 4 is 0,1,2: the unique j in [0,2] is then automatically within the endpoints. These conditions use N-f divisible by d.

## 2. Complete exact impossibility classification (new)

Multiplying by h exchanges parity. A nonidentity even element is either a double transposition or a 3-cycle; an odd element is a transposition or a 4-cycle. Among the 22 ordered D outside H the unordered pair (ord D,ord hD) occurs with counts:

(2,2):2; (2,3):8; (2,4):4; (3,4):8.

Proof: of the three even double transpositions only (12)(34) cancels h to another transposition; the other two multiply to a 4-cycle. Among eight 3-cycles, four contain both 1 and 2 in their support and multiply by h to a transposition; the other four have just one of 1,2 in their support and multiply to a 4-cycle. Count both members of each h-pair. Thus a pair without order 2 occurs in 8/22 cases. A union is empty iff both sets are empty. The individual positivity conditions give the exact zero-pass theorem:

U(N,m,D)=0 iff {ord D,ord hD}={3,4}, 3 does not divide k, and m=7 or 11 (mod 12).

Indeed only these two residues satisfy 3 not dividing m and m=3 mod 4 simultaneously. The condition is necessary and sufficient for all k, including small k, not a limiting statement. For such occupancies every legal m-subset detects the discrepancy even when particles have no individual labels. This is a new deterministic observation guarantee, distinct from the prior exponential population bound and the labeled-probe theorem. If k is a multiple of 3 there is no such occupancy blind zone for the erroneous transform. The phrase zero-pass refers to the wrong D having no admissible state, not to the experiment failing to see the discrepancy.

## 3. Sharp asymptotic, including the leading constant (new)

Fix 0<delta<1/2 and density p=m/N in [delta,1-delta]. Define entropy E(p)=-p log p-(1-p) log(1-p), logs natural. For each feasible d define

A_d(p,m,f)=sqrt(d) sum_{0<=j<=f, j=m mod d} binom(f,j) p^(j/d)(1-p)^((f-j)/d).

For large N in the above density interval all listed j are valid. Uniformly in this interval,

F_d(N,m)/binom(N,m)
 = A_d(p,m,f) exp[-(1-1/d)N E(p)] (1+O_delta(1/N)).

Proof: put L=(N-f)/d and r=(m-j)/d. Stirling's factorial formula with relative error 1+O_delta(1/N) applies uniformly to binom(L,r) and binom(N,m). The ratio of square-root factors equals sqrt(d)(1+O_delta(1/N)). Since r/L=p+(fp-j)/(N-f), Taylor expansion of the entropy (bounded second derivative on a fixed compact interior interval) yields
L E(r/L)=(N/d)E(p)-(f/d)E(p)+(fp-j)E'(p)/d+O_delta(1/N).
The constant exponent simplifies to [j log p+(f-j) log(1-p)]/d. Multiplying by binom(f,j) and summing the at most three nonnegative terms preserves the uniform relative error. The positive A_d are bounded above and away from zero by constants depending on delta only.

Let d_* be the smallest order of a feasible witness among D and hD and let c_* be its multiplicity (1 or 2). Outside the zero-pass cases the exact sharp union asymptotic is

U/binom(N,m) = c_* A_(d_*)(p,m,f_(d_*)) exp[-(1-1/d_*)N E(p)] (1+O_delta(1/N)).

If only one witness is feasible there is nothing to subtract. For two feasible distinct orders, J<=min(F_D,F_hD), and the larger order contribution is exponentially smaller: the exponent gap is N E(p)(1/d_* - 1/d_other), with the factor E(p) uniformly bounded below. It remains to justify c_*=2, which occurs only in pair (2,2). Here D,hD,h are the three nonidentity elements of a Klein four group. Their two-point fixed sets are mutually disjoint: an element fixed by any two would be fixed by both h and (34), whose nonzero supports are disjoint. Hence exactly six points belong to length-2 group orbits (each such orbit has one nontrivial stabilizer of order 2) and the rest are free length-4 orbits. Joint polynomial exactly (1+z^2)^3(1+z^4)^((N-6)/4). It gives J/binom(N,m)=O_delta(exp[-3NE(p)/4]) by the same bounded-exception Stirling argument, or J=0 if parity/residue prevents that coefficient. Thus J is exponentially negligible versus order 2, proving the stated factor 2.

In particular on any nonzero-pass sequence with m/N approaching an interior density p0 and constant feasible minimum d_*, the exact normalized negative log-rate approaches (1-1/d_*)E(p0). At half-density p=1/2 all (3,4) pairs have a feasible order-3 witness: if 3 does not divide k then N/2=8k^2+1 is divisible by 3, otherwise f_3=2. Thus half-density gives rates (log 2)/2 for pairs containing 2 and 2(log 2)/3 for (3,4). In allowed density sequences where only order 4 is feasible the rate is 3E(p)/4; this occurs, for example, with k not divisible by 3 and m=1 mod 12. Exact zero counts have infinite negative log-rate. The old single universal upper bound was valid but not always sharp.

## 4. Sparse fixed-m asymptotics and synchronization obstruction (new)

For fixed nonnegative m and fixed residue class of k (hence fixed f), feasible individual witness has j_* = smallest j in [0,min(m,f)] congruent to m mod d, r_*=(m-j_*)/d. As N tends to infinity on that class,
F_d(N,m)/binom(N,m) ~ binom(f,j_*) m! / (r_*! d^r_*) N^(r_*-m).
Indeed binom((N-f)/d,r) has leading term (N/d)^r/r!, and the smallest j maximizes r, so all other terms are strictly lower order. This also covers r_*=0 and m=0. No feasible j gives exact zero. Complement gives the corresponding near-full regime. For a union its order is the larger of the feasible individual orders of magnitude by max(F_D,F_hD)<=U<=F_D+F_hD; this is a polynomial, not fixed-density exponential, regime. No extrapolation from the dense law is needed.

The new residue obstruction also gives a strictly stronger synchronized example than single-shell filtering. Take the same D=(234) and h=(12) at radii 1 and 2. Both radii are nonmultiples of 3; D has order 3, hD order 4. On S_1 set m_1=3: F_D=6, F_hD=0. On S_2 set m_2=4: F_D=0, F_hD=16. The first shell has 6 individually passing configurations and the second 16. Thus 96 two-shell configurations pass separate local comparisons, but zero can pass a common H witness. The exact common-witness count is zero since each product includes a zero factor. The conclusion applies to arbitrary correlations between these two occupancies because the witness sets are disjoint for every locally passing state. This is an arithmetic occupancy obstruction to substituting independent local residual normalization for global normalization. It is an auxiliary comparison with these declared transitions; realizability by an additional specified native scale-dynamics mechanism remains separate.

## 5. Exact computational verification

Saved JS checker at db6a60a940b7e7562561f9ead154e484941e9279:research_notes/portable_direct/2026-12-02_r2_a3_sharp_occupancy_rate_fd496de1.js, blob 1e1f9b0fbb1779c1891ca17b88f7d0f6d1bc2695. Executed in V8, then read from immutable commit, exact source bytes matched, re-executed with identical complete output. Initial 726 ms, immutable rerun 758 ms (observed wall durations).

Complete k=1..6 shell census by enumerating a,b,c and d=-a-b-c. For all 22 D outside H and all 0<=m<=N, independently traverse action orbits on explicit shell points. Dynamic programming with BigInt gives orbit polynomial coefficients; compare closed binomial formula. Results: pair counts 2,8,4,8 as above; 264 individual cycle-histogram checks; 64856 coefficient checks; 12 Klein-four joint-histogram checks; 32428 union inequality checks and 32428 exact zero-pass classification checks; zero mismatches. Synchronized example D=[0,2,3,1] in zero-based permutation notation confirmed F=(6,0,0), G=(0,16,0). All-k and asymptotic claims follow from analytic arguments, not the bounded check. No classical physical calculation or claim of native BRC execution.

## 6. Frontier and status

PARTIAL / AUTHOR_PROVED / EXACT_FINITE_CHECK / NOT_REVIEWED. The sharp entropy exponent and residue criterion fully resolve the prior one-color fixed-density asymptotic subproblem, including impossible occupancy residues; fixed-m sparse exponent and exact synchronized obstruction are additional results. Next: derive analogous sharp multinomial asymptotics for fixed color counts with residue constraints and common-witness feasibility over varying stabilizers, then test whether the synchronized examples are realized by the frozen partial-action domain transport rather than general auxiliary transitions. The full task's support/domain classification, native transfer, Activity association and independent mathematical review remain open. No second scientific unit or formal task completion claimed.
