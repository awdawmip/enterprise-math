# R930 — Original transversal recovery, exact capacity limit, and closure of the remaining nonempty-intersection strata

2026-12-01. AUTHOR_ANALYTIC_PROOF / EXACT_FINITE_AUXILIARY_CHECK / NOT_REVIEWED.
Direct informed continuation of R929@5c5cf25cc7df47a224f03a6e018196205348bcc1, R928@1fee8ee42c512e0080f2ad6c9a3c1925bd489060, R927@e29d96346aea2702e0b274691a44fefb9e93738d. Fixed R904@737a186195725cb0a0a896121f13cafd6504ca9e, R895 W, M=14, scientific pin a72226e2430ffa4786321ac86e7f0c599d5f0389. Static auxiliary finite-field graph, not a native BRC operation or geometry inference. Global entries verified at immutable main@5cf4f367b0790f6fec55524d69f68ba779374543 (blobs 25ae05640c7920104820dba91a1df5e9fafca25e, 108cd58e0458070b5f1a8171d2f66c8c3d0aa613); global P000 V4 770e1b157fc10aab7b25d80c2cd52d6fcd07c9dc, frozen Source P000 V5 dc84bdae6595b5e237a2ad50d8b21916adb2e447, joint observer 3923890d77a02d84b772f789e6912dd14f220d14; ACTIVE worldview, task role, portable, continuation and method rules read. Control read original research3-20261201-0322-running SUCCEEDED, as-of 2026-12-01T03:23:37.995248Z, Source 3d4e2c2bb3b9aadb2fa8db3ed88b9835f3568b03, inventory 552, RUNNING-filter tasks=[], execution_authorized=false. Historical own recovery request r3-20261130-r904-own-recovery returned CONTROL_REQUEST_NOT_FOUND on present transport. No verified own live researcher session/CLAIM; no shared Task state mutation; Activity association pending.

## 1. Exact limit of the residual omission-capacity relaxation

Use R929's K (20 clean groups), F nonempty family of incompatible universal-pair supports disjoint from the six dirty groups, S=intersection F, k=|S|, R=K minus S. In the relaxed capacity-3 packing of omission hitting sets, 32 sets are possible iff R admits m=32-3k hitting sets with capacities <=3 when m>0. This follows from R929's exact direct-sum identity (add three copies of each singleton in S; for the converse discard all sets meeting S and retain m). This is an equivalence for the relaxation ONLY. For m<=0 singleton copies alone suffice.

For m>=3 the latter test is exactly equivalent to the existence of labels P_v subset [m], |P_v|=m-3 for each v in R, such that intersection_{v in C minus S} P_v is empty for each C in F. Proof: enlarge the set of hitting-set indices containing each v to exactly three, if necessary, which preserves all hits. P_v is the complementary set of indices. Conversely for each i define H_i={v:i not in P_v}; each H_i hits every residual edge and each vertex is in three H_i. This gives exact capacity and edge coverage. Empty residual edge is immediately impossible for m>0. For m=1 or 2, copies of all R suffice whenever all residual edges are nonempty.

At k=9, m=5, label each of the eleven residual vertices by one of ten 2-subsets of [5]. Each residual 2-edge imposes disjoint labels, i.e. a homomorphism into the Petersen graph KG(5,2); larger edges require empty common intersection, not pairwise disjointness. Thus a triangle of residual 2-edges is an immediate obstruction, but in general the full hyperedge condition is required. This is a complete integer test of the relaxation, beyond the fractional dual test of R929.

Exact enumeration of ALL raw k=9 candidates from the R927 bank (before the original R918 transversal filter):
t | raw | small certificate | exact packing impossible after small filter | exact packing witness
11 | 13574 | 13172 | 138 | 264
12 | 11180 | 10983 | 36 | 161
The complete DFS anchored one vertex's 2-subset by color symmetry; all other vertices enumerated all ten labels, pruning only an edge whose last vertex is assigned and whose label intersection is nonempty. Minimal residual edges suffice because any superset then also has empty intersection. Each successful assignment was checked on the minimal edge family. DFS nodes 3858 and 2112. The numbers agree exactly with R929's fractional exclusions. Consequently no stronger argument using only this capacity-3 relaxation can eliminate the 425 remaining raw k9 candidates. At k10, m=2, any residual family with no empty edge admits two copies of R, so the 765 nonsmall raw candidates necessarily survive this relaxation. None of these relaxed witnesses asserts a realizable phase coloring. This finding avoids unproductive repeated dual search.

## 2. Recovery of exact original candidate domain

Rebuilt patterns.txt from R902's exact difference enumeration and R904's fixed section and groups, then cap20.txt using R918's deterministic shape.cpp and cap_shape.cpp. Both actual SHA256 values are EXACTLY the archived hashes:
patterns.txt 6d7b422e679fe6a460876ecaa63e744ae77237eb3a5e855502d58b9535cc809f
cap20.txt cc749fd3c32bf059a567a5cdf7b3893eb0e08a94047065fb836f221119e94606
No new search for the 804 R927 certificates was performed; their archived compressed banks were decoded and hash-verified. On each direction enumerate all C(26,6)=230230 J, retain precisely the J hitting every R918 certificate. Recovered R927 original histograms EXACTLY (2706,2300 original candidates). In the remaining R929 domain (k>=9), every one of the 108 original k9 candidates is eliminated by a previously verified R927 certificate of size <=10 disjoint from J. Likewise 172 of 185 original k10 candidates are eliminated (21 in direction 11, 151 in direction 12). These are new original-domain exclusions, not new phase certificates. No use of raw supersets as original counts.

## 3. New targeted phase certificates

Target remaining thirteen original k10 candidates in direction 12 and all 27 original k11 candidates in direction 11. For each J, compute current intersection S of certificates disjoint from J. For x in S solve the exact R918 universal-pair CSP on K minus {x}; anchor first group at phase zero, enumerate all unsigned allowed steps and translated phases, retain four-difference compatibility. On completed infeasibility greedily delete groups while preserving exact infeasibility; update the shared certificate bank. Stop each J when |S|<=1, which is sufficient by R927's residual capacity theorem. This does not require closing all 19-subsets or any 18-support theorem.
Actual results:
t targets closed tests feasible cutoff generator nodes new certs
11 27 27 59 0 0 12685130 59
12 13 13 25 0 0 9669942 25
All 84 new certificates separately rechecked by direct four-difference compatibility, last-group anchor, reverse group/step/phase order, unbounded DFS; 9241388 and 5015306 verification nodes. Author cross-check, not independent reviewer. Exact new masks are below (decimal uint32, bit j=group j, one per line in generator order).

BEGIN NEW 11
62255104 62253056 62191616 61995008 61208576 60160000 53868544 45479936 62225408 62222848 61957632 62159360 61176320 60127744 53836288 45447680 62240768 62235648 62176256 61979648 61193216 60144640 53853184 45464576 62224640 62223616 60124416 62160128 61963520 61177088 53837056 45447296 62248960 62247936 62245888 62181888 61987840 61201408 60152832 53861376 45472768 62216704 62215680 62213632 62152192 61955584 61169152 60120576 53829120 45440512 62208512 62207488 62205440 62144000 61947392 61160192 60112384 53820928 45432320
END NEW 11
BEGIN NEW 12
60682240 60680192 60667904 60422144 60160000 59635712 52295680 43906048 60649984 60647936 60627456 60389888 60127744 59603456 52263424 43858432 60651776 60650752 60648704 60636416 60390656 60128512 59604224 52264192 43875584
END NEW 12
SHA256 of decimal one-per-line files including final newline:
new11.txt a196b3f0f5c397d4bab2f179517292a7bc32961542ee1d4f91096fe3a0c9d9cd
new12.txt 2611da530bfb6c6c83d75d8b4d336dda632e06178ced0152122be1e80e771f90

## 4. Exact original-domain coverage

Recomputed the original transversal filter and certificate intersections using vectorized NumPy and a separate scalar traversal of every six-set. Both returned identical counts:
t old k R929 remaining new exclusions
11 9 49 49
11 10 21 21
11 11 27 27
11 20 1658 6
12 9 59 59
12 10 164 164
12 20 1014 43
Total: 369 additional original candidates excluded (280 by preexisting small certificates, 40 targeted closures, 49 collateral from new bank). R929's remaining 2992 in these two directions becomes 2623 (1652 + 971); all original k9/10/11 strata closed. Globally 88576 -> at most 88207; cumulative excluded 37949 of 126156. No change to completed global N2<=18 directions (20/59), general fixed-map 17..18 bits or unrestricted local shapes.

Among remaining candidates, counts by updated k:
11: k3 1, k7 9, k8 269, k9 13, k10 109, k11 119, k12 19, k20 1113.
12: k10 167, k11 36, k12 38, k20 730.
Hence 780 now have partial certificate coverage; 1843 still have no disjoint new/old R927 support. These are upper bounds on unclassified candidates, not feasible colorings. Do not redo the 369 exclusions.

## 5. Reproduction (fixed-source reuse)

Regenerate patterns.txt as in R902/R904/R918; the actual run used a consolidated C++ version of R902's visit/rec and R904's pattern construction with the identical fixed S, groups and W, adding the 650 ordered distinct-group zero patterns. Assert the two input file hashes above. Compile R918 shape.cpp and cap_shape.cpp exactly as printed, run cap_shape 1 60 5 1000000. Read the immutable R927 and this note as r927.md, r930.md. The following consolidated verifier reproduces the original-domain counts from those fixed files; the vectorized and scalar versions were executed separately in the author run. The consolidated extraction wrapper is not separately executed.

~~~python
import itertools as it, numpy as np, collections as co, hashlib, base64, zlib, re
from pathlib import Path
ALL=(1<<26)-1
J=np.array([sum(1<<i for i in a) for a in it.combinations(range(26),6)],dtype=np.uint32)
assert len(J)==230230
assert hashlib.sha256(Path('cap20.txt').read_bytes()).hexdigest()=='cc749fd3c32bf059a567a5cdf7b3893eb0e08a94047065fb836f221119e94606'
assert hashlib.sha256(Path('patterns.txt').read_bytes()).hexdigest()=='6d7b422e679fe6a460876ecaa63e744ae77237eb3a5e855502d58b9535cc809f'
prev=Path('r927.md').read_text(); note=Path('r930.md').read_text()
for t,n,h,nh,expected in [
 (11,365,'1b132c4086d712d7fc84614636c379e3e8ae54d70def192be7723daf34702002','a196b3f0f5c397d4bab2f179517292a7bc32961542ee1d4f91096fe3a0c9d9cd',(1755,103,1652)),
 (12,439,'6f36ca2c7ca636899e3300a9ecac07c986525a11a74b8c0219c052614145b796','2611da530bfb6c6c83d75d8b4d336dda632e06178ced0152122be1e80e771f90',(1237,266,971))]:
    line=re.search(r't='+str(t)+r', count=.*?\nheader:[^\n]*\n([A-Za-z0-9+/=]+)',prev).group(1)
    b=base64.b64decode(line);assert hashlib.sha256(b).hexdigest()==h
    C=list(map(int,np.frombuffer(zlib.decompress(b),dtype='<u4')));assert len(C)==n
    new=list(map(int,note.split('BEGIN NEW '+str(t)+'\n',1)[1].split('END NEW '+str(t),1)[0].split()))
    raw='\n'.join(map(str,new))+'\n';assert hashlib.sha256(raw.encode()).hexdigest()==nh
    Path(f'new{t}.txt').write_text(raw)
    vals=list(map(int,next(x for x in Path('cap20.txt').read_text().splitlines() if x.startswith(f'{t} ')).split()));cur=5;B=[]
    for _ in range(vals[2]):
        z=vals[cur];cur+=1;B.append(sum(1<<i for i in vals[cur:cur+z]));cur+=z
    assert cur==len(vals)
    orig=np.ones(len(J),dtype=bool)
    for c in B:orig&=(J&c)!=0
    I=ALL^J;small=np.zeros(len(J),dtype=bool)
    for c in C:
        d=(J&c)==0;I[d]&=c
        if c.bit_count()<=10:small|=d
    K=np.array([int(x).bit_count() for x in I]);old=orig&(K>=9)
    for c in new:
        d=(J&c)==0;I[d]&=c
        if c.bit_count()<=10:small|=d
    KK=np.array([int(x).bit_count() for x in I]);excluded=old&(small|(KK<=1))
    assert (int(old.sum()),int(excluded.sum()),int((old&~excluded).sum()))==expected
    H=co.Counter(zip(map(int,K[old]),map(int,KK[old]),map(bool,excluded[old])))
    scalar=co.Counter()
    for j in map(int,J):
        if not all(j&c for c in B):continue
        cs=[c for c in C if not j&c];s=ALL^j
        for c in cs:s&=c
        k=s.bit_count()
        if k<9:continue
        cs += [c for c in new if not j&c]
        for c in cs:s&=c
        scalar[k,s.bit_count(),s.bit_count()<=1 or any(c.bit_count()<=10 for c in cs)]+=1
    assert scalar==H
    print(t,expected,sorted(H.items()))
    np.savetxt(f'remaining{t}.txt',np.column_stack((J[old&~excluded],I[old&~excluded])),fmt='%d')
~~~

For independent author revalidation of new certificates use R918 verify_cap.cpp's direct four-difference compatibility construction and DFS, replacing its cap20 row loop with t in {11,12}, reading decimal masks from new{t}.txt. For each mask m choose highest set bit anchor, remove it, and for every anchor step a initialize remaining Dom[i]=compat[anchor][i][a][0]; assert !dfs(m_without_anchor,dom). Run without cutoff. The actual new verification source SHA256 26ec1ad2fdab2e3a3e714fafad469f43e1bc894ec6958c15774948692309ed19. Actual coverage source SHA256 d7b61158c12a614d0bac23b3c750e3a8b945e221f894861eaec2b40af2ef4ce9. Remaining frontier file SHA256 5f87a9018465c9c0be89cc2172a97525f840e2d4b1056070fc5d6e94eaec342c (11), 12de434b4f4bf9149c5aca617e436638eac7c9e5dc63dc63f565b737f4d1e0fa (12). The supplied masks plus fixed inputs and verification algorithm suffice to reproduce the exclusion without reproducing the heuristic discovery order.

Exact k9 relaxation replay: in the coverage program before adding new certificates, enumerate (K==9)&~small on the full raw J domain. For each j,s let R=ALL^j^s, residual edges={c^s:c in C and c&j==0}. Keep inclusion-minimal edges, sorted by (size,mask). Assign vertices in decreasing number of incident two-edges then decreasing total incidence then increasing index. Anchor first vertex to label 3 (bits 0,1); for later vertices enumerate every 2-subset of five labels in lexicographic combination order; intersect all incident edge labels, starting at 31. Reject only when the last vertex of an edge is assigned and the intersection is nonempty. On completion verify every edge intersection zero. This was executed for every 402+197 nonsmall raw candidate. Feasible witness rows (j,s, comma-separated labels for increasing residual vertex) SHA256 1a79dbcaf833c02ab50a812f67fc647e7ad61009ebbe9e020b9b8bbe35c4be08 and 89ba151c7ab2007c7f695aaf67a0322d3e69c52462e752fb615a0d290c56fd4c. The exact capacity classification is diagnostic and not needed to certify the 369 original-domain exclusions.

## Next

Reuse the exact original filter and the 84 new masks, not raw counts. First apply R929's weight certificates / exact capacity test to the 780 newly partially covered candidates; for remaining k9/10 distinguish the integer relaxation from actual phase compatibility. Then seed targeted phase CSP on the 1843 certificate-free candidates, reusing the banks and avoiding already proven supports. The mother objective remains OPEN; no native BRC result, Result freeze, independent Review or acceptance asserted.
