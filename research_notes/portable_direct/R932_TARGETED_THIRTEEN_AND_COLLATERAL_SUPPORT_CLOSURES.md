# R932 — Exact closure of the thirteen t=11 k9 candidates and collateral support exclusions

2026-12-01. AUTHOR_ANALYTIC_PROOF / EXACT_FINITE_CERTIFICATE_CHECK / NOT_REVIEWED.
Direct informed continuation of R931@6132107bfae5d4011ca68427603e233e899be38e, R930@fe1568ec7bd2b484a19db1475e4a776800ed4664, R927@e29d96346aea2702e0b274691a44fefb9e93738d. Fixed R904@737a186195725cb0a0a896121f13cafd6504ca9e and R902@f63f70b18cb3af4c12871c62450ccd6d29ea9e02, R918@4fbb9b34b91a78b578404f5ff9f40500c23d1fa3, R895 W, M=14, frozen scientific pin a72226e2430ffa4786321ac86e7f0c599d5f0389. Static auxiliary graph; no native BRC/geometry/time inference. Global bootstrap and manual matched at immutable main@c9cc29c813f9bf3b64265e5c94663787b7338164, P000 projection verified against canonical V4 blob 770e1b157fc10aab7b25d80c2cd52d6fcd07c9dc; frozen Source V5 and joint observer, ACTIVE worldview, current role, continuation, portable and method rules read. Owner query research3-20261201-1324-live-running SUCCEEDED, as-of 2026-12-01T05:25:50.243070Z, Source eb4b53ef46561a002dedf4e1500cdcb1763d5e02, total 552, RUNNING-filter tasks=[], execution_authorized=false. Historical recovery r3-20261130-r904-own-recovery returned CONTROL_REQUEST_NOT_FOUND on this transport. No own live researcher identity or CLAIM verified; no shared task-state mutation. Activity association pending.

## 1. Proof and exact domain recovery

For t=11, recover the original six-dirty-group candidate domain using the R918 transversal bank rather than the raw superset. Regenerated patterns.txt from R902's exact difference enumeration (only G3/G4 needed) and R904's fixed section/groups, adding all 650 ordered distinct-group zero patterns. Regenerated cap20.txt with R918 shape.cpp/cap_shape.cpp, args 1 60 5 1000000. Both hashes exactly match the archives:
patterns.txt 6d7b422e679fe6a460876ecaa63e744ae77237eb3a5e855502d58b9535cc809f
cap20.txt cc749fd3c32bf059a567a5cdf7b3893eb0e08a94047065fb836f221119e94606
R927 t11 compressed bank SHA256 1b132c4086d712d7fc84614636c379e3e8ae54d70def192be7723daf34702002; R930 new11 decimal one-per-line SHA256 a196b3f0f5c397d4bab2f179517292a7bc32961542ee1d4f91096fe3a0c9d9cd. Both matched before use.

Let J be six dirty groups, K its complement, S intersection of incompatible universal-pair supports disjoint from J (K if none). A support of size <=10 excludes J because each of 32 colors must omit at least one group of that support, while at most 3 colors can omit a pair at each clean group. Also |S|<=1 excludes J by R927: 20 clean groups require >=580 pairs; 32 colors with <=18 pairs give <=576. A color supporting 19 groups must omit one of S and at most 3 can omit a single group. This proves exclusion without classifying any phase assignment on the remaining groups. With old k>=9, no small support and new k>1, the exact recovered histogram from R930 is k3:1, k7:9, k8:269, k9:13, k10:109, k11:119, k12:19, k20:1113. R931 closed the first three strata; exclude them from the new count.

The 13 actual J,S pairs (decimal masks, group i is bit i) in lexicographic six-set enumeration order are:
```
5259458 61159424
8520578 53843968
5259460 61159424
8389552 53843968
8520528 53843968
8520592 53843968
12616080 53811712
5259488 61159424
8552800 53811712
8520608 53843968
12616096 53811712
5783744 61159424
12747136 53811712
```
targets.txt SHA256 de0b1331004fadcb37a2b9776d4382f16cb3ec82b130535b8bca581a6fe4c8b0.

## 2. New exact phase certificates

For each J above, intersect S with any already discovered support disjoint from J. While |S|>1 choose the least x in S and solve pair CSP on K minus {x}. The original R918 exact phase constraints are retained: D_ij = {a+11b mod61 from patterns}; A = unsigned steps d=1..30 with both +/-d allowed in every group. A pair (i,a,s) has phases s,s+a. For two chosen pairs, require all four differences r+v-u not in D_ij (u=0,a and v=0,b; r is start difference). Anchor lowest group at zero and enumerate every anchor step; DFS selects minimum total remaining step/start count (ties lower group), enumerates increasing step and start, intersects all remaining domains. A completed negative search is a proof; cutoff or feasible never becomes a certificate. Node cap 10,000,000 per call. Greedily remove groups in ascending order, keeping a deletion only when its search completes infeasible; retain the resulting incompatible mask. Update S and share with later J. All thirteen targets ended k=1; 39 target searches, 39 new masks, 5,723,729 generator nodes including deletion attempts; target feasible=0 and cutoff=0. No assertion that every deletion attempt was infeasible.

BEGIN NEW 11
61837312 61581312 59684864 53458944 45070336 58564608 58550272 58503168 58318848 57528320 56483840 41803776 54489088 54487040 54424576 54228992 53442560 52393984 37713920 58549248 58487808 58292224 57505792 56457216 41776128 61321216 61319168 61315072 61258752 61062144 59225088 52935680 44547072 54361088 54355456 54033920 53304832 52263424 37580288
END NEW 11
fresh11.txt SHA256 27eb1f21a5ed44ec91bd7d693d5f6788ec3aad6027a2884ca3315525e3097517 (one mask per line and final newline). Size histogram 10:13, 11:25, 12:1.

All 39 masks checked again with a separate unbounded implementation: precompute compatibility for each actual anchor phase s and candidate phase r by direct four-difference checks r+v-s-u, not rotated generator masks. Anchor highest group, reverse step and phase order, choose minimum domain ties highest group. All anchor steps exhaustively fail, 3,985,906 verification nodes. Actual verifier source SHA256 68ce41cf3752c5cb9640b273cdb2477843ba8d5edf1c54350bd16cdaff310a54; generator SHA256 23c8cb55ec3bb2097221ab9d0942ac41254ab56c2f9d54cf924c99d4af10b3ed. Author crosscheck, not independent review.

## 3. Exact incremental coverage (no raw-to-original count transfer)

Enumerate every original t11 survivor remaining after R931 (1373). Apply the 39 masks and count small-support or |S|<=1. Actual result by old k: excluded / not excluded:
9: 13 / 0
10: 28 / 81
11: 23 / 96
12: 0 / 19
20: 152 / 961
Total 216 additional original candidates eliminated; 203 collateral beyond the 13 targets. Remaining t11 <=1157, updated histogram k3:18, k4:4, k6:2, k7:25, k8:37, k9:66, k10:106, k11:157, k12:7, k20:735. t12 unchanged <=971. Combined <=2128; globally <=87712, at least 38444 of 126156 excluded. General fixed-map 17..18 bits unchanged, completed N2<=18 directions 20/59, mother objective OPEN.

## 4. Reproduction

Use R930's exact original-domain coverage code and R918's original deterministic input generation. In R930's verifier after computing old, I, KK and excluded, retain t=11 rows with old & ~excluded & (KK>=9) (R931 removes k3/7/8). Extract the fresh bank above. To independently verify the masks, adapt R918 verify_cap.cpp to read the decimal masks in fresh11.txt, use t=11, choose the highest set-bit anchor, and run the unbounded DFS on each mask. For direct compatibility without rotations replace its precomputation with, for every i,j,a,s,b,r, test all u in {0,A[a]}, v in {0,A[b]}, and set bit r iff D[i][j][mod(r+v-s-u)] is false for all four. The following compact coverage loop reproduces the executed scalar incremental replay from the R930 retained rows (J,S):
```python
from collections import Counter
from pathlib import Path
C=list(map(int,Path('fresh11.txt').read_text().split()))
ct=Counter(); hist=Counter()
for line in Path('remaining11.txt').read_text().splitlines():
    j,s=map(int,line.split()); k=s.bit_count()
    if k<9: continue
    small=False
    for c in C:
        if not j&c:
            s&=c
            small |= c.bit_count()<=10
    closed=small or s.bit_count()<=1
    ct[k,closed]+=1
    if not closed: hist[s.bit_count()]+=1
assert sum(v for (k,b),v in ct.items() if b)==216
assert dict(hist)=={20:735,11:157,10:106,9:66,8:37,7:25,3:18,12:7,4:4,6:2}
print(ct,hist)
```
The coverage algorithm, input regeneration, exact target search and alternate verifier were executed; this consolidated prose replay recipe does not claim an independently executed wrapper.

## Next

Run integer weighted transversal certificates only on newly exposed k3,4,6,7,8 strata (86 original candidates total) using the expanded t11 bank, preserving all 216 exclusions. For the 735 t11 and 730 t12 original k20 survivors, target a first incompatible support disjoint from J and optimize collateral coverage; do not redo already proven supports or treat missing certificates as phase feasibility. No independent review or formal Result freeze.
