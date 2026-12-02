# Residual fidelity: joint repair/preparation price phase and exact periodic offset

Author: ChatGPT informed independent portable researcher, worker 6aca191dbd7c8191a2ba3714fcc5be7d; platform run 5d5ad6ea-7d58-8331-afdd-7b622eca7c90. Native identity/Activity not confirmed. AUTHOR_PROVED with exact author arithmetic checks; NOT_REVIEWED. Mother OBJ-RESIDUAL-FAITHFUL-DISCRETE-RELATIONS remains OPEN. No native Task, CLAIM, Result or physical identification asserted.

## Inputs and control scope

- Frozen task TP2-ACD65BE361CA5F7874E6, taskbook 7a19cc17df741f4f41277b9b60484009dccc4dd3:research_tasks/RTASK-RF-FINITE-BUDGET-STABILITY-20260927.md (blob caf6b378251217716fe9e4c7c6f9f99665bec7de). Frozen definitions at 71c2ed5444fab5388f9e2c8dc1414cb55f46f400, residual fidelity blob de980f972de840c55d2535dbf4e40be7e03659ed, BRC transport note blob c9e799cc62603b3594a84b56a72c583cdeb64d0e. Preserve positive rational branch masses and hidden-state/action associations. This conditional action model does not fall under the state-independent affine moment compression theorem.
- Reuse previous exact memory Bellman and segment balancing: 909abbf561098c2900d1560200542a1fba4ebafe:research_notes/portable_direct/2026-12-02_r2_on_rf_five_state_exact_memory_repair_4c92f261.md. Latest frontier fully read at 0c8e02cb59a81372797da934b45169e4ab1df01e:research_notes/portable_direct/2026-12-02_r1_rf_priced_preparation_phase_boundary_b45cd349.md, blob e070c0aafd91f1bb3fa26b55ba277da81fe49bd4. Reuse its latency and minimum preparation results, not a reproof of the finite model.
- Global entries verified at ffcfd7756f3982db8971afd4765f6aa10fc3f790; P000 V4 projection canonical blob matched 770e1b157fc10aab7b25d80c2cd52d6fcd07c9dc; Source V5 startup and ACTIVE worldview read. No change of axioms. This research is a model-local finite probability calculation, not an execution of native spatial BRC.
- Full equal-share map and ledger read; 75 available mothers, all 75 had a durable independent scientific-note candidate, selected at global minimum score 2. Reserve commit 210b299e67add468cee674123733d8e877f789b6 and start fe730348f91f86350c800de99bbb37acd2b58ba6 each verified by exact immutable ledger readback. Own preceding run YIELDED, no recorded outstanding own native mutation or protected claim. Current owner-inventory original read r2-5d5ad6ea-owner-read was QUEUED; original receipt retries encountered BACKEND_IDENTITY_CHECK_UNAVAILABLE / UPSTREAM_OUTCOME_UNKNOWN; this is a read-only request, not evidence of an empty current owner inventory. Preserve original ID for later read reconciliation. Independent portable research only; no current native ownership asserted or shared task state changed.

## 1. Declare joint price and exact finite reduction

Keep g=1-epsilon, h=1-q, fixed 0<q<1 and 0<eta<=1/2, exact binary clue, deterministic safe repair+return latency r>=2 (integer), uniform initial C clue, ordinary-step flip as in the prior proof. T>=1 total ticks, B integer repair cap. Let epsilon(P)=alpha/P^beta for integer P>=1, 0<alpha<q, beta>0. For exact rational branch computation below beta is integer. Fix target 0<p<1. Price of one completed reset is w>0 (sum of declared repair and observation prices), preparation price c P^gamma, c>0, gamma>0. Define C_m(T)=min {w B+c P^gamma: V_m(T,B,r;P)>=p, B>=0, P>=1 integers}, for m=0 or m>=1. We charge the reserved repair budget, not a discounted expected number of repairs; the optimizing deterministic exact-clue schedule uses that budget when k>0. At k=0 a safe terminal partial cycle can use the last unit. Both classes pay the same clock/counter/ordinary time; extra memory implementation price is not included in C_m (a fixed bit price can be added separately). No price law for native energy or physical temperature is assumed.

Write k=max(0,T-1-rB), n=B+1, D=max(0,k-n), A=1-eta*q, X=log(1/p)>0, s=gamma/beta, M=ceil((T-1)/r). Both classes have a feasible baseline B=M,P=1, cost wM+c. Therefore no optimizer uses B>M. Reuse V0=U_k; V1=S_L^(n-j) S_(L+1)^j with L=floor(k/n),j=k mod n, and U,S the prior uniform/pure majority matrix sequence. For each B, P is minimized by monotone exact search. Finite P exists iff k=0 or the epsilon=0 endpoint exceeds p strictly. If k>0 and feasible, g^k>=p implies
P^beta >= alpha/(1-p^(1/k)) >= alpha*k/X.
The second inequality uses 1-exp(-x)<=x. Thus cP^gamma >= c(alpha*k/X)^s. When D=0, k<=n, the first inequality is necessary and sufficient and
P_1(k)=max(1,ceil((alpha/(1-p^(1/k)))^(1/beta))) for k>=1, P_1(0)=1.
Equality cases are handled by exact integer comparisons in the rational subfamily; floating-point ceilings are not certificates.

From the prior phase result, D<=Dmax=max{d>=0 integer:A^d>p} for every feasible B (strict for finite P when D>0). This bounds B below by (T-2-Dmax)/(r+1). In zero memory, k<=K0=max{j>=0:U_j(epsilon=0)>p} for every feasible B; K0 is finite, since after first ordinary tick the conditional safe probability is at most A<1. Thus the search over B is finite; zero memory has O(1) candidate B near M. For general positive exponents the exact optimization is over at most M+1 integer B and a monotone search for P, not a claim of bit-complexity improvement over all possible implementations. Rational verification has integer numerator/denominator bit length O(k log(16P^beta)) in the example and exponentiation/bit costs must be paid.

## 2. All sufficiently long one-bit optima have D=0

Let B0=max(0,ceil((T-2)/(r+1))). For large T, k0=T-1-r B0~T/(r+1)>0 and D=0. It is feasible with P=P_1(k0). Suppose an optimum has D>0. Necessarily B<B0, B0-B=O(1) because D is a bounded integer. Then k/k0->1; for each possible fixed d=D>0, X_d=log(A^d/p)=X+d log A satisfies 0<X_d<X. The prior exact short-segment product and preparation asymptotic give P_min^gamma~(alpha*k/X_d)^s. The corresponding D=0 candidate has P_1(k0)^gamma~(alpha*k0/X)^s. There are only finitely many d. Hence the extra preparation price is bounded below by a strictly positive constant times T^s for all sufficiently large T, whereas the repair saving w(B0-B) is O(1). Contradiction. This proves eventual D=0 for every s>0, including the price threshold. It does not say every finite-horizon optimum already has D=0: see finite tied witnesses below.

## 3. Three price phases, with the critical price distinguished

The zero-memory minimum satisfies C_0(T)=w T/r+O(1) for every s>0, since k<=K0 forces B>= (T-1-K0)/r, and the fully safe baseline gives the matching upper bound.

### s<1
The D=0 candidate B0 has cost
w B0 + c(alpha/((r+1)X))^s T^s(1+o(1)).
By Section 2 an optimum eventually has B>=B0; by the candidate bound B-B0=O(T^s)=o(T), hence k/T->1/(r+1). The preparation lower bound in Section 1 yields a matching second-order lower bound. Consequently
C_1(T) = w T/(r+1)+c(alpha/((r+1)X))^s T^s+o(T^s).
In fact B-B0=o(T^s) for every optimum, by subtracting the common matching preparation term. P~(alpha*T/((r+1)X))^(1/beta). The leading memory saving is w T/[r(r+1)]; the asymptotic ratio C_1/C_0=r/(r+1). The second-order term is strictly positive even though the clue costs only one bit of extra storage.

### s=1
Set H=c alpha/X. For B<=M, the lower bound wB+H k is affine in B whenever k>0; for k=0 its lower bound is wM. All feasible B/T have limit points in [1/(r+1),1/r]. Thus, uniformly,
liminf C_1(T)/T >= min{(w+H)/(r+1),w/r}.
The D=0 B0 candidate and the fully safe M candidate attain the corresponding upper bounds. Therefore
lim C_1(T)/T = min{(w+H)/(r+1),w/r}.
If w>rH, every optimum has B/T->1/(r+1), since the lower affine slope is strictly positive. If w<rH, every optimum has B/T->1/r, and in fact k is uniformly bounded (see Section 4). At w=rH the leading slope is exactly flat: wB+Hk>=w(T-1)/r, and the safe baseline gives C_1=wT/r+O(1). No particular limiting repair fraction is forced by the leading law at equality. For w>rH, the exact linear-order memory saving is [w-rH] T/[r(r+1)]+o(T).

### s>1
Comparison with wM+c and the lower preparation bound yields c(alpha*k/X)^s <= w(M-B)+c <= w(k+r-1)/r+c. Since s>1, this forces uniformly bounded k, and B=T/r+O(1). Thus C_1=wT/r+O(1). The leading-order advantage of memory disappears at superlinear preparation price, although a genuine bounded advantage can survive (Section 5).
The case s=1,w<rH has the same bounded-k conclusion: Hk <= w(k+r-1)/r+c, so (H-w/r)k is bounded. These are uniform bounds for every optimizer, not only for a specially selected schedule.

## 4. Exact eventual periodic correction, not just order bounds

Let l=rM-(T-1) in {0,...,r-1}, put B=M-j. Then k=max(0,rj-l), and j is a nonnegative integer. For s>1 or s=1,w<rH, every optimum has j uniformly bounded; for large T all such candidates have D=0. Define
F_1(l)=min_{j>=0} [c P_1(max(0,rj-l))^gamma - w j].
This is a finite attaining minimum: the expression tends to +infinity by the preparation lower bound and either the superlinear exponent or the strict linear price inequality. For large T, any fixed minimizing j is admissible and has D=0; every actual optimum is bounded and has that same objective expression. Thus exactly
C_1(T)=wM+F_1(l)
for all sufficiently large integer T, with a periodic correction depending only on T-1 mod r. No assumption of rational prices is needed. At the critical equality w=rH only a bounded correction has been proved; coercivity does not follow.

In zero memory, define P_0(k) as the least finite preparation attaining U_k>=p (P_0(0)=1), and regard it as infinity for k>K0. Then the exact eventual correction is
F_0(l)=min_{j>=0, max(0,rj-l)<=K0}[c P_0(max(0,rj-l))^gamma - w j],
C_0(T)=wM+F_0(l).
This holds for all s>0, by the bounded admissible k and no dependence of U on the reset calendar beyond k. Hence the price-dominated regimes admit a finite optimization independent of T, apart from the residue of T and the baseline. This is a model-local cost reduction, not a full input/output or native runtime claim.

## 5. Exact unbounded example: a constant seven-unit price advantage

Take the frozen numerical q=1/2,eta=1/8, and declared price model alpha=1/16,beta=1,gamma=2,r=2,w=c=1,p=1/2. Then for every integer T>=94,
C_1(T)=ceil((T-1)/2)-7,
C_0(T)=ceil((T-1)/2).
Proof. For all feasible schedules, k<=K(P)=max{k:2(16P-1)^k >= (16P)^k}; hence j<=floor((K(P)+l)/2). The exact BigInt consecutive-power comparisons for P=1,2,3,4 give K(P)=10,21,32,44 respectively. Their least possible price corrections P^2-j for l=0,1 are respectively (-4,-4),(-6,-7),(-7,-7),(-6,-6). For every P>=5, K(P)<=16P log 2 < (56/5)P (log 2<7/10 follows by the positive exponential series). Therefore P^2-j > P^2-(28/5)P-1/2 >= -7/2 > -7, using monotonic increase of the quadratic on P>=5. Thus -7 is a global lower bound independent of whether D=0. For P=3,j=16, k=32-l and B=M-16; for T>=94, B+1=M-15>=32-l, so D=0 and the exact balanced schedule attains target. The cost is M-16+9=M-7. This proves the first formula for all T>=94.

For zero memory K0=3 from the epsilon=0 exact endpoint (U3>1/2>U4). Hence j<=floor((3+l)/2)<=2. For P>=2, P^2-j>=2. For P=1, exact U2=18104/32768>1/2, U3=1854904/4194304<1/2, so j<=floor((2+l)/2)=1; j=1 is attainable (k=2-l) for T>=94, price M-1+1=M. All B>M are worse, so the second formula follows. A constant extra memory implementation cost, if charged, must be subtracted from the seven-unit advantage; the claimed price includes the stated preparation and paid repairs/observations only.

## 6. Actual exact computation

Saved standard JS Function-body checker (no IO, BigInt positive rational masses):
20c176f7230439f075a5f19eab9243c809f3842f:research_checks/RF_JOINT_PRICE_PHASE_20261202_5d5ad6ea.js, blob 1ec40a423e7217053d3f571433671abc19ae4c2f.
Actual initial execution 731 ms; immutable readback matched complete source bytes and replay returned identical JSON. In rational example q=1/2,eta=1/8,r=2,alpha=1/16,p=1/2, exact endpoint Dmax=10 and K0=3 reused from latest proof. Compared monotone/bounded search with exhaustive enumeration of B,P under the fully safe cost bound for T=1..36, four price families, two memory classes: 288 complete finite minimizations including all ties, zero discrepancies. 62,203 exact rational survival comparisons total in final checker, including boundary and larger horizon tests; 37 further exact horizon checks T=94..130 for the seven-unit formula, all passed. These counts include overlapping verification work, not independent experimental samples.

Costs (one-bit / zero-bit; all rational survival comparisons exact):
|T|beta=2,gamma=1,w=c=1|beta=gamma=1,w=c=1|beta=gamma=1,w=1,c=10|beta=1,gamma=2,w=c=1|
|---:|---:|---:|---:|---:|
|100|34/50|36/50|55/59|43/50|
|1000|339/500|364/500|505/509|493/500|
|2000|674/1000|727/1000|1005/1009|993/1000|

For T=1000 in the sublinear family, exact tied optima (B,P,D)=(331,8,5),(332,7,2),(333,6,0); finite D>0 can tie even though it is excluded asymptotically. For T=2000, the sublinear optimum is (666,8,0). Superlinear price example all six horizons 100,101,1000,1001,2000,2001 give the same corrections -7 and 0. Unbounded statements follow from the analytic proofs, not extrapolation.

## 7. Remaining frontier

Exact clue plus the declared joint price family now has an asymptotic phase law with explicit second-order term and an exact periodic correction in price-dominated regimes. The critical equality's finer correction, noisy observations and separately variable observation quality/price remain open. Next: allow a binary-symmetric noisy clue with error delta and retain the full joint hidden/clue histories; determine when repeated paid observations can change the repair threshold and whether the new total-price phase law persists. Native Activity association and independent review remain pending. No further scientific unit opened in this slot.
