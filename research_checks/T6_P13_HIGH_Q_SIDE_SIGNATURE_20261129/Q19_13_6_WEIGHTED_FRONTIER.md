# T6 p=13 v=1 Q19 (13,6): exact weighted prefix partition and exclusion

Author exact auxiliary computation, UNREVIEWED / NOT_ADMITTED. Frozen science d84bd940cfb093cdc60e569f15cad58772a51dca; p=13, valuation 1, C=2331. Mother T6=2332 OPEN. Consumes Q20_CROSS_ASYMMETRIC_WINDOW.md @7b027a801979a106aefb7ad3e2172e41ce270eff and Q19_FIRST_ATTEMPT_INCOMPLETE.md @f109228b307706f9599d8c3723b896e431fd7afb; do not rerun Q20 or prior completed exclusions. Original Q19 timeout did not yield a completed stream. This run's initial [0,19487) attempt also hit a host timeout before any CHUNK line; no counts or completion credited from either timeout. Actual completed runs below are disjoint on the scientific stream (common build and shallow observations repeated but counted once).

## Exact weighted frontier lemma

For a sorted base multiset after peeling b=1,2,3, atom i has order q_i=floor(b_i/13), reduced positive mass w_i=13(b_i mod 13)-1. For a prefix state (i,q,r,s,path), retain start index, remaining integer order q and reduced mass r, exact six-residue signature s and ordered multiset prefix. D(i,q,r) counts suffix multisets using atoms >=i of exact remaining order q and mass <=r. D(N,q,r)=[q=0] for r>=0, with negative order or mass zero. D(i,q,r)=D(i+1,q,r)+D(i,q-q_i,r-w_i) when feasible. All w_i>0, so the recurrence terminates even for q_i=0. This is an exact count, not a probabilistic workload estimate. Sorted traversal uniquely represents each multiset. Refining a node preserves its own emission if q=0, then replaces the remaining subtree by its disjoint children, hence preserves every leaf, mass, signature, fiber and witness; by induction this is lossless. The rule q>q_i and r-w_i<12 skips no completed leaf since a remaining atom costs at least 12. The exact recursive visit count of a reachable root is D(i,q,r)+sum_{j=0}^{q-1} D(i,j,r-12), with the empty sum zero; positive unfinished order requires residual mass >=12 at every reachable nonterminal prefix. Independent exact coefficient DP validates both counts and visits, not just final totals.

Depth-three plan: 19,487 roots, 486 shallow emissions, 3,104,677,057 total bases. First root alone has 1,104,057,067 bases; first 64 roots 1,578,478,154. Fixed-count job batches were badly imbalanced. Retain depth-three roots [1000,19487) as ordinary chunks and refine [0,1000) only. A root is recursively split while its D exceeds 2,000,000; resulting 64,904 roots, 830 internal visits and zero prefix emissions in this specific refinement. Consecutive refined roots grouped at <=50,000,000 bases yield 45 chunks; 2,227,341,830 bases in total. The upper bound controls leaf work, not worst-case wall time. All work roots and chunk plans are deterministic from frozen inputs, and all completed intervals have terminal markers. No uncompleted output included.

## Actual exact execution

Reuse three peeled zero-order atoms b=1,2,3 and asymmetric residual window; full integer fiber checks and six modular residues as in Q20. Since side orders differ (13,6), equality of identical base multisets is impossible. Table Q13: 8053 bases, 20766 visits, exact coefficient histogram independently checked. Stream rows (filename, interval, bases, visits, equal-h pairs, window survivors):
- tail.txt [19000,19487): 459, 487, 29, 0.
- midtail.txt [10000,19000): 1,118,800, 1,531,358, 1,673, 5.
- mid.txt [2000,10000): 300,408,338, 431,954,657, 435,441, 313.
- midlow.txt [1000,2000): 575,807,144, 840,381,748, 809,669, 422.
- w0_10.txt refined [0,10): 498,364,102, 746,035,682, 657,674, 305.
- w10_30.txt refined [10,30): 990,408,863, 1,454,033,177, 1,403,196, 671.
- w30_45.txt refined [30,45): 738,568,865, 1,073,783,781, 1,340,303, 835.
- shallow once: 486 bases, 1873 visits, 84 equal-h pairs, zero window survivors; refine prefix once: 0 bases, 830 visits, zero pairs.
All 335 chunks (290 ordinary + 45 weighted) completed with zero budget hits and zero full matches. Total stream: 3,104,677,057 bases; 4,547,723,593 visits; 4,648,069 equal-h pairs; 2,551 window survivors; 0 budget hits and 0 full matches. Thus (13,6) excluded at author level in the stated auxiliary model. No claim about other Q19 splits. Independent NumPy int64 exact suffix-coefficient DP verified every chunk's complete mass histogram and recursive visit count, all 45 weighted plan intervals, gap-free disjoint coverage, table histogram, full stream histogram (1108 nonzero coefficients), and three-atom fiber convolution versus direct DP (1240 nonzero full mass coefficients). Full side6 multiset count 818,047,670,359. The DP integer counts are in int64 range. All seven runs completed; six timed invocations totaled 72.86 seconds (tail untimed), maximum measured RSS 43124 KiB. No claim of benchmark speedup from these host observations.

## Reproduction and byte evidence

high_q.cpp unchanged @9a875b3001e20931c8fb9a7395d3ba9b38cf6163 blob d79d41f5dd718389ff094f05b9483c088d3a2a87.
Executed q19_shard.cpp @d99fa308a3a099271ca7c2f66ef4cea13d4d6830 blob 57d28fddd87272908c228d24afe8222bda03cc3e.
Executed q19_weighted.cpp @61cbaca76196fede102f34b1722cb2e2833f5b97 blob fbadefef64c1b324f7b5ce86c30a5ca4a28d18db.
Executed verify_q19_complete.py @4abc2bd44c764ccfbe8c5e4df9b307810e11de84 blob 0bb6dbea10e40ef316e642bbe668ae57f39b0052.
Observed pair/window counts q19_13_6_observed_pairs.json @e9bdc26a2f4b1300af4ccd01d8af997582475910 blob 0ec2bb087a2f21593e61226b8c091b98d0debc08.
Executed reconstruct_q19_outputs.py @3fb1b8b8d3d801647a47b52e3f35e4b63cc280f3 blob cb45e1445632a8b4f07b6c01dfd9c8d103d03920.
All five newly published source/data blobs match local executed/observed bytes. In the directory with these files, python reconstruct_q19_outputs.py reconstructs the seven raw outputs from measured pair/window counts and exact independently recomputed mass/visit counts; this is NOT a rerun of the signature search. Actual local reconstruction compared all seven original raw files byte-for-byte, passed. Then python verify_q19_complete.py validates coverage and reconstructs full certificate. Exact original raw SHA256:
tail.txt 57f65b65678950e707287c62ab47a513541ccee1598b690268c9cc08de571b8f
midtail.txt fb024d10129410d655f69c6bd0cb33691ff6e3c4f1c6cb4da775d7122cf439c3
mid.txt bc816dfbce6edf451824d52d8dd83dfb24fe1fb847bdb61aebf7fad89cbf828f
midlow.txt 60d7d9416ee78c7b24d1b3270e9834dfc6125a6887b7435d30434cf50a973fa1
w0_10.txt dd88c696960ac51f353be2eb81a512eeb5b3120a37a3b4ec369ecebc736d6526
w10_30.txt 0d832ebffe2e52869e28cbc9825639835d0cc726a10d20088c3893ff8dbcbd21
w30_45.txt d9af671a49093bc32a105ab310fea93a348589db9afb70ebccbafaba7a3a01da
q19_13_6_certificate.json 3af70e4bf5c66ac0399b477cccf37a599934531b75daa7287409b5a7f860e00e
Reproduction ZIP (local artifact) SHA256 fa82cd5755ab3cc681d9016101d6298427e7fdf09ebd4e3e1b592d7202a3c1f9. To rerun signature search compile g++ -O3 -pthread q19_shard.cpp -o q19_shard and same for q19_weighted.cpp. q19_shard 13 <lo> <hi> for four ordinary ranges above; q19_weighted 13 <lo> <hi> for three weighted ranges above; redirect to matching filenames, then verify. Original timeout is not completed work.

## Continuation

Q19 remaining (12,7), (11,8), (10,9); next (12,7) use same exact window and DP-weighted disjoint prefix chunks; table Q12 1,179,995 bases known from prior evidence, but cross join not yet executed. No repeat (13,6), Q20..26, Q13, Q0. Other primes, H0/lower layers and historic Q1..12 coverage remain open. No claim of independent review or formal admission. Researcher EM-DIRECT-D03BC9; RA-A468735D7C934B25C4B9614F; Sites SID MCP-7f3df4435e40430b832e8d5ff2137718; logical ordinary lane chatgpt-research-onhour-enterprise-math-20260923. Fresh own recovery metadata returned no runs or uploads, no truncation and session open, execution_authorized=false; original #7066 open, zero comments, not replayed. No protected CLAIM/RUN/PROGRESS, Result or review. D24 native experimental debt remains separate. No scheduling change.
