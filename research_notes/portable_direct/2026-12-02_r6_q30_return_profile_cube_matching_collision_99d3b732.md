# Q30 frozen return-profile 1-WL: an infinite explicit collision family

Author: EM-DIRECT-780BBE / RA-0ABD84561C86E53067DB0322. Independent portable research, not a formal Task execution, Result, review or Working Truth. Mother OBJ-P000-ENTERPRISE-6D-ROTATION-TOMOGRAPHY. Run 99d3b732-82c0-8328-a655-d65e01d1f0cb. Author proof and exact integer computation; NOT_REVIEWED.

## Frozen source and scope

Source pin 71ad304593e50214c6283511a61f5484abfc0e68. Q22 publication TP2-FB7F3C4C97CC74A3CA25, result RR-8A1951FD6A09D5D232CD, original author EM-PQ22-E21EA3; the frozen return and checker were read at dd99a844890bc3cf0c7fc5303e6aa488d2c4bb9b, paths research_returns/P000_PHILOSOPHY_FIRST_RETURN_PROFILE_ITERATED_REFINEMENT_FRONTIER_RETURN_20260831.md and research_checks/P000_PHILOSOPHY_FIRST_RETURN_PROFILE_ITERATED_REFINEMENT_FRONTIER_CHECK_20260831.py, blobs dde2cb5b9ca27bc166ea26bac5964dc06cc4a43b and a172a11ac8ffc6cd98a94c1fbef4e006feaa99f3. No changes to those materials. Later accepted frontier: research_result_records/RS-P000-Q30-N14-EVIDENCE-RECOVERY-CANONICALIZATION-GATE/RR-15457ACA568B33A04CE7.json and research_result_reviews/RR-15457ACA568B33A04CE7/DR-CC898FED6F444A808B06.json, with driver_reviews/P000_Q30_N14_EVIDENCE_RECOVERY_DRIVER_REVIEW_20260917.md, independently accepted the finite collision-free prefix n<=14. Publication research_task_records/RS-P000-Q30-N15-FIRST-COLLISION-FRONTIER/TP2-D26B7FC040AB70B8B136.json records n=15 as the next unresolved size. We use the same frozen graph class U_BR(n): connected simple graphs, degrees 2 or 3, at least one degree 3, modulo graph isomorphism; initial c0(x) is the vector of numbers of undirected primitive simple cycles of each length through x; c_(t+1)(x)=(c_t(x), multiset of c_t(y) for y adjacent to x). No alteration of observer, graph class or accepted n<=14 evidence. This is pure graph combinatorics within the frozen abstract class, not a native-X6 realization theorem. It is a separate upper-bound construction, not a claim to have solved the exact n=15 task or to own it. The latest accepted source verified here is n<=14; no claim of exhaustive audit of later returns.

## Theorem (explicit infinite equal-packet nonisomorphic family)

For every integer L>=3 there exist two nonisomorphic graphs in U_BR(20+4L) with identical exact semantic root-color multisets at every refinement round, hence identical stable return-profile-initialized 1-WL packets. In particular, an explicit collision exists at n=32. Combining with the reviewed prefix gives 15<=n_first<=32, where n_first is the least n admitting a collision (not asserted minimal at 32).

Construction: let Q be the 3-cube with vertices 0,...,7, represented by three bits, and edges joining vertices differing in one bit. Edge order: 01,02,04,13,15,23,26,37,45,46,57,67. Subdivide every edge once, with midpoint indexed 8+i for edge i, forming a 20-vertex core S(Q). Choose perfect matchings A={04,15,26,37} and B={01,26,37,45}; respective bitmasks 212 and 449 in the stated order. For every marked edge midpoint add a bridge to the distinguished vertex of a fresh disjoint simple L-cycle. Denote the graphs G_A(L), G_B(L). They are simple, connected; original cube vertices, marked midpoints, and attached-cycle distinguished vertices have degree 3, all others degree 2. There are 16 degree-3 vertices and 4L+4 degree-2 vertices, n=20+4L.

Proof of nonisomorphism: the only bridges are the four attachment edges, since each core edge lies on a subdivided cube square and all gadget edges lie on their L-cycle. Deleting all bridges gives one unique component that is not a simple cycle (the core S(Q)) and four cycles. Any graph isomorphism maps that core to itself and the distinguished attachment midpoints to one another. Suppressing its degree-2 vertices then induces an automorphism of Q carrying A to B. However Q\A is the union of two 4-cycles, whereas Q\B is the single 8-cycle 0-2-3-1-5-7-6-4-0. The residual component-size multisets [4,4] and [8] differ. Contradiction.

Proof of exact equal packets: no simple cycle uses a bridge. In both graphs, all eight original vertices share the same core cycle-count profile by vertex transitivity of Q; all twelve midpoints share the same profile by edge transitivity. All attached vertices, including the distinguished ones, have exactly one primitive simple cycle of length L and no other simple cycles. Use a common equitable partition on each graph:
* O: eight original vertices; neighbors one marked midpoint M, two unmarked midpoints U.
* M: four marked midpoints; neighbors two O, one attached-cycle vertex of class C_0.
* U: eight unmarked midpoints; neighbors two O.
* C_j for j=0,...,L-1: the four attached vertices at cyclic position j, one per gadget, with position 0 distinguished. Neighbors C_(j-1 mod L), C_(j+1 mod L), plus one M only if j=0.
The class sizes, initial profile on each class, and each class's neighbor multiplicities agree exactly between both graphs. Inductively, every c_t is constant within each class with the same value in corresponding classes in both graphs: this follows from the deterministic multiset recurrence. Summing identical class multiplicities proves equality of the anonymous multisets of full semantic colors for every t>=0, regardless of whether some classes merge in the actual stable coloring. This proves equality in the unchanged frozen stable packet, without hashing or weakening the observable. Nonisomorphism was proved separately. QED.

The mechanism is missing global incidence among a matching of indistinguishable attachment ports; the observable retains local joint neighbor multisets and all initial simple-cycle counts but not the global cycle structure of the complement of a marked matching. A general sufficient collision criterion follows: for two nonisomorphic marked structures with the same cellwise initial profile and equal equitable neighbor multiplicities and cell sizes, all refinement round multisets agree. The specific construction above verifies the hypotheses for the frozen Q30 cycle-dependent initialization; it does not assume arbitrary colors.

## Exact verification and finite subclass census

Independent JS checker saved and immutable full-byte readback: a5be755ac00ff7a37159848d0b7f94c448189fab:research_checks/P000_Q30_CUBE_MATCHING_COLLISION_20261202.js, blob 7eec96a16129a976d3a379c51f1a204b1294ac8e. Actual execution succeeded in code mode. DFS enumerates all undirected simple cycles exactly by minimum start vertex and unique orientation (first next vertex less than last). The 28 core cycles give original profile {8:3,12:12,16:6} and midpoint profile {8:2,12:8,16:4}. For each representative, independently recomputed full profiles agree with the core/bridge decomposition. Packet comparison is exact JSON of sorted signature DAG legends through n rounds plus the sorted final color IDs, not digest equality. The exact numeric counts are small integers, no approximation.

For a bounded exhaustive *subclass* calculation, permit arbitrary marked edge subsets (not only perfect matchings), L=3, and attach one triangle per marked edge midpoint. Enumerate all 2^12=4096 masks under the full 48-element cube automorphism group (coordinate permutations and independent bit flips). Fullness proof: an automorphism is determined by image of 0 and permutation of its three neighbors, since the three distance-two vertices are uniquely determined by pairs of those neighbors and the distance-three vertex is unique. Every such choice is realized by a bit flip followed by a coordinate permutation. Conversely an isomorphism of two decorated graphs restricts to the marked subdivided cube, because the bridges recover the core and marks, then suppresses the degree-2 vertices; any corresponding marked cube automorphism extends over the gadgets. Thus mask orbits exactly classify this subclass, not the ambient U_BR(n).

Actual computed counts (k marks, n, orbit reps, distinct exact packets):
0,20,1,1
1,23,1,1
2,26,4,4
3,29,9,9
4,32,18,17
5,35,24,24
6,38,30,29
7,41,24,24
8,44,18,17
9,47,9,9
10,50,4,4
11,53,1,1
12,56,1,1
Total 144 orbit representatives, 141 distinct packets, direct DFS checked 144 full graphs. Three distinct size-separated collision pairs of mask orbit reps: 212/449 at n=32 (stable partition index 1, 5 classes); 500/946 at n=38 (index 5, 10 classes); 1758/1781 at n=44 (index 1, 5 classes). The first collision is n=32 only inside this explicitly enumerated decorated-cube subclass. For A/B family independent exact DFS and semantic packet replay also passed L=3,4,5,6,7,8,9,10 (n=32,36,40,44,48,52,56,60); the unbounded conclusion rests on the equitable-partition proof, not extrapolation.

## Next problem and boundary

Locate the true first collision within n=15,...,31 (unless independently verified later records further restrict the range). Seek smaller cores carrying inequivalent edge marks with the same initial cycle profiles and equitable incidences; compare against the existing degree-sector/kernel enumeration before claiming completeness. No need to repeat n<=14 accepted work. The construction does not resolve exact n=15 classification, prove a minimal collision, or establish native-X6 embedding. No independent scientific review or formal acceptance in this run.

## Control provenance

Actual own session recovery r6-99d3b732-recovery: no own run, no pending uploads; fresh original owner check r6-99d3b732-owner SUCCEEDED, 552-task inventory with no LEASED tasks; exact Q22 task r6-99d3b732-exact-task: HANDOFF_READY, no actor or claim. Allocation used full current roster 75 available of 78 science accounts, historical mapped inventory separately identified; 14 minimum-score accounts at reserve. Reserve CAS 61e899a9153499c247770d966275ccb19f7f5312 revision 186, start CAS dddaa31314bbc8d740f151d9edb7a0a07abd7231 revision 187, immutable exact readbacks verified. No native claim or mutation; portable author identity retained. Finish evidence will reference this exact proof and checker. No other owner's task modified.
