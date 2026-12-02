# Slow structure: label-orthogonal return defect and certified tail mass

Date: 2026-12-02. Researcher EM-DIRECT-0C386E, Activity RA-B82240E8488EF5A1DA5186C4. Mother PO-SLOWSTRUCT-COHERENT-COMPRESSION-6F6B1C93. PORTABLE / SYMBOLIC_PARTIAL / NOT_REVIEWED. This is an extension of the frozen source-bound typed two-arm observer, not an independent review disposition, a new formal Task/CLAIM, or a native execution receipt.

## Frozen inputs and scope
- Taskbook: 7a19cc17df741f4f41277b9b60484009dccc4dd3:research_tasks/RS-SLOWSTRUCT-RETURN-DEFECT-AUDIT-20260930.md (blob aeb1c7f0cdbf65fe9023352639bf80ea6432be41).
- Publication: 7a19cc17df741f4f41277b9b60484009dccc4dd3:research_task_records/RS-SLOWSTRUCT-RETURN-DEFECT-AUDIT-20260930/TP2-F010A0E21830942C176B.json.
- Original equations (1)-(4), pairing and restricted query: ce048414104a0ae74a7924bc6bf936752129a9ba:research_notes/direct_followups/20260929_slow_return_defect_6f6b1c93.md (blob 7f84edb442a5fa9a731b31581bafda8bd8386646).
- Machine frontier: e7555422469f19a3c5765212dc3f37f559c3477e:research_notes/direct_followups/20260929_slow_return_defect_frontier_6f6b1c93.json (blob 7495d793344a1ff8ac2d4a6307cd3f82179c0e27).
- Two-carry: 051a57aa522aa464ddf27cd27a87e47056e4d16b:research_notes/direct_followups/20260927_slow_carry_filter_6f6b1c93.md (blob 8585046ae688e42fcb9adcb47a6fd54ef307e).
- Full two-arm interface: 951cc16cb09635fae9f93230d96030fdaa2035b3:research_notes/directed_recovery/20260927_C6438C/qft_row_queries/gram_research/SINGLE_WALKER_QUERY_REDUCTION.md (blob d1aadae0987d8283fb35615a46013a6fd0eb16e4).
All calculations here are symbolic inequalities on the existing typed direct-sum carrier. No classical reference simulation or newly invented propagator, no dimension reduction, no new modular or BRC execution. Preserve P000, ACTUAL_TYPED_BRC_ONLY and the full native coordinate dimension (61 unless an admitted reduction covers the actual history). Old author tests (217 checks, 1801 BRC calls) are inherited reports, not rerun; original Drive evidence package not retrieved in this slot.

## 1. Refined certificate for nonzero anti-return defects

Let L=2^m; alpha(e)=B_0^(e_0)...B_(m-1)^(e_(m-1))u with the original ordered orthogonal B_k and unit u. Let X_e embed alpha(e) in the orthogonal work-label summand c^e; v=L^-1 sum_{e=0}^{L-1} X_e. Fix 0<R<L and REQUIRE separately certified c^R=1. In the proof only, write s=ord_N(c), hence s|R. The algorithm need not be supplied s.

Use the original pairing: L=2qR+ell, 0<=ell<2R, r=max(0,ell-R). Pair starts M consist of intervals [2jR,2jR+R) for 0<=j<q plus [2qR,2qR+r). P=|M|=qR+r. Unpaired tail is [a,a+B), a=2qR+r, B=min(ell,2R-ell). Define w=L^-1 sum_{e=a}^{a+B-1} X_e, delta_f=alpha(f)+alpha(f+R) for f in M, D_M=sum_{f in M}||delta_f||^2. The original nonnegative all-pair defect Delta_R=2(L-R)+2J(R,I) obeys D_M<=Delta_R.

For each actual label z, let M_z={f in M:c^f=z}, n_z=|M_z|, D_z=sum_{f in M_z}||delta_f||^2. Orthogonality of distinct work-label summands yields the EXACT equality
L^2 ||v-w||^2 = sum_z ||sum_{f in M_z}delta_f||^2.
Apply vector Cauchy-Schwarz inside each summand, not across labels:
L^2 ||v-w||^2 <= sum_z n_z D_z <= K D_M <= K Delta_R,
where K=max_z n_z.

Every complete R-block of starts contains exactly R/s of each label because s|R; its starting exponent is divisible by s. The last r-block contains at most ceil(r/s), and that maximum is attained (if r=0 the complete blocks suffice; P>0 since R<L). Thus
K=qR/s+ceil(r/s)=ceil(P/s).
This strictly improves the coefficient P when ceil(P/s)<P; if s=1 it reduces to the original bound. No approximate scalar cancellation between different work labels is permitted. The inequality using D_M is sharp over unconstrained unit per-address vectors when r=0 or s|r: all vectors equal to u give equal multiplicities K and aligned pair residuals within each label. This is an abstract typed-carrier sharpness statement, not a claim about reachability of a native history.

## 2. A norm certificate using singleton labels, without unknown order as algorithm input

Suppose a separate exact modular certificate supplies d with 1<=d<=s. Then K<=ceil(P/d)=K_d. A consecutive tail of B addresses has B singleton labels when B<=s, exactly 2s-B singleton labels when s<B<2s, and no singleton when B>=2s. A singleton work-label has one unit vector and contributes exactly 1/L^2 to ||w||^2; all other labels contribute nonnegative norm squares independently. Hence
T_d=max(0,min(B,2d-B)),    ||w||^2 >= T_d/L^2.
Monotonicity in d justifies substitution of the certified lower bound. If d>=B>0 then all tail labels are distinct and ||w||^2=B/L^2 exactly. For B=0 the retained vector is zero, so the normalized instrument cannot be initialized from it. For T_d=0 this particular certificate is inconclusive: do not assert nonzero mass or reject the history. At s<B<2s the singleton bound is sharp for unconstrained unit-vector assignments, choosing opposite vectors on each double label; no reachability asserted.

A sufficient d-certificate requires only an exact typed modular return test and suitable nonreturn tests, not an oracle for the unknown order. For example, if a prime power p^a is certified exact in R and c^(R/p)!=1, then p^a|s: otherwise s divides R/p, a contradiction. Combining certified powers of distinct primes gives d equal to their product, which divides s. Alternatively verified nonreturn for 1<=j<d proves s>=d. Both routes are conditional: integer factorization of R, primality/valuation evidence, actual modular test and discovery costs must be counted. No such tests executed in this slot; no new source-specific modular premise is established.

## 3. Whole-future readout bound

Use original (3) for the same complete future instrument (including adaptive operations with the same history-conditioned schedule), v,w nonzero. The pure-state trace-distance bound follows by projecting onto the orthogonal complement of v or w and dividing by the corresponding norm; maximum denominator is valid because both inequalities hold. With T_d>0, we obtain
TV_future <= min(1,sqrt(K_d Delta_R/T_d)).
For 0<=epsilon<1, a fully squared sufficient condition is
K_d Delta_R <= epsilon^2 T_d.
This also guarantees v!=0 even without separately assuming a positive parent, since ||v-w||<=epsilon ||w||<||w||. In the collision-free-tail regime T_d=B, eliminating the extra retained-mass query. The condition is local to one compression of a fixed history: no uniform postselection guarantee or repeated-compression theorem follows without separate error accounting. Exact cancellation with B=0 instead gives v=0; nonzero defect plus B=0 does not permit a normalized zero-tail approximation.

Only the original two-carry J(R,I) query is needed for the internal defect scalar; K_d and T_d are exact integer bookkeeping of the certified modulus labels and original pair/tail counts. Computing D_M or sum n_z D_z directly could strengthen the certificate further, but their efficient implementation is not claimed. In particular a predicate for the alternating R-block starts may itself be expensive. This proof does not reduce the cost of finding R or d, constructing real history words, or the full Shor trajectory.

## 4. Audit boundaries and next problem

Original (1) is the unit-norm expansion and all-summands nonnegativity; (2) is valid but can be sharpened as above; (3) is valid for the common complete instrument and positive norms; (4) is conditional on a genuine lower mass bound, now supplied under T_d>0. The carry order/terminal no-overflow requirements remain exactly those of the fixed predecessor; no new execution or independent audit acceptance claimed. Global active-owner as-of query r1-93d33aa1-current-active-owners SUCCEEDED, inventory as of 00:04:38.575666Z, 552 tasks, no LEASED entry in that snapshot; not authority for a write to a formal task. This portable note changes no Task, owner, Result, or P000.

Next: find actual typed modular return and certified lower-order examples from the pinned feedback bank, compare certificate costs and K_d/T_d improvements against the original P/mass-bound route, and re-evaluate the selected-start defect restriction using the actual two-carry observer. Record native input and output receipts before any claim of executable improvement. The separate parent question remains OPEN. No repeated computation of old interface experiments; no global order-finding or polynomial-time factorization claim.
