# R929 — Weighted transversal capacity closes R927 strata k=3 through 8

2026-12-01. AUTHOR_ANALYTIC_PROOF / EXACT_FINITE_CERTIFICATE_CHECK / NOT_REVIEWED.
Direct informed continuation of R928@1fee8ee42c512e0080f2ad6c9a3c1925bd489060 and R927@e29d96346aea2702e0b274691a44fefb9e93738d. Retain R904@737a186195725cb0a0a896121f13cafd6504ca9e, R895 W, M=14, scientific pin a72226e2430ffa4786321ac86e7f0c599d5f0389. Global canonical entries at 588bd20c83b7c9913031b06db5c37a526fac1894, P000 projection canonical blob 770e1b157fc10aab7b25d80c2cd52d6fcd07c9dc; Source P000 V5 at frozen pin blob dc84bdae6595b5e237a2ad50d8b21916adb2e447; ACTIVE worldview and joint-relation observer preservation read. Current continuation/portable/method rules read. Auxiliary finite combinatorics only; no native BRC execution or native geometry inference. Owner inventory original request r3-20261201-1021-live-owners SUCCEEDED, as of 2026-12-01T02:22:26.862204+00:00, Source cab0d63fc9cc82af7999c180790cd7c512f50f63, RUNNING tasks=[]; execution_authorized=false. No verified own researcher session/CLAIM; no task state mutation; Activity association pending.

## Weighted transversal theorem

Use the R928 hypotheses: a proper 32-label coloring, at most two vertices per group-color cell, 20 clean groups K and six dirty groups J. Each color's omission O meets every certified incompatible support C disjoint from J; each clean group has at most 3 omission incidences (exactly 3-e_j). Let F be the nonempty family of such C, S=intersection F, k=|S|, R=K minus S. At most 3k colors can have O intersect S, so at least 32-3k colors must have O contained in R and hit every member of F.

For nonnegative integer weights w on R and positive integer q, suppose each hitting set H contained in R satisfies sum_H w >= q. Then
    (32-3k) q <= sum_{colors O subset R} sum_O w <= 3 sum_R w.
Thus 3(k q + sum_R w) < 32 q excludes J. Equivalently assign weight q on S and w on R, and count all 32 colors. A single C of size <=10 excludes J without any other computation, because all 32 omissions must meet C and its total capacity is <=30. This is a valid relaxation only; a non-excluded J is not a feasible coloring.

There is an exact combinatorial interpretation: the capacity-3 packing maximum of all nonempty hitting sets of F equals 3k plus the capacity-3 packing maximum of hitting sets of {C minus S:C in F} in R. Upper bound by partitioning packed sets according to whether they intersect S; lower bound by adjoining three singleton copies for each s in S. This concerns the relaxed packing with upper capacities, not exact physical colorings or exact omission margins. The integer-weight theorem is the elementary dual upper certificate for this packing. No claim of integrality of the fractional relaxation.

For a compact verifier let P be positive-weight support, Z=R minus P. Every subset of R of weight <q lies in Z union L for some L subset P of weight <q. Since meeting each C is monotone, it suffices to check that each such maximal zero-extended set misses at least one C. This gives a complete integer-only verification of a weight certificate, independent of any LP algorithm.

## Computation and scope

Reused ONLY the 804 immutable R927 masks (365,439); no new phase CSP. Enumerated all 230230 six-sets J per direction, intersected disjoint certificates, with intersection initially K. For k=3..8 all raw candidates excluded, as follows. Raw supersets include all original candidates of those strata by R928's argument: R918 base certificates meet original six-transversals; no R924-926 new certificate applies in directions 11,12. The unmarked extensions are exactly the intersection of remaining disjoint certificates.

t k raw small-cert weighted remainder original-count
11 3 19749 19661 88 0 173
11 4 18130 18088 42 0 245
11 5 6828 6671 157 0 82
11 6 8078 7585 493 0 85
11 7 9461 9241 220 0 32
11 8 5282 4880 402 0 56
12 3 22202 22186 16 0 257
12 4 18096 18040 56 0 260
12 5 10337 10220 117 0 102
12 6 7093 7027 66 0 29
12 7 6915 6851 64 0 11
12 8 6283 6233 50 0 39

Total raw 67528+70926=138454, ALL excluded; original 673+698=1371 newly excluded (do not count raw as original). R928 remaining 89947 -> at most 88576 globally; t11 2428-673=1755, t12 1935-698=1237, combined 2992. Complete directions remain 20/59; fixed mapping 17..18 bits unchanged.

Partial k=9,10 raw relaxation:
t k raw small-cert weighted unresolved
11 9 13574 13172 138 264
11 10 5447 5066 0 381
12 9 11180 10983 36 161
12 10 7978 7594 0 384
Do NOT claim additional original candidates from those partial strata without original transversal intersection. Raw k11 and k12 counts respectively 886/20 and 465/9; k20 117550 and 113742. No inference of impossibility when F empty. Earlier k<=2 already closed in original domain.

Actual first method: scipy.optimize.linprog on every minimal hitting set, objective minimize sum weights, nonnegative. For each successful candidate took q=1000, w=max(0,ceil(q*x-1e-7)); exact integer check of every minimal hitting set plus strict total bound. No reliance on floating optimality. 1540 and 405 positive certificates respectively across k3..9. Second independently implemented author verification enumerated all subthreshold subsets of positive support after extending by all zero vertices; 12339 and 4688 subset checks respectively, all passed. Third author replay used the 93 and 58 distinct original-coordinate weight patterns below, no solver, and reproduced exactly all weighted and unresolved counts listed above. No independent reviewer. The original raw JSON certificate generation hashes were 700a48f72912c3477dc028dd213d9e22aa38a25f1faffa725574d103816b0e82 and 4d91dd3c4c1bdda2d8ed5be3ece260c6dbb472db85f0a50326f13e3e50d53461 (provenance only; compact replay uses patterns instead).

## Compact exact certificate bank

Each 26-character string encodes a weight vector by increasing original group index. Hex digits index [0,167,200,250,334,400,500,667,750,800,1000]. Nonzero support must lie in R. The verifier below tests these certificates from scratch; it does not assume any candidate-to-pattern assignment.

BEGIN PATTERNS 11
00000000000066600000000000 00000000000066600006000000 00000000000066600a00000000 00000000000066606060000000 00000000000600006000660000 00000000000600600060000000 00000000000606600060060000 00000000000606606000000000 00000000000606606066000000 00000000000606606066660000 0000000000060660606666a000 00000000000606606a66000000 000000000006066a6000000000 00000000000660606000000000 00000000000666006006060000 00000000000666006060000000 00000000000666600000000000 00000000000666600060000000 00000000000666600066660000 00000000000666606000060000 000000000006666a0060000000 00000000004707400040000000 00000000006000000000606000 00000000006000000006060000 00000000006000000006600000 00000000006000006006660000 00000000006000006060000000 00000000006006600000000000 00000000006006600066060000 00000000006006606066000000 00000000006006606a66000000 00000000006060000066060000 00000000006060006000660000 0000000000606000a066060000 00000000006066006066000000 00000000006066006a66000000 00000000006066600000000000 00000000006600000006000000 00000000006600000006600000 00000000006600606000060000 00000000006600606000a60000 00000000006606006060060000 0000000000660600606a060000 00000000006606666000000000 00000000006666600060000000 00000000006666600060060000 00000000006666600060a60000 00000000006666606006666000 0000000000a066600000000000 0000000000a066600a00000000 0000000000a600006000660000 00000000060606666060000000 00000000060666606600000000 00000000060666660060000000 00000000060666666000000000 00000000066066606060000000 00000000066600060060000000 00000000074707400040000000 00000000080366306060000000 000000000a0066606060000000 000000000a0666006060000000 000000000a4707400040000000 000000000a6006600000000000 00000000101606706066467000 00000000407000000004407000 00000000440466406040000000 00000000474000007040000000 00000000474004700000000000 00000000600000000006600000 00000000600000000060600000 00000000600000006066000000 00000000600066600606000000 00000000600606606066666000 00000000600606606666000000 00000000600606666000000000 00000000600666606006666000 00000000600666606060000000 00000000600666606060660000 00000000600666660060000000 00000000606000006006666000 00000000606006600066666000 00000000606006606666000000 00000000606060000000000000 00000000606066006000666000 00000000606066606060000000 00000000606606600000000000 00000000606660606066000000 00000000606666006066000000 00000000606666606006060000 00000000606666606060060000 00000000660066606060000000 00000000660600600060000000 00000000660666606000000000
END PATTERNS 11

BEGIN PATTERNS 12
000000000000666a6066000000 00000000000466476047000000 00000000000600600066000000 000000000006006a0066000000 00000000000606606066660000 00000000000660600060660000 00000000000666006000000000 00000000000666600060060000 0000000000066660006006a000 00000000000666600060660000 00000000000666606000000000 00000000000666606006660000 00000000000666606060000000 00000000003366386036080000 00000000006000000006660000 00000000006000000066000000 0000000000600000006600a000 00000000006000060000600000 000000000060000a0066000000 00000000006000600006000000 00000000006000600060000000 00000000006060000060000000 00000000006060606060000000 00000000006066666066000000 00000000006366386033080000 00000000006600006060000000 00000000006600600060000000 00000000006600660066000000 00000000006600660066060000 00000000006606006060660000 00000000006606606006060000 00000000006660600060060000 00000000006666006006000000 000000000066660a6006000000 00000000006666606000660000 00000000006666666060000000 00000000006666a06066060000 00000000306366366033080000 00000000600000600000060000 00000000600060000060000000 00000000600066000060000000 00000000600666066000000000 00000000600666600060666000 00000000600666606660000000 00000000606000000000600000 00000000606000660060000000 00000000606060606060066000 00000000606600600600000000 00000000606600600660000000 00000000606606606060666000 00000000606666006660000000 00000000606666066006000000 00000000606666606000666000 00000000606666606060000000 00000020002266556055090000 00000030606666306063080000 00000060000666066060000000 00000060606666006066000000
END PATTERNS 12

## Reproduction

Save immutable R927 text as r927.md, this note as r929.md. Python 3 + numpy, no optimizer required. The actual exact replay used the identical two input strings and pattern bank in separate local files; below consolidates the extraction wrapper (not separately executed before publication).

~~~python
import itertools,numpy as np,collections,hashlib,base64,zlib,re
from pathlib import Path
prev=Path('r927.md').read_text()
note=Path('r929.md').read_text()
ALL=(1<<26)-1
vals=[0,167,200,250,334,400,500,667,750,800,1000]
J=np.array([sum(1<<i for i in q) for q in itertools.combinations(range(26),6)],dtype=np.uint32)
assert len(J)==230230
expected={11:(365,93,'1b132c4086d712d7fc84614636c379e3e8ae54d70def192be7723daf34702002'),12:(439,58,'6f36ca2c7ca636899e3300a9ecac07c986525a11a74b8c0219c052614145b796')}
for t,(n,npats,h) in expected.items():
    line=re.search(r't='+str(t)+r', count=.*?\nheader:[^\n]*\n([A-Za-z0-9+/=]+)',prev).group(1)
    b=base64.b64decode(line);assert hashlib.sha256(b).hexdigest()==h
    C=np.frombuffer(zlib.decompress(b),dtype='<u4');assert len(C)==n
    I=ALL^J;small=np.zeros(len(J),dtype=bool)
    for c in C:
        d=(J&c)==0;I[d]&=c
        if int(c).bit_count()<=10:small|=d
    K=np.array([int(x).bit_count() for x in I]);hist=collections.Counter();patterns=[]
    bank=note.split('BEGIN PATTERNS '+str(t)+'\n',1)[1].split('END PATTERNS '+str(t),1)[0].split()
    assert len(bank)==npats and len(set(bank))==npats
    for a in bank:
        assert len(a)==26;w=[vals[int(x,16)] for x in a]
        p=[(1<<i,v) for i,v in enumerate(w) if v];support=sum(x for x,v in p)
        def rec(i,m,v):
            if v>=1000:return []
            if i==len(p):return [m]
            x,b=p[i];return rec(i+1,m,v)+rec(i+1,m|x,v+b)
        patterns.append((support,sum(w),rec(0,0,0)))
    for j,s,k in zip(J[(K>=3)&(K<=10)&~small],I[(K>=3)&(K<=10)&~small],K[(K>=3)&(K<=10)&~small]):
        j,s,k=int(j),int(s),int(k);c=list(map(int,C[(C&j)==0]));r=ALL^j^s
        for p,w,low in patterns:
            if p&~r or 3*(1000*k+w)>=32000:continue
            z=r^p
            if all(any(not (a&(z|m)) for a in c) for m in low):
                hist[k,'dual']+=1;break
        else:hist[k,'unresolved']+=1
    print(t,collections.Counter(K),collections.Counter(K[small]),sorted(hist.items()))
    assert not any(hist[k,'unresolved'] for k in range(3,9))
~~~

## Next

Recover the original R918 six-transversal filter (cap20.txt frozen hash cc749fd3c32bf059a567a5cdf7b3893eb0e08a94047065fb836f221119e94606), intersect k9/10 exclusions with original candidate set, and focus new phase certificates on the unresolved large-intersection and certificate-free candidates. For k9/10 remaining raw cases the LP produced objective 2 or 1 respectively, i.e. total weight k+objective=11 and upper bound 33; the current relaxation cannot establish exclusion there merely by that particular certificate. Preserve exact joint constraints and consider extra dirty-group interactions or targeted phase CSP. Do not redo the 804 phase certificates or already closed original strata. Parent objective OPEN. No native BRC result, no promotion or formal Result/Review.
