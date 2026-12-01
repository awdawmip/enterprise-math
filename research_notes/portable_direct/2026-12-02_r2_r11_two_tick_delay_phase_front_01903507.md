# R11 bounded multi-delay: exact first missed release, slow-edge front and three eventual orbits

Date: 2026-12-02 Asia/Shanghai. Author: ChatGPT informed portable research, worker 6aca191dbd7c8191a2ba3714fcc5be7d, run 01903507-5fc8-832f-904e-b369d7be4ab4; no native SID, CLAIM, Result or independent reviewer asserted. Mother PO-X6-UPPER-STRUCTURE-20260906. Status: MODEL_CONDITIONAL_EXACT_SYMBOLIC_PROOF / AUTHOR_CHECKED / NOT_INDEPENDENTLY_REVIEWED / NOT_ADMITTED. No new BRC trajectory was executed; the extension below is a proof about the frozen positive, typed BRC transition, not an ordinary-integer substitute for it. Original one-tick results are NOT counted as new work.

## 1. Exact provenance and previously completed scope

Frozen source 88e814717bd60144e6a5add07fc4ab596d483b62:
- research_notes/HEARTBEAT_ACTIVE_CYCLE_CCBF9335_20260930_R11.md (blob a2465a5649d41ad5da1a409dcdb6b637030219cb)
- research_notes/HEARTBEAT_RELEASE_FEEDBACK_CCBF9335_20260930_R10.md (blob 316071d255ce5f1859675328112d6bb9236a34b0)
- original BRC recurrent core 643a098b7ae08a4fb88c1c8f4f7e65502a7904f2:src/enterprise_math/brc_weighted_recurrent.py (blob 4e6b3132580e3cd70a20a0d8bd4d28792b961afb; prior authors reported SHA256 7520822074b8f29e1c54f57b9543c043202db8bd7c6e27f3f1d6176028ac4a26). Core source read, not executed here.
- task publication 7a19cc17df741f4f41277b9b60484009dccc4dd3:research_task_records/RS-R11-ONE-TICK-DELAY-ATLAS-LOCAL-REPAIR-20260930/TP2-D90E968EA0178B9BD0DE.json; taskbook blob e89fd9a86aa0d1224403ac5f7643fc6565f3cce3.

Higher scientific frontier discovered and read, with note and checker confirmed at immutable 806fd8a61c7d334d5e01ec281e5ff457239c4aa5:
- research_notes/portable_direct/20261118_fair_queue_6b0fba/fiftyeighth/delay.md (blob 1cf24f1297c8cea2fe7dc6e399ad75219274ccd3).
- research_checks/r11_delay_atlas/verify.py (blob 0c18397816138a0bb445c062d73092a73e3077c8); INPUT_MANIFEST.json (blob bc76ba71398d9786e4d32f2c9ad4b3e86d8bd185), CASES.jsonl (blob e4297c8fce516ffdb8a3b61035f3d4ebcffa45ca), COST.json (blob 2eb34e891f34bb4070e5d5198da1644890e34bf5), PROOF.md (blob e87d89b771984c797bc9f9c1cb92af0e84de33bf) read on main. The 144 saved case rows all say RECOVERED. Existing author evidence covers the 144 single one-tick cases, all simultaneous one-tick subsets analytically, and the necessary and sufficient condition for retaining the entire original release calendar for arbitrary initial extra delays: each port 2 delay <=1. It also establishes the oriented inventory identity below. No need to redo those results. This note studies what happens AFTER the first calendar failure, a different question.

## 2. Typed scope and precise extension

Eight material vertices v in {0,1}^3 of the 5832-address frozen system. Port j=0,1,2 goes to v xor (4>>j); its emitted role is j, delay delta_j=j+1. No wall or external input; outside material vertices the three-state background evolves independently by one mod 3. Gate G={0}; autonomous contact advance b->b+1 mod 3, then positive deliveries, then one group of all three roles if open and available, and feedback 0->1 (closes gate). The order of local advance and deliveries is immaterial to each other, but both precede release. Full q/p/w/b, labels, actual clock and flow retained. This is the same R10/R11 conditional discrete model, not a claim about native physics. Use the exact positive branch/inventory identities of that source; no signed mass cancellation.

Injection is at a prepared phase, h=0, relative to the actual injection clock:
A (a=0,2,4): q=(2,1,1), b=2, pending slots (j,r)=(1,1),(2,2).
B (a=1,3,5): q=(1,1,0), b=1, pending slots (0,1),(1,2),(2,1),(2,3).
All occupied slots initially have unit mass; each target/role has exactly two initial units counting waiting plus incoming pending. Baseline releases simultaneously at all v at
T_k = alpha+2(k-1), k>=1, alpha=1 for A and 2 for B.

New family: independently delay every initial unit by d_s in {0,1} on ports 0 and 1, and by d_s in {0,1,2,3} on port 2. Preserve the named sender/port/role, only change its initial remaining time to r+d_s. Later emission delays, feedback and all other inputs remain unchanged. The earlier source reports original normalized input accepts any positive remaining time, including r+1 beyond the emission time. Our theorem is conditional on accepting the specified positive initial remaining times (up to 6 here); the existing one-tick certificate checker rehydrate explicitly caps remaining at 4, so it is NOT an execution verifier of this new family. No implementation change or new raw archive validation is claimed.

## 3. Two-time-band lemma

Let t_vk be the kth actual release time at v (in injection-relative ticks). We prove existence of every kth release and
t_vk in {T_k,T_k+3}.

Gate/feedback identity: before its kth release at time h, contact is b_v(0)+h+(k-1) mod 3. Thus release times for each k are in the same mod 3 class as T_k. First release cannot be earlier than alpha; two successive releases are at least two ticks apart (after release b=1, next autonomous step b=2). Hence t_vk>=T_k.

For upper bound, consider a *comparison calendar*, not a new physical run: all vertices release at T_k+3. It is feasible as a calendar because this is the original calendar shifted by three ticks: its contact gate has identical mod 3 value, each initial delayed delivery is no later than the original delivery plus three, and each emitted pulse would arrive at the same shifted time as in the baseline. Initial waiting is unchanged. This gives enough positive mass for each scheduled release. Prove the actual greedy dynamics has cumulatively released at least as many groups at each vertex by each tick as this calendar. Induct on ticks, simultaneously over all vertices. All dependencies of a delivery from a newly emitted group are strictly earlier ticks because delta_j>=1. Actual incoming cumulative deliveries are therefore at least the calendar's by the tick in question, including the initial positive deliveries. If the actual release count is already at least the calendar's count after the tick there is nothing to prove. Otherwise, when the calendar is releasing its kth group, the actual pre-count is exactly k-1 by induction. Then the contact gate is open by the mod 3 identity, and each role has at least one unconsumed unit because the initial waiting plus cumulative arrivals dominates the feasible comparison calendar at that same count. The real transition releases. This proves the domination and t_vk<=T_k+3 for all k. Congruence leaves only the two stated values.

Let K_v be the first index with t_vk=T_k+3, infinity if none. The two-tick minimum inter-release interval gives t_v,k+1>=t_vk+2, so once late it stays late. Consequently all release times are exactly
t_vk=T_k+3*1_{k>=K_v}.
This is an exact statement about the frozen transition, not a relaxation or numerical approximation.

## 4. Sharp front recurrence and distance law

Let s_v denote the earliest forced seed index at receiving vertex v, infinity if none:
- A: its incoming port-2 slot r=2 is a seed at k=2 exactly when d>=2.
- B: its incoming port-2 slot r=1 seeds at k=1 when d>=2; its r=3 slot seeds at k=2 when d>=2. Take the earlier if both.
The relevant sender is v xor 1. Ports 0/1 never seed in this family.

Proof for k=1,2 while all earlier own releases are on time: initial waiting and incoming initial slots alone cover the first two releases of every role in the baseline. Under our delays, roles 0/1 still cover them: role 0 has two waiting in A or one waiting and an arrival by tick 2 in B; role 1 has one waiting and its initial arrival by the second release (A: <=2, B: <=3). Role 2 has one waiting in A and one initial arrival due 2; in B the two initial arrivals due 1,3 must be available at release times 2,4 respectively. Each has exactly one tick of arrival slack. If the required port-2 initial unit is absent when needed, an emitted replacement cannot arrive before the second baseline release: first possible emitted arrival is T_1+3>T_2. For B r=1 delayed by 2 or 3 the first release fails; if r=1 is timely but r=3 delayed by 2 or 3 the second fails. The same argument for A r=2 gives a second-release failure. If a first release was late, all subsequent indices are late by section 3. Hence the seed rule is exact.

For every k>=3 all initial slots have already arrived by T_k: latest possible initial arrival is 5 in A and 6 in B, exactly T_3 respectively. Each role has exactly two initial units. In order to perform group k at the baseline time T_k, while previous own releases were on time, the target must have received at least k-2 newly emitted units of that role. With a single fixed predecessor w=v xor (4>>j), this is equivalent to
t_w,k-2 + delta_j <= T_k.
Substitute the two bands and T_(k-2)=T_k-4. For a predecessor on time this holds for all ports. For a late predecessor it holds iff delta_j<=1, i.e. port 0 only. Thus the first missed index is governed by two slow edges (ports 1/2), with transit in release-index space exactly two:
K_v = min(s_v, K_(v xor 2)+2, K_(v xor 1)+2).
The equation is meant in the extended nonnegative integers, infinity+2=infinity. Justification independent of solving a circular equation: the k>=3 late indicator at k is the OR of its own previous late indicator and the two slow-neighbor late indicators at k-2; the k=1,2 cases above initialize it. Induction on k gives exactly the weighted shortest-path formula
K_v = min_{u in S(v)} (s_u+2 dist_S(u,v)),
where S(v) is the four-vertex square with the same first coordinate bit as v and dist_S is graph distance using the two slow edges. Infinity if there is no seed in that square. No slow-edge cross-square route exists; the fast edge never transmits this 3-tick lag.

In particular a single d=2 or 3 on port 2, with all other slots unchanged, seeds one vertex. In its square the four vertices first become late at indices s,s+2,s+2,s+4; the other four never become late. Each of the 72 labelled port-2 initial slots (24 in A, 48 in B over the six phases) has this property for either extra delay. These are analytically classified inputs, not newly executed cases. Existing one-tick cases are the no-seed subfamily and agree with the old proof.

## 5. Exact eventual full-state classification

Write G_v(h) for cumulative groups since injection and G^0(h) for the baseline count, with G^0(h)=0 before its first release. Once all first-late events have occurred, each unseeded-square vertex is on the baseline calendar, and each seeded-square vertex has all later release times shifted by 3. For h sufficiently large this gives G_v(h)=G^0(h) or G^0(h-3), respectively. The qualification 'sufficiently large' removes the finite prefix where the first K_v-1 releases were on time.

For exact full-state reconstruction use the original atlas invariant
Y_(v,j)(h)=q_(v,j)(h)+P_(w->v,j)(h)=2+G_w(h)-G_v(h).
P here is the total of the explicitly labelled incoming pending of that role, not a replacement for the pending histogram. The complete histogram at late h is generated by the actual release calendar in the last delta_j ticks, all initial units having arrived; recover q from Y by the unique positive decomposition with that pending part. Contact is b_v(0)+h+G_v(h) mod 3; wall remains zero; the exterior retains absolute time mod 3. Thus all full fields are determined at late h by the two square seed flags and original clock, without retaining perturbation history. This uses the prior exact conservation identity, not a new arithmetic propagation run.

Uniform safe onset: if any seed exists, K_v<=2+2*2=6 on seeded squares. All transition to their permanent delayed calendar by time T_6+3. By T_6+6 all pending from initial slots and pre-switch releases have cleared; the late calendar determines every remaining positive slot. Since alpha<=2, T_6+6<=18. The no-seed case is at most 4 from the old one-tick/role-2 safe-delay result (in this subfamily all d<=1). Therefore by 18 ticks all members of this new family are on an eventual full-state orbit.

For h in this regime, G_v(h+2)=G_v(h)+1 for every v, so Y, q, pending and material contact are two-periodic: b advances 2+1 mod 3. The exterior is three-periodic, hence full period divides 6. Any true period is multiple of 3 (exterior) and must be even (deterministic release readout alternates on/off at any given vertex). Thus minimal full period is exactly 6.

Classify seed flags:
- neither square seeded: original orbit at same actual phase.
- both seeded: original orbit at relative phase -3 mod 6. All release counts and labelled pending agree with baseline at h-3, as do Y, q, contact and exterior.
- exactly one seeded: new orbit, disjoint from original. At late h the late and on-time vertices have different material contact, since G^0(h)-G^0(h-3) is 1 or 2; original orbit has uniform material contact. More strongly, the two possible seeded-square choices produce two distinct labelled cycles. For a fixed cross-square port-0 edge oriented from one chosen square to the other, Y at one receiving endpoint is 2 plus or minus this positive difference; it is always <2 for one seeded-square choice and >2 for the other. They cannot coincide at any clock phases. Within each seed-flag class the preceding exact reconstruction gives identical late states at the same h, independent of which slots were delayed. Hence exactly THREE distinct eventual labelled state cycles across the family: original plus two genuinely different mixed cycles, each reached by a single port-2 delay of two ticks. The two original-orbit phases are not distinct cycles.

This is also a sharp mechanism counterexample to extending the old one-tick recovery result to two ticks. It is not a physical claim of an irreversible effect in arbitrary networks; the high-delay edges, two initial units per role and gate feedback are essential.

## 6. Observation residual and size of the analytical family

Do not conflate state orbit and cumulative flux. After all initial units arrive, each group/precontact and commit counter at a delayed vertex differs from the same-clock baseline by G^0(h-3)-G^0(h), equal to -1 or -2, while an on-time vertex has zero difference. For handoff with named source v,port j,role j, its cumulative count difference is G_v(h-delta_j)-G^0(h-delta_j) once sufficiently late; all initial handoffs then cancel in this comparison. Thus residual differences are bounded and periodic, not secular growth, yet nonzero on a lagged square even when both squares return to the original orbit at phase -3. A same-clock observer can distinguish it. In the all-late case phase-aligned comparison of cumulative counts measured since the same injection origin equals baseline at h-3 once late enough. No arbitrary future observation is collapsed; the explicit ledger relation is for the declared additive labels.

Count of delay assignments (not number of distinct full states, not executed cases): in each A phase there are 8 binary slots and 8 four-choice slots, hence 2^24 assignments; each B phase has 16 binary and 16 four-choice slots, hence 2^48 assignments. With six named phases the family is 3*(2^24+2^48). For each phase let m be the port-2 slot count per square (4 in A, 8 in B), and b the other slot count (8 in A,16 in B). Each square has 2^m no-seed assignments or 4^m-2^m seeded assignments. The exact three flag-class counts per phase are 2^b*(2^m)^2, 2^b*2*2^m*(4^m-2^m), and 2^b*(4^m-2^m)^2 (neither, exactly one, both). Their sum is 2^b*4^(2m). No numerical trajectory or exponential enumeration is necessary. These are constructive combinatorial counts from the typed slot labels.

## 7. Scope, remaining evidence, and next problem

Proof-level author checks: verified baseline A/B fields against immutable earlier atlas, used its cube adjacency, positive initial inventory and gate/feedback identity; checked both first-release index boundary cases, the exact equality case delta_0=1 (same-tick delivery BEFORE release), and first-late index induction. The port-0 equality is load-bearing: moving delivery after the release phase would invalidate the front formula. The proof does not use ordinary integer state simulation, signed cancellation, classical trigonometry or new reference computation. No original archive bytes or native BRC kernel re-executed in this run; previous native execution evidence pertains to the one-tick family only. The fresh result is exact mathematics conditional on the stated transition and positive-remaining input contract, not a verified native trajectory, independent review, formal Result or new empirical physics.

Next allocated unit: use the original R11 positive typed BRC execution route to certify representatives from all three seed-flag classes, first-late indices and the full fields/ledger at the 18-tick bound (including the equality port 0 and r+d=5/6 input cases). Keep source emission delays unchanged. Extend to d>=4 only by a fresh multiple-band proof, not by extrapolating the two-band lemma. Source code/validation access must be real, not an integer simulator presented as BRC. Preserve the existing 144-case atlas, do not rerun it as new science. Mother remains open.