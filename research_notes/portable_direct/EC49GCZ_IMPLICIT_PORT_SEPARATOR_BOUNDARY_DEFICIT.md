# EC49GCZ — Implicit strict-Hall port separators and exact boundary deficit profiles

2026-11-29. AUTHOR_PROVED / EXACT_FINITE_SYNTHETIC_BOUNDARY_PROFILE_REPLAY / NOT_REVIEWED. Auxiliary discrete relational model, not native physical calculation. Predecessor 6609ebc63ca6621078d47b4f2504b3252801b886:research_notes/portable_direct/EC49GCY_DEMAND_SEPARATOR_HARDNESS_AND_EXTENDABLE_SCALING.md (blob 0aa42fdafd1fa06c82c8e8b25d344fa320713a8e). Frozen generator and residual sampling: 7442dfd0174e9ec78bc4e4d7c2d1c4e087d945cf:research_artifacts/portable_direct/EC49GCY/demand_scaled_replay.js (blob 6dcd15a2a83de8fae7225a17cb947fcfc97bac91). No change to frozen science or P000.

## 1. Exact separator without Hall-row enumeration
Let P be finite ports with positive integer capacities c_p and labeled relations of nonempty support E_j. Fix legal prefix R and disjoint available labels F. For X subset F, legality is strict Hall: for each nonempty U subset P, count{j in R union X:E_j subset U} <= c(U)-1. Pick boundary S subset P. The components P_i of the support hypergraph restricted to P\\S (using R union F) partition P\\S; each relation with nonempty interior support belongs to exactly one component. Boundary-only labels form block 0. Any coarser partition satisfying this property works. Direct construction from incidences (union-find, near-linear in incidence size and vertices) requires no original Hall-row enumeration. Let R_i,X_i be block restrictions.

For T subset S define d_i(T;X_i)=max_{V subset P_i} [#{j in R_i union X_i:E_j subset T union V}-c(V)] for interior blocks. It is nonnegative since V=empty yields zero. Boundary block d_0(T)=#{j in R_0 union X_0:E_j subset T}. For nonempty T, the minimum slack over cuts with boundary intersection T is exactly c(T)-d_0(T)-sum_i d_i(T). Indeed each cut is uniquely T union V_1 union ... union V_l, and counts and capacities split additively; the maxima are attained independently. For T=empty, the empty global cut is excluded. All nonempty cuts with T=empty are strict iff every nonempty V subset P_i obeys local strict Hall using only labels whose boundary part is empty: necessity by taking a cut in one component, sufficiency by summing positive local slacks over nonempty components. Boundary-only labels never contribute at T=empty. Thus strict Hall is equivalent to local strict legality and sum_{i>=0} d_i(T)<=c(T)-1 for all nonempty T subset S.

This is an exact GCX resource separator obtained without enumerating original cuts. There are at most 2^|S|-1 resource coordinates; for fixed prefix profiles include it, so capacities are c(T)-1. Alternatively subtract each block's baseline d_i(T;empty), since profiles are monotone in X_i; use capacity c(T)-1-sum baselines and nonnegative increments. The retained observer is feasibility of arbitrary disjoint block choices for fixed R,F,S,c and additive objectives; changed prefix/capacity or label edits need updated profiles. Preserve original supports and witnesses.

## 2. Exact profile via flow and strict local guard
For fixed T keep labels with boundary part contained in T, using their nonempty interior supports. Let N_i(T) be their number, F_i(T) the maximum allocation of units to interior ports. Standard bipartite flow (source-label capacity 1, label-port capacity >N_i(T), port-sink c_p) gives by mincut F_i(T)=min_V[c(V)+N_i(T)-count{eligible labels with interior support contained in V}]. For any V include exactly those labels on source side; large edges cannot cross a minimum cut since trivial cut has capacity N_i(T). Thus d_i(T)=N_i(T)-F_i(T). For T=empty strictness is equivalent to ordinary Hall feasibility after decrementing capacity at each single interior port in turn: if all nonempty slacks >=1 every decrement is feasible; conversely choose a port in any violating nonempty cut. This uses at most |P_i| matching solves plus 2^|S|-1 profile solves per option. Local option enumeration, boundary search and DP remain explicit; no polynomial arbitrary-instance claim. For fixed small separator, the original port-cut exponential factor is removed from profile evaluation, not necessarily from total computation.

## 3. Joint-coordinate theorem and counterexample
For fixed local choice d_i is monotone and supermodular in T. The function g(T,V)=count of contained selected supports minus c(V) is supermodular on T union V because each containment indicator is supermodular and capacity is modular. For maximizers V_A,V_B, g(A,V_A)+g(B,V_B)<=g(A union B,V_A union V_B)+g(A intersect B,V_A intersect V_B)<=d_i(A union B)+d_i(A intersect B). Boundary block is also monotone supermodular by containment. On locally strict options d_i(empty)=0. Supermodularity gives a lower bound from singleton profiles, not the upper bound needed for legality.

Counterexample: boundary a,b and interior x,y, all capacities 1. Two labels have support {a,b,x}, two have {a,b,y}; no prefix. Each component has no eligible T=empty labels and passes local strictness. Both singleton profiles vanish. At T={a,b}, each deficit is 1, total 2 > c(T)-1=1. Full cut slack zero. Thus singleton boundary coordinates do not certify joint feasibility even with tiny interior groups. This is a concrete residual-fidelity obstruction.

## 4. Exact replay
The executable copies the GCY fixed generator and residual draw order. For each legal residual state select S of size 0,1,2 minimizing a proxy (sum of local subset counts times 2^|S|), using only support connectivity. Test every local subset: profile computed via capacitated augmenting matching, checked against independent local cut enumeration. Compare every combined residual subset against original strict Hall, including invalid options. Supermodular inequalities checked on all pairs of selected boundary subsets for interior profiles, including locally illegal options. Matching uses integer unit augmentations: from each new label, DFS explores alternating paths via occupied ports, preserving maximum matching by the augmenting-path theorem. Reference enumeration is for verification, not required by proposed profile algorithm. Proxy selection not optimal and may choose S=empty. Matching-call counts include repeated zero-boundary profile checks; boundary-only coordinates counted separately in candidate records and not in profileCoordinates. Operation counts not actual runtime/RSS. No full demand solver benchmark this round.

Actual output:
```json
{
  "seed": 20261128,
  "models": 350,
  "states": 2920,
  "rejected": 230,
  "originalSubsets": 376960,
  "residualSubsets": 507400,
  "profileOptions": 128468,
  "profileCoordinates": 55008,
  "localStrictChecks": 117567,
  "supermodChecks": 334407,
  "matchingCalls": 734783,
  "matchingSearchEdges": 4536205,
  "separatorSizes": [
    1906,
    810,
    204
  ],
  "nontrivialDecompositions": 1360,
  "localCandidates": 128468,
  "unseparatedCandidates": 507400,
  "strictFeasible": 434152,
  "negativeExample": {
    "capacities": [
      1,
      1,
      1,
      1
    ],
    "supports": [
      7,
      7,
      11,
      11
    ],
    "boundary": 3,
    "profiles": [
      [
        0,
        0,
        1
      ],
      [
        0,
        0,
        1
      ]
    ],
    "fullCutSlack": 0
  },
  "mismatches": 0
}
```
Reproduce: node boundary_profile_replay.js. Code and JSON siblings in research_artifacts/portable_direct/EC49GCZ/.

## 5. Follow-up exact extendability identity (not yet executed)
Reuse GCY demand DP with nonnegative integer resources. Let exact prefix max saving A_i(u) for blocks before i, suffix capacity envelope B_{i+1}(v)=maximum saving over suffix resource <=v. Unreachable values are -infinity. An option x in block i is extendable iff max over u<=b-a(x) of A_i(u)+B_{i+1}(b-a(x)-u)+s(x)>=T. Proof: split any extension at i; conversely combine the attaining prefix, x and suffix, all disjoint. Compute exact prefix and suffix tables once (O(RM) transitions, R=product(b_j+1), M=total options); suffix envelopes by coordinatewise cumulative maxima O(hRL), where h resource dimension and L blocks. For each option scan at most R prefix keys, total O(RM+hRL) arithmetic operations, O(RL) retained table entries plus vector/bit/witness costs. Compared with GCY excluded-block filtering O(LRM), sharing removes repeated DP; dense envelope may be unattractive for sparse high-dimensional states. This identity is a proved design, not executed in replay.

## 6. Continuation and provenance
Next: certified coordinate redundancy, local-option generation from small port separators, integrate GCY demand DP and measure full cost against GCM/GCX including separator search and profile flow. Inherited BRC16943 original archive not restored or replaced. Historical 25<=M14<=27 and next physical structure 2046 not revalidated. No native attribution.

Global main cac5af6f49b8a493e4761af36c10cd094a339287, immutable entries 25ae05640c7920104820dba91a1df5e9fafca25e and 108cd58e0458070b5f1a8171d2f66c8c3d0aa613. Read role/informed entry, P000 V4 projection and canonical blob match, Source V5 and relevant foundation projection, ACTIVE worldview human/machine, joint observer and residual constraints, portable/continuation method and relevant code/evidence rules. Source request r4-20261129-0427-ec49as-topic-read SUCCEEDED, Source fb2aef3046e65eb644d732a42b389ad488ac1263, NO_CANONICAL_PUBLICATION_DIRECTORY, native owner projection not evaluated. Backend status and Site profile discovery do not establish lane identity. Identity unconfirmed / TASK_RESEARCH; independent informed portable continuation, no shared claim or replacement identity. Activity association and canonical integration pending. No independent review.
