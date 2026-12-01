# R928 — Two-omission matching capacity closes the entire R927 two-extension stratum

2026-12-01. AUTHOR_ANALYTIC_PROOF / EXACT_FINITE_AUXILIARY_CHECK / NOT_REVIEWED.
Direct informed continuation of R927@e29d96346aea2702e0b274691a44fefb9e93738d, R926@edf4355f4fd273bf588100174faa3ce90818f5ed, R923@ed4ae384c181f816b566f164c97df9b839f50a3b, R918@4fbb9b34b91a78b578404f5ff9f40500c23d1fa3. Fixed R904@737a186195725cb0a0a896121f13cafd6504ca9e, R895 W, M=14, scientific pin a72226e2430ffa4786321ac86e7f0c599d5f0389. Source P000 V5 at that pin blob dc84bdae6595b5e237a2ad50d8b21916adb2e447; global V4 blob 770e1b157fc10aab7b25d80c2cd52d6fcd07c9dc; ACTIVE worldview. Current global entries at immutable main@cea3e7de52998b232a08ab591718bd42be234845; continuation, portable and method rules at 0afc64c7aca5db113a082c955c6953489915db0b. Static auxiliary graph, no native BRC computation or native geometry transfer. Current owner read research3-20261201-0924-active-owner-v1 SUCCEEDED, RUNNING tasks=[], as-of 2026-12-01T01:25:17.458274+00:00, Source 0afc64c7aca5db113a082c955c6953489915db0b, execution_authorized=false. No live own researcher identity confirmed; no claim/task/result mutation. Activity association remains pending.

## New general capacity lemma

Fix a direction, six dirty groups J and the 20 clean groups K. Assume a proper 32-label coloring, allowing empty labels, and at most two vertices per group-color cell. Let C be any nonempty family of certified incompatible universal-pair support sets contained in K. For each color its omission set O in K (groups in which it has no universal pair) meets every C in the family. In particular O is nonempty, and any singleton O belongs to S = intersection of C. Let k=|S| and R=K minus S. In each clean group j the number of omissions is 3-e_j, where e_j is the number of empty labels, by the 61-vertex, 32-label count of R927. Write E=sum e_j, E_S=sum over S, E_R=E-E_S; n1 is the number of singleton omission colors, D=sum over colors of max(0,|O|-2). Total omissions are 60-E=64-n1+D, so n1=4+E+D. Each singleton uses one omission in S. Thus B=3k-E_S-n1=3k-4-E-E_S-D is the exact remaining omission budget in S (nonnegative). In particular D<=3k-4-E-E_S.

Form a graph G_R on R, with edge uv iff {u,v} meets every C (necessary for an actual two-omission color). Any size-2 omission wholly in R is an edge, counted with multiplicity across colors, and each vertex has capacity at most 3. Let m be the number of such colors. Omissions in R total 3(20-k)-E_R. A size-2 omission that meets both S and R uses one unit of B, and thus contributes at most B incidences in R in aggregate. Colors with >=3 omissions contribute at most 3D total incidences: for l>=3, l<=3(l-2). Singleton omissions lie entirely in S. Hence
2m >= 3(20-k)-E_R-B-3D = 64-6k+2E_S-2D.
Consequently
m >= 32-3k+E_S-D >= 36-6k+E+2E_S >= 36-6k.
For k=2 this forces m>=24; for k=3,4,5 the bounds are 18,12,6. Each such edge occurrence consumes one unit at both endpoints. The capacity-3 multigraph matching maximum equals the ordinary maximum matching size in a graph with three clones per vertex and all nine clone edges for each original edge: a multigraph assignment can allocate distinct clones to each incidence, and every clone matching projects back. A vertex cover of size v gives m<=3v; a decomposition into components of sizes h_i gives m<=sum floor(3h_i/2). More generally deleting a set T gives m<=3|T|+sum floor(3h_i/2) for remaining components. These are upper bounds on the relaxation, no assumption of actual phase compatibility for an unmarked omission. For k=2 any such upper bound <24 rules out J.

## Exact new result for t=11,12

Use only the 804 retained R927 masks (365 and 439), with their independently author-checked incompatible-support scope and compressed SHA256 hashes. For each of all C(26,6)=230230 six-subsets J per direction, intersect the R927 certificates disjoint from J, starting with K. Select exactly those with intersection size two. (No such C means intersection K, size 20, and is not selected.) This larger domain contains every R927 original six-transversal with exactly two unmarked extensions: R918 base certificates all meet such a J; R924 contains only 3,4,5,7,14,20,25,26,45,47,54,56,57; R925 and R926 added no t=11,12 certificates. A seven-set J+x remains unmarked iff x belongs to every R927 certificate disjoint from J. Thus the full two-extension stratum is included without reconstructing cap20.txt or rerunning earlier phase searches.

Actual exact enumeration, clone maximum matching (networkx max_weight_matching with maxcardinality=True):
t=11: 16642 selected raw J; matching histogram size:count 6:7368,9:4001,10:112,12:2478,13:409,15:1650,16:316,18:308.
t=12: 14556 selected raw J; histogram 6:5564,9:3908,10:120,12:2821,13:719,15:658,16:346,18:420.
All 31198 selected raw J have maximum <=18, below necessary 24. A second author verification avoids matching entirely: construct greedy vertex covers, explicitly check every edge, use component capacity for the nine remaining cases. Greedy cover histograms:
11: 2:7368,3:3973,4:2534,5:1469,6:1163,7:127,8:8.
12: 2:5564,3:3908,4:2637,5:1216,6:871,7:359,8:1.
For the eight t=11 masks 181761,181762,181764,181768,181776,181792,181824,181888 the component sizes are 1 seven times and 11 once; upper bound 16. For the t=12 mask 693504 the sizes are eight 1s and 10; upper bound 15. (The executed component script conservatively used 3|T|+sum floor(3h/2), T empty, but also accidentally counted isolated singleton capacity as 1; even that weaker bound is 23 and remains valid; the sharper values here are immediate since isolated vertices contribute zero.) All 31198 cases certified impossible by cover<=7 or component upper bound <=23. No new phase CSP, no independent reviewer. This uses exact integer mask and graph operations; no new BRC or physical inference.

Therefore the 154+195=349 R927 two-extension six-transversals are ALL excluded. From 90296 remaining globally after R927, at most 89947 remain; t=11 has at most 2706-124-154=2428, t=12 at most 2300-170-195=1935, combined 4363. Do not count raw 31198 as additional original candidates. Global N2<=18 still established for 20/59 directions, and general fixed-mapping bound remains 17..18 bits. No general 32-color impossibility or change of shape hypothesis.

## Reproduction (complete standalone verifier consuming immutable R927 text)

Download R927_RESIDUAL_OMISSION_CAPACITY_AND_PARTIAL_CLOSURES.md at e29d96346aea2702e0b274691a44fefb9e93738d as r927.md. The actual author runs used the literal two Base64 strings copied from that file, hash checked, and exhaustive combinations with numpy arrays plus networkx. This equivalent concise verifier preserves the same inputs and checks, including a matching-free proof; its source extraction wrapper has not been run against a separate downloaded file in this turn. The two actual executed algorithms and reported results are as above.

~~~python
import re,base64,zlib,hashlib,itertools
from collections import Counter
import numpy as np
import networkx as nx
text=open('r927.md').read()
expected={11:(365,'1b132c4086d712d7fc84614636c379e3e8ae54d70def192be7723daf34702002',16642),12:(439,'6f36ca2c7ca636899e3300a9ecac07c986525a11a74b8c0219c052614145b796',14556)}
ALL=(1<<26)-1
J=np.array([sum(1<<i for i in q) for q in itertools.combinations(range(26),6)],dtype=np.uint32)
assert len(J)==230230
for t,(n,sha,count) in expected.items():
    s=re.search(r't='+str(t)+r', count=.*?\nheader:[^\n]*\n([A-Za-z0-9+/=]+)',text).group(1)
    b=base64.b64decode(s);assert hashlib.sha256(b).hexdigest()==sha
    C=np.frombuffer(zlib.decompress(b),dtype='<u4');assert len(C)==n
    I=ALL^J
    for c in C:I[(J&c)==0]&=c
    candidates=J[np.array([int(x).bit_count()==2 for x in I])]
    assert len(candidates)==count
    mh=Counter();ch=Counter();exceptions=[]
    for j in candidates:
        c=C[(C&j)==0];a=int(np.bitwise_and.reduce(c))
        assert a.bit_count()==2
        R=[i for i in range(26) if ((ALL^int(j)^a)>>i)&1]
        assert len(R)==18
        edges=[(u,v) for u,v in itertools.combinations(R,2) if np.all(c&((1<<u)|(1<<v)))]
        G=nx.Graph();G.add_nodes_from(R);G.add_edges_from(edges)
        G3=nx.Graph();G3.add_nodes_from((u,i) for u in R for i in range(3))
        for u,v in edges:G3.add_edges_from(((u,i),(v,k)) for i in range(3) for k in range(3))
        m=len(nx.max_weight_matching(G3,maxcardinality=True));mh[m]+=1;assert m<24
        rem=edges[:];cover=[]
        while rem:
            d=Counter(i for e in rem for i in e)
            v=max(d,key=lambda x:(d[x],-x));cover.append(v)
            rem=[e for e in rem if v not in e]
        assert all(u in cover or v in cover for u,v in edges)
        ch[len(cover)]+=1
        if len(cover)>7:
            sizes=sorted(map(len,nx.connected_components(G)))
            bound=sum(3*h//2 for h in sizes)
            assert bound<24
            exceptions.append((int(j),sizes,bound))
    print(t,len(candidates),sorted(mh.items()),sorted(ch.items()),exceptions)
~~~

## Next

Apply the generalized matching bound to the k=3 stratum (173+257 original candidates), with the actual R918 transversal filter if the frozen cap20 input becomes available. First use certificate-size capacity (|C|<=10 directly contradicts 32 omissions at capacity 3), then vertex-cover/component and clone matching cuts. A partial greedy cover probe in t=11 included 19749 raw k=3 cases, 17014 of which were excluded by cover<=5; this is a raw-domain probe, not a count of original six-transversals. Refine survivors via weighted hitting-set feasibility or targeted exact phase CSP. Continue complete 19-support coverage separately; do not redo 804 certified searches or the now-closed k=2 stratum.
