# R926 — Four further global nineteen-support closures

2026-12-01. AUTHOR_ANALYTIC_PROOF / EXACT_FINITE_AUXILIARY_CHECK / NOT_REVIEWED. Direct informed continuation of R925@5c0de86d12eb4793e32c27670bf6ee1be25eac1e, R924@00cca8ff60583bc6e120e7c501b2f01c409e9a65, R923@ed4ae384c181f816b566f164c97df9b839f50a3b, R918@4fbb9b34b91a78b578404f5ff9f40500c23d1fa3. Fixed R904@737a186195725cb0a0a896121f13cafd6504ca9e, R895 W, M=14, scientific pin a72226e2430ffa4786321ac86e7f0c599d5f0389; no repin. Static auxiliary graph, not a native BRC operation. Global P000 V4 blob 770e1b157fc10aab7b25d80c2cd52d6fcd07c9dc, current Source V5 blob bcc2590d3168a28f72e8b9f0f9b1f76faadcd488. ACTIVE worldview preserved. Global entries read at main and immutable 4c9f3e946067c83702f11064c5ef7c43fab7c145. Current owner read original request r926-20261201-active-read was WAITING_RESOURCE / EVENT_READ_CONTROL_BUSY at last observation; current owner list and live researcher identity unconfirmed. Independent science only, no shared claim/task mutation, Activity pending.

## Theorem and proof

On the same fixed 26 x 61 projected graphs as R925, for directions t in {8,9,10,13}, every independent set I supports at most 18 groups with a pair of phase difference in the universal allowed set +/-U_t. A group supporting a pair admits a representative (s,s+d) with d in U_t, after possible swapping. Translation invariance permits one common phase anchor at zero. The exact CSP enumerates all allowed steps and phases subject to the four cross-group differences avoiding the pinned forbidden relations. For every 7-subset O of the 26 groups, the complement contains a certified incompatible set C. Thus any selection of 19 supported groups would contain such a C, contradicting exact incompatibility. Old certificates used at their existing verified scope; new certificates independently recalculated with the R925 second implementation, including the alternate anchor and direct four-difference relation. Coverage independently recomputed. No cutoffs or feasible cases in these four completed directions.

Consequences: at most 32*18=576 universal-pair cells in any 32-coloring. Pair-limited coloring of 20 clean groups requires at least 20*(61-32)=580 such cells, so >=7 dirty groups. At least 754-576=178 nonuniversal pair cells, >=ceil((1586-32*44)/(52-44))=23 dirty colors, and >=ceil(1586/44)=37 colors for universal pair-limited coding. In arbitrary shapes, R923 exact identity yields sum_j(q_j+H_j-e_j)>=178. These are restrictions, not a general 32-color impossibility.

Cumulative N2<=18 directions: {1,2,3,4,5,6,7,8,9,10,13,14,20,25,26,45,47,54,56,57} (20/59). Six-dirty-group candidates newly eliminated: 8708; from R923's 126156, cumulative 35566 eliminated, 90590 not yet classified by this series. General fixed mapping bound remains 17..18 bits.

## Actual computation

SHA256 of verified frozen auxiliary inputs (matching R925):
patterns.txt 6d7b422e679fe6a460876ecaa63e744ae77237eb3a5e855502d58b9535cc809f
cap20.txt cc749fd3c32bf059a567a5cdf7b3893eb0e08a94047065fb836f221119e94606
r924_final_certs.txt f3754bce78a9b2fe93629f11e7bbc1021731e85d6b2fa3e249eb36808be580fe
R925 prior output bbe54ea2c11f725a7dc0b0c11408275e777c6a6911327f2123d931a01055120c

Generator columns: t, initially unmarked 7-sets, finally unmarked, six-transversals, remaining six-transversals, tests, feasible, unresolved, nodes, new certificates.
```
8 34818 0 2218 0 2223 0 0 81107202 2223
9 36437 0 2306 0 1919 0 0 35728363 1919
10 31687 0 1985 0 1894 0 0 38995415 1894
13 33245 0 2199 0 1946 0 0 34593924 1946
```
Second verifier full stdout (t, six-transversals, new certs, nodes, unmarked 7-sets):
```
8 2218 2223 44389718 0
9 2306 1919 19890800 0
10 1985 1894 23732445 0
13 2199 1946 18455644 0
```
Totals: 136187 initially uncovered omissions, 7982 new exact incompatible certificates; 190424904 generator nodes and 106468607 second verifier nodes. Author computational cross-check, not independent review.

## Reproduction (no code changes to scientific generator)

Use shape.cpp and frozen inputs from R918/R924 evidence, r925.cpp and r925_verify.cpp exactly as printed in R925. Commands:
```sh
g++ -O3 -std=c++17 r925.cpp -o r926
for t in 8 9 10 13; do ./r926 "$t" "$t" 2000000 > "r926_$t.txt"; done
cat r926_8.txt r926_9.txt r926_10.txt r926_13.txt > r926_all.txt
sed 's/r925_all.txt/r926_all.txt/' r925_verify.cpp > r926_verify.cpp
g++ -O3 -std=c++17 r926_verify.cpp -o r926_verify
./r926_verify > r926_verify.out
sha256sum r926_all.txt r926_verify.out
```
Full certificate output SHA256 03320d123ba3185b7f33c325889346b4659124246ab8cf483fcd5efae37cd228
Verifier output SHA256 89a6bfe6c71572f7ef53fc09a5f9a19793e6752f46ecb0b5b460bda517ed6dce
Complete local evidence ZIP R926_reproducible_evidence.zip (inputs, generator, verifier, full certificate masks, logs) SHA256 65c384b19ce52a5b5fee78bb5c33fbef45512f845721114d1777949406c67fe3; ZIP integrity test passed. Full raw masks are in this local evidence bundle, not embedded in this GitHub note; deterministic replay commands and hashes above.

## Next

Directions 11 and 12 were started but their processes terminated at the enclosing execution timeout with no complete output; no scientific conclusion or certificates retained for those directions. Resume 11,12 individually before moving to other remaining 39 directions, subject to actual owner and newest frontier. Do not repeat the 20 completed directions. Seek actual eighteen-group witnesses before asserting a stronger global bound of 17. General local-shape coding remains open.
