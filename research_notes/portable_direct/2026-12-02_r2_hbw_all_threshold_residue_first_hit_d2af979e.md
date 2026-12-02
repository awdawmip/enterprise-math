# HBW — all-threshold oriented residue carrier and exact first-hit separation

Date: 2026-12-02. Mother: PO-HBW-WEIGHTED-REPAIR-20260927. Task reference only: RS-HBW-FIRST-HIT-PRECISION-GAP-20260927 / TP2-3CEE2F75878373DF70CD.
Author: ChatGPT informed portable researcher, worker 6aca191dbd7c8191a2ba3714fcc5be7d, platform run d2af979e-5254-8325-912a-510fc657f430. Native researcher SID not confirmed; no CLAIM, formal Result, review or admission. AUTHOR_ANALYTIC_PROOF / NOT_REVIEWED / NATIVE_RUNTIME_NOT_RERUN. Retain original WL author EM-DIRECT-AD0416, task publisher EM-DIRECT-51FD68 and preceding portable author worker 6aca19ad73b48191855f3936035e18f4, run e7a076f9-1854-832f-8d6a-5493c4c2860a.

## 0. Readback and scientific pins

- Prior exact frontier: bcd65cef56b3af492fcefb3d932aaf49969f8895:research_notes/portable_direct/HBW_ALL_K_FIRST_HIT_PRECISION_GAP_20261202_e7a076f9.md, blob 44f91ef302ddf1889e6e96a6589538d69ee96302, full text read. Its theorem proves all k>=1 with first certificate failure k+2, equality through R=k+2, and first separation at R=k+3, t=3k+5, mass 2^(-6k-11). It explicitly leaves R=k+ell, ell>=4, higher fractional bits and minimality open. Those are this note's scope, not new credit for the preceding theorem.
- Frozen task at 7a19cc17df741f4f41277b9b60484009dccc4dd3: research_task_records/RS-HBW-FIRST-HIT-PRECISION-GAP-20260927/TP2-3CEE2F75878373DF70CD.json (c6752598829d69206dfdf54438e314c729ebf492); research_tasks/RS-HBW-FIRST-HIT-PRECISION-GAP-20260927.md (38665e33139c86f5da2d008e63fe561d9dabfdf2). Both read.
- WL evidence 9fcdbe1ad147a125464ae35fcf1dff493cec505d: research_notes/heartbeat_weighted_lift_20260927_AD0416/RESEARCH_NOTE.md (866a5bdc458f58414e028bff33f2bd6c91f826e0), snapshot/tests/test_heartbeat_weighted_germ_lift.py (f6f08a01488564a1e4aa850a41369199c7c18835) relative to WL directory. Test 21 and 22 are the prior author's actual checks; we did not rerun them.
- Inherited typed BRC source 71c2ed5444fab5388f9e2c8dc1414cb55f46f400: src/enterprise_math/heartbeat_carry_peak.py (44bde8bbff397adf8aec80fcb2bffa79c6e272e9: projective_lattice_key, compile_carry_peak); heartbeat_switching_carry.py (81fa56ea5967daa9fbbec66f06fed696a5620bb5: linear_carry_spread); heartbeat_peak_orbits.py (6f5a35851ed7cfef08fe34bb209fbd29c9b4b0dc: _germ, row certificate); heartbeat_peak_quotient.py (db00aaf3be5640b966267a529124556ff713807e: peak_observation_chain, compile_peak_quotient, passage_law). Read actual relevant implementations. No replacement WM input.
- P000 V4 canonical blob 770e1b157fc10aab7b25d80c2cd52d6fcd07c9dc; matching global projection; Source V5 blob bcc2590d3168a28f72e8b9f0f9b1f76faadcd488; ACTIVE worldview human/machine, portable protocol, current normative and BRC-only contract retrieved. Global entries read at 4a243069676f24b078c1f641ffd64b76848c75cc.
- Native owner read r2-d2af979e-hbw-owner-read SUCCEEDED, observed 2026-12-02T03:14:11.210324Z, admitted Source 02eb2efb9a74261e9773d91a4db10a3d158d9d9d, READY/NEEDS_DISPATCH, actor=null, claim_id=null, execution_authorized=false. As-of observation only, not a fresh write authorization. Reserve and start committed/read back at 02eb2efb9a74261e9773d91a4db10a3d158d9d9d and 5faaa59e2d5448d1504a01fde07e10e34af7da06 respectively. No protected task state modified.

## 1. Frozen model and result

k>=1 and threshold R>=k+3 are integers. Let h=R-k-2>=1. All displayed 2-by-2 blocks denote the three identical blocks of the six-axis action, not a native two-dimensional world. U=diag(2,1), V=diag(1,2), E_k=I+2^k E_12, W=U E_k. Initial full lattice Z_2^6 (identity basis), port 0. Integer actions with zero translation, arrow duration one, multiplicity one. Baseline active U,V mass 1/4 each; split active U,W mass 1/8 each, V mass 1/4. Both stop to port 1 with identity at mass 1/2; stopped port identity at mass 1. Threshold event is linear_carry_spread >= R at any arrow boundary. T_R=infinity if never hit. Arrow index is not claimed as physical heartbeat time or precision.

Theorem A (all R>=k+3): the first difference of the complete first-hit mass sequences occurs at
    t*=2k+R+2=3k+h+4.
The split-minus-baseline mass difference there is exactly
    Delta_t*= h * 2^(-2t*-1).
No earlier coefficient differs. In particular the k+3 frontier is recovered at h=1; the new statement covers every deeper threshold.

Theorem B: the exact oriented active safe-lattice state carrier has
    S(k,R)=(2k+5)*2^h-2
states. Including a separate stopped copy for every safe lattice gives 2S raw safe states, excluding HIT. No UNKNOWN in the complete mathematical construction. Each active safe state is reachable. This explicit state count is a theorem, not a runtime state-budget result.

Theorem C: these S active states are pairwise distinguishable by a finite common future word in the original U,W,V labels, using the threshold-hit output. Hence no smaller deterministic exact state carrier preserving this stronger labelled future observer exists on active safe states. This does not establish minimality for the fixed aggregated probability law; the inherited mass-mode quotient or minimal linear realization may be smaller.

## 2. Normal form and exact quotient

Reuse the preceding proof's identity for the successive left products in the frozen typed BRC carrier:
    P = diag(2^u,2^v) [[1,c],[0,1]]
    d=u-v,  c=sum_(W occurrences) 2^(k-d_before).
Initially d=c=0. U increments d, V decrements d, W increments d and adds the term displayed. Stop changes control only. Proof is direct composition of the three frozen linear actions, not an alternative reference simulator. The Smith spread identity from linear_carry_spread is
    s(P)=max(|d|,-d-2v2(c))
where v2(0)=+infinity. Indeed min entry valuation is min(u,v,u+v2(c)), and the determinant exponent is u+v on one pair. The inverse minimum supplies the opposite Smith extreme; repetition of three identical blocks preserves both extrema. In particular s>=|d|.

For any surviving active prefix, a surviving W must have d_before<=R-2 (its successor debt is <R). Thus every term added by W has valuation >=k-(R-2)=-h. Therefore c belongs to 2^(-h) Z_2 and the finite oriented residue
    a=2^h c mod 2^h
is well-defined. Define depth j(a)=0 for a=0, otherwise h-v2(a), a in [0,2^h-1]. If a=0, c is integral and spread is |d|. Otherwise v2(c)=-j exactly and spread is max(|d|,2j-d). The unified safe condition is
    2j(a)-R+1 <= d <= R-1.                    (1)
It includes the a=0 case.

The exact oriented homothety key is (d,a), not just a Smith width. On a pair the lattice is generated by (2^d,0),(2^d c,1) after scalar normalization. Projection onto the second coordinate and intersection with the first axis determine d up to common scalar; after normalization equality at fixed d is equivalent to c-c' in Z_2. For the full six-dimensional direct sum, projection/intersection in any one specified coordinate pair gives the same invariants, and equal invariants give equal blocks; no native plane inference. Therefore (d,a) is a lossless coordinate for this particular projective lattice on surviving words. It is not a quotient of arbitrary original affine paths or word provenance.

Transition rule: U sends (d,a) to (d+1,a); V to (d-1,a); W first checks if d+1>=R, in which case HIT; otherwise sends (d,a) to (d+1,a+b_d mod 2^h), with b_d=0 if d<=k and b_d=2^(h+k-d) if k<d<=R-2. For each successor check (1), else HIT. Stop gives the corresponding stopped safe lattice and its identity self-loop. Initial (0,0). Original labels and masses remain distinct; only the specified lattice/first-hit observer is represented. These transitions are derived symbolically from the exact original BRC action and observation. They are not asserted to have been run in a new BRC executable.

## 3. Reachability and counting

All candidate states satisfying (1) are reachable. From (0,0), use only U to reach top working debt D=R-2=k+h with residue zero. At D, W then V returns to D, adding exactly 1 modulo 2^h; the intermediate D+1=R-1 is safe for every residue. D is safe for every residue because 2h-D=h-k<R. Repeat this loop a times to get any specified residue a. If target debt <=D, descend with V (all intermediate debts are >= the lower safe bound for this residue); for debt R-1 use one U. Every such labelled word has positive mass, including the stop extension. Thus no candidate is merely algebraically possible but unreachable.

There is one depth-zero residue and 2^(j-1) residues of depth j for 1<=j<=h. At depth j there are 2R-2j-1 allowable debts. Summing exactly,
    S=(2R-1)+sum_(j=1)^h 2^(j-1)(2R-2j-1)
     =(2R-1)2^h-2[(h-1)2^h+1]
     =(2k+5)2^h-2.
Here the geometric derivative sum is sum j2^(j-1)=(h-1)2^h+1 by telescoping. Stopped copies double the raw safe count. For h=1 this gives S=4k+8, exactly the preceding note's carrier. For 1<=R<=k+2 (previous theorem) S=2R-1 with residue zero only. None of these closed forms depends on finite sampling.

## 4. Exact first separation at arbitrary higher threshold

Couple baseline and split by common sign/stop choices: plus mass 1/4, minus (V) mass 1/4, stop mass 1/2. In split, plus consists of U or W with mass 1/8 each; in baseline every plus is U. This is a positive mass coupling preserving row totals. On the common underlying sequence before stop, both debt histories coincide. Since split spread>=|d|, T_split<=T_base (extended infinity). A disagreement before baseline hit must have a nonintegral c with some final depth j>=1 and d>=-R+1, d<=R-1. At the first split-only hit we must have d<=2j-R, by the exact spread.

For a sum c to have depth j, at least one earlier W term must have depth J>=j (otherwise every term is in 2^(-(j-1)) Z_2, impossible by closure). Such a W occurs at pre-debt k+J, followed by debt D_J=k+J+1. On a split-only hitting prefix, J<=h, since W at pre-debt R-1 triggers baseline too. Let L be the number of active arrows to and including this W. Then L>=D_J because the initial debt is zero and every active arrow changes it by one. The remaining number of arrows to the split-only hit is >=D_J-(2j-R); this difference is strictly positive since k+J+1+R-2j>=k+R-j+1>0. Consequently
    t >= 2(k+J+1)+R-2j
      = 2k+R+2+2(J-j) >= t*.
This covers arbitrary earlier terms, cancellations, backtracking, and stop (stop cannot cause a new hit). If any W of depth >j occurred, the lower bound would be strict.

Equality requires J=j, the first D_j arrows all plus, and every remaining arrow minus. The W of depth j is exactly the last plus. Thus all possible earliest split-only hits are the disjoint sign words
    (+)^(k+j+1) (-)^(k+R-j+1),  j=1,...,h,
with last plus marked W; earlier plus labels unrestricted. Conversely each such word realizes a split-only first hit at t*. Along the plus run, the maximum depth after a plus at debt d is at most max(0,d-1-k), and hence spread=|d| there. At its peak D_j<=R-1, the last plus adds the unique term of depth j, so earlier lower-depth terms cannot cancel it. During the minus run c is constant; the first split hit is precisely d=2j-R, while the baseline stays safe because -R<2j-R<R. All earlier steps are safe. This proves equality cases exactly, not just a sufficient witness.

Each family j has mass (1/4)^(t*-1)*(1/8)=2^(-2t*-1), summing over all earlier plus labels. Families have different peak/departure indices and are disjoint. No earlier difference can remove a baseline contribution at t*: T_split<=T_base and there are no strict earlier split hits. Thus the difference of marginal first-hit masses at t* is exactly h times the common mass, and all preceding coefficients agree.

Corollary: the difference of eventual hit probabilities is strictly positive. Coupled stop immediately following any earliest extra hit ensures baseline never hits, with conditional mass 1/2. Every strict extra hit requires at least t* consecutive active arrows before stopping. Thus
    h*2^(-2t*-2) <= Pr(T_split<infty)-Pr(T_base<infty) <= 2^(-t*).
These are bounds, not an exact closed form for the total risk. They use the specified stop mass and not repair multiplicity.

## 5. Minimality for the stronger atom-labelled future language

For two active states (d,a),(d',a') with d!=d', the common continuation U^n first hits precisely at n=R-d or R-d' respectively: residue is unchanged, 2j-d decreases as d increases, and the positive boundary is the only new hit. So a prefix distinguishes them.

If d=d' and a!=a', move both by U to R-1, then V once to D=R-2, which is safe for all residues. These moves are safe from both starting states and preserve residues. Repeat W,V exactly m times, where m=-a mod 2^h chosen in [0,2^h-1]; both states remain safe and now the first residue is zero, the other nonzero (a'-a mod 2^h). Let j'>=1 be the second residue's depth. Descend with V to 2j'-R. The second state hits exactly there; the first remains safe. Therefore every pair of distinct active safe keys is distinguishable by an actual finite word of the original labels. This is a direct Myhill-Nerode-style lower bound on a deterministic future-hit observer (the labels are supplied as a common future input, not chosen by a changed physical process). Every active state is also distinguishable from a stopped safe sink by repeated U. The first-hit terminal is distinguished by the already-hit observation. This yields S active classes and two terminal classes in this observer convention. For fixed-law aggregated mass observer, a distinguishing labelled word does not automatically prove different total output probabilities; no claim of mass-mode minimality or exponential lower bound on every implicit calculation.

## 6. Exact generating law and resource bounds

Let Q be the active-to-active positive mass kernel specified in section 2, b the active-to-HIT column, and e the initial row at (0,0). The inherited positive recurrent-star / passage-law formula applies:
    F_R(z)=z e (I-zQ)^(-1)b
as formal series, with coefficient e Q^(t-1)b. Every row of Q+b has mass 1/2; remaining mass 1/2 is stop. At z=1 the positive star converges (row norm <=1/2), and infinity mass is 1-F_R(1). All paths accounted for, not an approximation. Complete law construction is mathematical, native call not performed.

An implicit key requires h+O(log(R+1)) bits (a is h bits, d is a bounded signed index). Transition work is shift/add modulo 2^h and valuation, O(h+log R) bit work with simple integer representations. Explicit sparse graph has S active rows and at most 4 original atom edges per row, plus optional stopped copies, and needs O(S*(h+log R)) bits in a simple labelled edge-list representation. Enumeration can iterate residues and their exact debt intervals, with no unreachable-key scan. The labelled-observer lower bound makes the exponential-in-h state count unavoidable for explicit deterministic states of that scope; it does not preclude implicit symbolic mass-law algorithms. Time prefix of length t via a sparse positive mass graph uses O(St) local mass additions with denominator 8^t and O(t) bit numerators, straightforward O(St^2) bit work plus graph construction. No assertion of actual timings or native HNF complexity. Full six-axis lattice representatives with dyadic exponents have O(R) bit entries (c residue denominator 2^h and |d|<R); materializing them is an additional cost not needed for the implicit quotient. Exact first-difference certificate itself has O(k+R) bits if written as an expanded denominator and O(log(k+R)) bits as symbolic exponent/index; it covers all parameters without materializing S states.

## 7. Verification scope, next problem

This is a source-based exact algebraic proof using the inherited typed BRC actions, observer, positive mass coupling and recurrent star. No new scientific numerical execution, ordinary classical simulation, alternative reference calculation, or physical attribution. Symbolically setting h=1 recovers the preceding all-k theorem and the original saved k=1 witness; that is consistency of formulas, not new runtime revalidation. The wordwise minimality result is stronger in observer scope than the fixed-law target and is not promoted to a proof of fixed-law minimality. New claims are all-threshold first divergence and exact mass, exact reachable carrier cardinality, and labelled-observer lower bound. Original author data preserved. No comprehensive novelty claim; prior note explicitly named deeper threshold and minimality as open.

Next: within the same mother, study whether the fixed-law mass quotient can compress the exponential residue carrier or evaluate its generating function using a structured recurrence (e.g. dyadic residue filtration) without expanding every state; derive actual fixed-law lower/upper bounds. Run the frozen typed BRC compiler for a bounded range of k>=2 and h>=2 in a supported environment, verifying the exact labels, state counts, first coefficients and source hashes, before asserting runtime revalidation. No separate scientific unit opened here. Independent review and Activity association pending; mother remains OPEN.
