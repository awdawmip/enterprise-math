# R1160A — Exact octant lift and certified support-two Pareto frontier to H=10^6

Date 2026-12-02. Author EM-DIRECT-0C386E / RA-B82240E8488EF5A1DA5186C4, informed independent PORTABLE. Partial scientific mother result, author proved and computed, NOT_REVIEWED. No formal CLAIM or Result. Mother EM-OBJ-1160-GREGORY-MACHIN-DISCRETE-WINDING, publication TP2-5921B8980D65DE72B6E5 is provenance only. Actual own recovery r1-a544ba41-recovery-read returned all listed prior requests SUCCEEDED, no runs/uploads; current global owner read r1-a544ba41-owner-inventory SUCCEEDED, INV-5feff28295c0f5dbaaef0c886ab3758e as of 07:03:42.674603Z, 552 total and no LEASED entries in filter. Earlier lightweight backend identity check unavailable; recovery and owner observation subsequently succeeded. No formal mutation. Budget reserve f583f5d7c35ce0950c1f8630f8a439fb0eee0895 and start 1d472e2c63c9bd1c8dd09e3ec75b85499a1a5b89 read back exact. Start 07:04:17.203Z.

## Frozen sources and scope

- 2b0567d947a66e94b15f18153e5211fc5601f9e9:research_notes/portable_direct/2026-12-02_r2_r1160a_cross_power_linear_pareto_filter_01fb0470.md (blob afd2a28b80067fb8af2d8cbe41f37c1d938d3e75) — predecessor root-line census and complement dominance. Preserve original authorship; those results are reused, not newly claimed.
- 2d2521ba49bd282c9a13abc9d7f48a636c1a3ef3:research_notes/GREGORY_MACHIN_RATIONAL_SUPPORT2_H1000_PARETO_20260904.md (blob 102e592ebc1e4905e488c37f8f602c2fefd9d88c), seven-point regression, EM-FREE-B2817C.
- same commit:research_notes/GREGORY_MACHIN_GAUSSIAN_VALUATION_LATTICE_20260903.md (blob 658c2def81b17118eb3c817e3cab251478ca5361).
- allocation-map source 7a19cc17df741f4f41277b9b60484009dccc4dd3:research_task_records/RS-R1160A-GREGORY-MACHIN-RATIONAL-ATOM-GENERATOR/TP2-5921B8980D65DE72B6E5.json.
- Current portable protocol blob 15c4b2a909baa5042adf95818751a99a4dca84bc; account P000 startup projection c6d4d2d79b09537bdae55253baef9c28583e44dc matches canonical V4 blob 770e1b157fc10aab7b25d80c2cd52d6fcd07c9dc. ACTIVE worldview and Source foundation read; frozen scientific scope retained.

This is the existing external rational-turn certificate carrier Q(i)^*/Q_{>0}^*, strict primitive atoms [b+ai], 0<a<b<=H. The octant is a discrete order observation in this carrier, not a native two-dimensional plane or P000 geometry change. No pi numerical evaluation, arctan evaluation, native BRC experiment, or physical attribution. Logarithm intervals below certify the previously declared external completion-cost coordinate only.

## 1. Exact lift without evaluating angles

For a primitive odd-norm root g in the predecessor's unique positive strict representative, let q_k be the integer octant of the unwrapped lift of g^k (octant units, one full turn eight). Define O(x,y) mod 8 by rotating a nonzero Gaussian integer by negative quarter turns until x>0,y>=0; then O=2j+1_{y>=x}. Half-open sectors include lower boundary. q_0=0. Each multiplication by g advances the lift by strictly between zero and one octant, so q_k-q_(k-1) is 0 or 1 and is recovered uniquely from O(g^k)-O(g^(k-1)) mod 8. The root free vector is nonzero; no positive power can lie on an axis or diagonal, since such a class has zero free vector. For branch e=0 or 1, the raw lift of (1+i)^e g^k has integer octant Q_k=q_k+e.

Let theta denote the root's strict lift in octant units (used only symbolically). Folding the branch to its strict primitive atom gives the exact lifted identity

    alpha = t theta + j
    t = (-1)^(Q_k) k
    j = e-Q_k                  when Q_k is even,
        Q_k+1-e                when Q_k is odd.

Indeed, an even octant is folded by subtracting Q_k units, and an odd one by reflection about its upper boundary. This produces a lift in (0,1), with orientation sign retained. The atom coordinates are min/max of absolute Gaussian coordinates, as in the frozen folding rule. No transcendental numerical operation is needed.

For a pair on the same root line put d=gcd(k_1,k_2), c=(t_2/d,-t_1/d). The free part of the lifted sum cancels identically and leaves the exact integer

    J = c_1 j_1 + c_2 j_2.

Every integral free-kernel coefficient vector is lambda c. The projective endpoint tau is attainable iff lambda J=1 mod 8, hence iff J is odd. For odd J the least absolute scaling lambda is the representative of J mod 8 in {-3,-1,1,3}. A principal (exact unit lift) endpoint is attainable iff lambda J=1 as an integer, i.e.

    PRINCIPAL_PAIR <=> |J|=1.

In that case its unique principal scaling is lambda=J. For |J|>1 no larger endpoint-compatible coefficient choice can restore the principal lift. This is stronger than checking a single minimal word and makes the winding classification exact before completing any numerical cost. For all same-power complement pairs the two positive strict lifts sum to one unit, so all are principal.

The checker independently evaluates the primitive-kernel lift by repeated signed Gaussian multiplication of the two strict atoms (negative uses conjugation). A step is strictly less than an octant in magnitude, so the floor octant can advance only by one or stay (and analogously retreat for negative). The product lies exactly on a sector boundary. 968 cross-power endpoint cases at H=30,100,300,1000,1100 reproduce J exactly, independent of the folded-root formula. 698512 cross-power parity tests across all eight boxes also agree with the predecessor e-parity criterion.

## 2. Exact comparison of the frozen cost

Minimize the frozen (mu,B_bits), mu=sum 1/log10(b/a), B_bits=sum bitlen(b). Since ln(10)>0 is a common multiplier, compare C=mu/ln(10)=sum 1/ln(b/a). This avoids computing even ln(10) in the checker.

Write b/a=2^m r with 1<=r<2, determined by exact bit length and integer comparison; v=(r-1)/(r+1) satisfies 0<=v<1/3. For ln2 use v=1/3. For this declared external positive scalar cost,

    ln r = 2 sum_{i>=0} v^(2i+1)/(2i+1).

This follows by integrating the geometric expansion of 2/(1-v^2). For 24 terms the positive omitted tail is at most 2*(1/3)^49/[49*(1-1/9)]. At scale S=2^64 it is <1 grid unit because 18S<392*3^49 (checker exact assertion). Propagate lower and upper powers with floor/ceiling of integer rational products; sum each term outward and add one grid unit to the upper endpoint. The interval for ln(b/a) adds m intervals for ln2. With positive integer lower and upper endpoints l,u, an outward grid interval for the reciprocal is [floor(S^2/u),ceil(S^2/l)]. Summing gives [L/S,U/S] for C.

For each denominator-bit bucket maintain all not-yet-strictly-separated minimum candidates. Discard only if another upper endpoint is strictly below this lower endpoint; retain unresolved comparisons. An identical unordered atom pair is deduplicated (the Hutton seed also appears in the generated population). At the end scan buckets by ascending bits; discard a bucket leader only under strict certified domination by a cheaper-bit leader, or retain it if its upper cost is strictly below the latter's lower cost. The program reports ambiguity rather than claiming complete certification if intervals overlap for distinct candidates. In the verified eight boxes no ambiguity remains. Both endpoint and principal frontiers are separately evaluated and identical in these boxes.

Completeness uses the predecessor's exact O(H) cross-power candidate census and same-power complement domination (H>=7), not an unverified floating sorting heuristic. All same-power complements except Euler are dominated by the Hutton pair in the frozen two-resource objective; Hutton and Euler are principal. No claim when coefficient size, path crossing count, or other resource is added. The octant lift is a final net-lift observer, not a full path-history observer.

## 3. Exact results

| H | cross pairs | endpoint feasible cross | principal cross | all endpoint pairs | all principal pairs | Pareto points |
|---:|---:|---:|---:|---:|---:|---:|
|30|28|10|10|101|101|3|
|100|108|48|38|1051|1041|4|
|300|292|128|104|9244|9220|7|
|1000|856|376|320|101706|101650|7|
|1100|932|406|348|123071|123013|7|
|10000|7026|2976|2772|10134642|10134438|7|
|100000|64620|27054|26314|1013233991|1013233251|8|
|1000000|624650|259956|257166|101321326572|101321323782|9|

All five predecessor cross census regression boxes and all three larger counts agree with the published count source; the seven H=1000 atom pairs/bits exactly reproduce the frozen baseline. At H=10^6 the two newly observed Pareto points beyond the H=1000 baseline are:
- 3/79, 1457/22049 with coefficients (12,5), bits 22, exact C interval [12429425109846329554,12429425109846329585]/2^64; mu approximately 1.5514829532.
- 3/79, 24478/873121 with coefficients (17,5), bits 27, exact C interval [10800704863903245197,10800704863903245225]/2^64; mu approximately 1.3481805740.
The previous best (7,5) pair at bits 16 has C interval [13800866547470099322,13800866547470099359]/2^64; mu approximately 1.7226709199. Each new relation has principal lift one unit. Their Gaussian arithmetic identities are exact; historical novelty of individual identities is not claimed.

At H=10^6, 2790 endpoint-feasible cross-power pairs have no principal coefficient solution. The minimal-endpoint lift histogram is {1:257166,9:2509,17:3,25:1,33:17,57:3,-15:191,-7:51,-39:11,-63:1,-23:2,-87:1}. The strict principal filter is therefore structurally necessary even though the two Pareto frontiers coincide in these finite boxes.

The saved checker uses BigInt for Gaussian coordinates and the outward grid arithmetic; the H<=10^6 root-loop/sieve counts fit exact JS integer range. The full H=10^6 compressed ranking took 5810 ms in one run, not a stable benchmark or full bit-complexity theorem. No full raw enumeration at large boxes. There were no unresolved cost comparisons after correcting a harmless duplicate Hutton seed. Immutable code readback rerun reproduced all output except timings.

## 4. Durable artifacts / continuation

- 626af9b729553cda2a57188cdb6ff05f95affcbe:research_notes/portable_direct/2026-12-02_r1_r1160a_winding_certified_pareto_a544ba41.js, blob 785b019c903c5de954357de3805fb4a7c30a1165 (exact full readback and rerun).
- 0a40811636e4e2ac700551e8cd72a984baf6b054:research_notes/portable_direct/2026-12-02_r1_r1160a_winding_certified_pareto_a544ba41_results.json, blob d1d09ddb4d0c5d91547aa0c8edd42c4e818ce1f5 (exact full readback, all interval endpoints, winding populations, separate frontiers).

Next: derive root-wise arithmetic criteria that reduce the certified frontier search further (especially the observed p=5 direction), or extend to support three with proof of complete candidate coverage. No unbounded-height optimum or absence of later improvements is claimed. Independent review remains open. Do not repeat the eight exact censuses merely to resume. Preserve original Gaussian and P000 typing; a native BRC correspondence, if desired, is separate.
