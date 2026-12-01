# R934 — Exact original-domain k8 intersection and targeted phase closure

2026-12-01. AUTHOR_ANALYTIC_PROOF / EXACT_FINITE_CERTIFICATE_CHECK / NOT_REVIEWED.
Direct informed continuation of R933@e115f266f83af378edd365ee67bdd023cd6c893c, R932@dddf4fae6d1c64130dd4f0c62f946c5292824bcf, R930@fe1568ec7bd2b484a19db1475e4a776800ed4664, R927@e29d96346aea2702e0b274691a44fefb9e93738d and R918@4fbb9b34b91a78b578404f5ff9f40500c23d1fa3. Fixed R902@f63f70b18cb3af4c12871c62450ccd6d29ea9e02, R904@737a186195725cb0a0a896121f13cafd6504ca9e, R895 W, M=14, frozen science a72226e2430ffa4786321ac86e7f0c599d5f0389. Static auxiliary finite graph, no native BRC computation or geometry/time inference. Global canonical entry blobs verified at immutable main@3fee3162fadc195480ad6137b2c5af7bca99e21e; global P000 V4 blob 770e1b157fc10aab7b25d80c2cd52d6fcd07c9dc, frozen Source P000 V5 dc84bdae6595b5e237a2ad50d8b21916adb2e447, joint observer and residual preservation, ACTIVE worldview, task role, portable and current normative rules consulted. No scientific rebase. Previous owner request research3-20261201-1421-live-running now SUCCEEDED. Fresh research3-20261201-1520-live-running SUCCEEDED as of 2026-12-01T07:20:52.294588Z, Source b02becda5a418de12bbbc66c8aad59a11101cee8, 552 tasks, RUNNING-filter tasks=[], execution_authorized=false. Historical own recovery r3-20261130-r904-own-recovery returned CONTROL_REQUEST_NOT_FOUND on this transport. No verified live own identity/CLAIM; independent research, no shared task mutation; Activity association pending.

## 1. Exact original-domain intersection

Reconstructed R902 G3/G4 masks and R904 section/grouping. 26,751,368 oriented even-L1 differences, eligible 17,628/52, witnesses 13,342/664, 650 ordered distinct-group zero patterns; 12,670 unique oriented patterns with reversal check. Regenerated the exact original cap20 filter using R918 shape.cpp and cap_shape.cpp, args 1 60 5 1000000. Both actual SHA256 values match the frozen archives:
patterns.txt 6d7b422e679fe6a460876ecaa63e744ae77237eb3a5e855502d58b9535cc809f
cap20.txt cc749fd3c32bf059a567a5cdf7b3893eb0e08a94047065fb836f221119e94606
R927 t11 compressed bank and R930/R932 decimal banks (365+59+39 masks) separately hash-verified against R933.

For t=11 enumerate all 230230 six-sets J. Retain J hitting every R918 certificate; precisely 2706. With K=all groups minus J, intersect disjoint masks in each bank prefix, initially S=K. Retain old and intermediate k>=9, no disjoint mask of size <=10, final k>=2; recovers the exact R932 histogram (1157). R933 already excludes the 49 original rows with k<8. On the remaining 37 original k8 rows replay R933's 26 weight patterns with exact subthreshold tests and six capacity witnesses with exact membership and capacity checks. Exactly 19 excluded, 18 integer-relaxation feasible. No additional claim about raw 869 cases needed. The 19 J masks, in lexicographic six-set order:

BEGIN WEIGHT EXCLUSIONS
12585121 12617761 12617793 12617985 12584986 12617738 12585010 12617740 12585128 12617768 12617800 12617992 12585184 8556640 12585376 8554784 12617920 8554048 12618112
END WEIGHT EXCLUSIONS

SHA256 decimal one-per-line with final newline: 8ac6a83563a5b0d9ce7fe1f83d2cdbc70060d84a717ae607e74fe7f8c22cdde2.
Remaining target pairs J,S:
BEGIN TARGETS
12599427 52770816
20987974 44382208
12599434 52770816
20988002 44382208
12599458 52770816
12599490 52770816
12599682 52770816
5276034 52779008
20987988 44382208
5276036 52779008
20988016 44382208
16941616 37056512
12599504 52770816
16941648 37056512
12599696 52770816
5276048 52779008
16941664 37056512
5276064 52779008
END TARGETS
targets.txt SHA256 26e579410de9cafbf28e401090a58b0cc3a00fffc588bb55a4fc890ef0065ccc.

## 2. New phase proof certificates

Use exact R918 four-difference compatibility, t=11 universal unsigned steps {1,9,12,13,14,18,24}. For each target J,S, intersect with already found disjoint new masks; while |S|>1 choose least x in S and solve universal pair CSP on K minus {x}, anchor lowest group at start zero, enumerate every anchor step, use minimum surviving domain then least group, increasing step/start. Per-call node cap 10000000, retain only completed infeasibility. Greedily delete groups in ascending order, retaining a deletion only when completed infeasible; save mask and update S. Every target is closed, some by sharing prior new certificates; 23 target calls, all infeasible, no target cutoff or feasible result, 2746929 total generator nodes including deletion attempts. The 23 masks, bit i = group i:

BEGIN NEW 11
54497280 54495232 54433792 52148224 37730304 46112768 46108672 46045184 45854720 44019712 61826048 61814784 61762560 61561856 59732992 45053952 50161664 50156544 50148352 50097152 49903616 49117184 48067584
END NEW 11

fresh.txt SHA256 4f852dac8adf05afa2f19c6667157f29e695aa439325e51e2f451297ea9d27b3 (decimal one per line and final newline). Sizes 10:9, 11:14. Separate unbounded author verifier precomputed all actual phase compatibility by direct four-difference checks r+v-s-u, not rotations; anchored highest group, descending group tie, step and phase order. Every mask exhaustively infeasible, 1818514 verification nodes. The proof uses only these completed negative searches, never heuristic cutoffs. R927 capacity then excludes J if |S|<=1 or a disjoint certified support has <=10 vertices: the latter would require 32 omissions within total capacity <=30; the former permits at most 3 colors with 19 clean pairs and all other colors <=18, less than 580 required pairs. No actual coloring inferred from a relaxed witness.

## 3. Exact coverage, no double counting

After removing the 19 weight exclusions and already closed R933 low strata, replay the new bank on all original t11 survivors. Old k: new phase exclusions / not excluded:
8:18/0
9:20/46
10:16/90
11:20/137
12:0/7
20:25/710
99 phase exclusions, including 81 collateral beyond the 18 targets. Combined 118 new original exclusions; all 37 old k8 rows closed. Independently traversed all six-sets in scalar Python, applying original filter and bank prefixes without the vectorized candidate arrays; identical counts.
Updated t11 remaining histogram: k3:3, k7:8, k8:24, k9:59, k10:80, k11:173, k12:7, k20:636; total 990. Note the 24 new k8 are newly exposed, not survivors of the old k8 layer. t12 unchanged 971; combined <=1961. Global remaining <=87545 of 126156, cumulative >=38611 excluded. Fixed-map general 17..18 bits unchanged, completed N2<=18 directions 20/59, mother objective OPEN.

## 4. Reproduction / exact certificate evidence

Reuse R902 and R904 listings for patterns (G3/G4 only, append 650 distinct-group zero edges) and R918's exact cap_shape generator. Verify the two archived hashes above. Save immutable R927, R930, R932, R933 and this note as r927.md, r930.md, r932.md, r933.md, r934.md. R933's exact extraction and weight/witness replay provides old,new,extra,B (B parsed from R930's cap20 row), J,S,k0,k1,k2,small,P,W. For the original-domain intersection set orig by testing all B, and in R933's raw filter include orig; enumerate only k2==8. Verify the 19 J and 18 J,S lists above by the exact R933 test. For replay of phase certificates use R918 verify_cap.cpp with its row loop replaced by t=11 and reading the new decimal masks above; for each choose highest set-bit anchor, remove it, enumerate all anchor steps and assert no feasible DFS. Direct compatibility for each actual phase is obtained from the four differences r+v-s-u (u in {0,A[a]}, v in {0,A[b]}). Then the compact coverage replay below uses the original filter and three old prefixes, excluding the prior low strata and the 19 weight rows. It is an extraction recipe for the actually executed scalar/vector checks, not a claim that this merged wrapper was separately executed.

~~~python
from itertools import combinations
from collections import Counter
from pathlib import Path
import hashlib
def block(s,a,b):return s.split(a+'\n',1)[1].split(b,1)[0]
note=Path('r934.md').read_text()
X=set(map(int,block(note,'BEGIN WEIGHT EXCLUSIONS','END WEIGHT EXCLUSIONS').split()))
F=list(map(int,block(note,'BEGIN NEW 11','END NEW 11').split()))
assert len(X)==19 and len(F)==23
assert hashlib.sha256(('\n'.join(map(str,F))+'\n').encode()).hexdigest()=='4f852dac8adf05afa2f19c6667157f29e695aa439325e51e2f451297ea9d27b3'
# B, old, new, extra from immutable archives as above.
ALL=(1<<26)-1
ct=Counter(); hist=Counter(); rows=[]
for q in combinations(range(26),6):
    j=sum(1<<i for i in q)
    if not all(j&b for b in B):continue
    s=ALL^j; small=False
    for bank in (old,new,extra):
        for c in bank:
            if not c&j:s&=c;small|=c.bit_count()<=10
        if bank is not extra and s.bit_count()<9:break
    else:
        k=s.bit_count()
        if small or k<8 or j in X:continue
        cs=[c for c in F if not c&j]
        for c in cs:s&=c
        ok=s.bit_count()<=1 or any(c.bit_count()<=10 for c in cs)
        ct[k,ok]+=1
        if not ok:hist[s.bit_count()]+=1;rows.append((j,s))
assert ct=={(8,True):18,(9,True):20,(9,False):46,(10,True):16,(10,False):90,(11,True):20,(11,False):137,(12,False):7,(20,True):25,(20,False):710}
assert hist=={3:3,7:8,8:24,9:59,10:80,11:173,12:7,20:636}
assert hashlib.sha256(''.join(f'{j} {s}\n' for j,s in rows).encode()).hexdigest()=='c1804cfef8f806d83b47b3a6c5cfd0ec6a3d080db101fa2f09e465f9d8ac4764'
~~~

Actual local source SHA256: patterns.cpp 01a720b8b130398de2d7714695bae10060d2c88828d010e084c23d5eeb9f82f6; cover.py de5b054f09db53f1d1d49088100d6f9e137122915e2deaa9a8ea13309a847645; target.cpp 3c6be94ff4d64b1912695e1daa8c449d46bc33f7b8b279aa3f0b4ef73bfb3092; verify.cpp 3ae8674ece6b47ff0ac6e42345889e4744dbfbd6d534c3d56dad3e2c5aa92cd5. These hashes identify local executed versions; no claim they are separately uploaded. Immutable input listings, exact certificate masks, and exact verification/replay algorithm above are sufficient to reproduce the proof without reproducing heuristic discovery.

## Next

Apply weight/packing certificates to 35 newly exposed original low-stratum t11 rows (3+8+24) using the expanded bank; distinguish remaining original rows from raw supersets. Continue first-support discovery on t11 636 and t12 730 certificate-free k20 survivors, maximizing shared coverage; do not repeat existing phase certificates. Formal Result, independent review and native BRC attribution not asserted.
