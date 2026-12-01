# R935 — Two-hit certificates and new low-stratum closure

2026-12-01. AUTHOR_ANALYTIC_PROOF / EXACT_FINITE_AUXILIARY_CHECK / NOT_REVIEWED.

Continuation of R934@2d31e8f1329a28905dfec88197da65012368f65e (read at immutable ref), R933@e115f266f83af378edd365ee67bdd023cd6c893c, R932@dddf4fae6d1c64130dd4f0c62f946c5292824bcf, R930@fe1568ec7bd2b484a19db1475e4a776800ed4664, R927@e29d96346aea2702e0b274691a44fefb9e93738d. Fixed R904@737a186195725cb0a0a896121f13cafd6504ca9e, R895 W, M=14, frozen science a72226e2430ffa4786321ac86e7f0c599d5f0389. Static auxiliary finite graph, not native BRC arithmetic or geometry/time inference. Global entry pair verified at immutable main@5c7c5f9e59cf94147d9a14af91589769e804997e (25ae05640c7920104820dba91a1df5e9fafca25e, 108cd58e0458070b5f1a8171d2f66c8c3d0aa613), global P000 V4 770e1b157fc10aab7b25d80c2cd52d6fcd07c9dc, frozen P000 V5 dc84bdae6595b5e237a2ad50d8b21916adb2e447 and joint observer 3923890d77a02d84b772f789e6912dd14f220d14; ACTIVE worldview, task/informed role, current normative and portable rules read. No repin. Live owner query research3-20261201-1621-live-running SUCCEEDED, as_of 2026-12-01T08:22:14.128200Z, Source 2b89546c97c254d3843db06686178a82276782e9, total 552, RUNNING-filter tasks=[], execution_authorized=false; Source advanced during read, no fresh write authority. Gateway identity-only check succeeded but no research authority; own historical recovery r3-20261130-r904-own-recovery returned CONTROL_REQUEST_NOT_FOUND. Independent informed research, no shared task state mutation; Activity association pending.

## 1. Solver-free two-hit certificate

Use R929/R930 notation: K is the 20 clean groups; F is the family of certified incompatible supports disjoint from the six dirty groups J, S=intersection F, k=|S|, R=K minus S. In the capacity-3 relaxation of R927, at least m=32-3k omission hitting sets must lie entirely in R. Each residual edge is C minus S for C in F. In this paragraph assume m>0 and all residual edges nonempty.

For P subset R, let E_P be the residual edges contained in P. The assertion that every transversal H of the residual edge family satisfies |H intersect P|>=2 is equivalent to E_P being nonempty and having empty intersection.

Proof: If the assertion holds, then R minus P cannot be a transversal, so E_P is nonempty. For every v in P, (R minus P) union {v} cannot be a transversal; therefore some residual edge contained in P excludes v. This gives empty intersection. Conversely, a transversal with zero or one point in P cannot meet all contained edges of a nonempty family with empty intersection. This also handles P empty: under nonempty-edge assumption both conditions fail.

Consequently, if 3|P|<2m and the above intersection is empty, the candidate is impossible. Indeed the m residual hitting sets need at least 2m incidences in P, while capacity is at most 3|P|. This is the half-integral weight case of R929 with a simpler purely combinatorial verification, requiring no LP, minimal transversal enumeration, or low-weight subset enumeration. For k=8 the certificate may have at most 5 vertices; for k=7 at most 7; for k=3 at most 15. Empty residual edges are already an obstruction for m>0. A valid packing witness is not a phase coloring.

## 2. Complete raw-domain check and exact original-domain transfer

Decode the 365,59,39,23 direction-11 support banks from immutable notes, all four archived hashes matched. Enumerate all C(26,6)=230230 J. Let k0,k1,k2,k3 be intersection sizes after each bank prefix, starting from K. Retain k0,k1,k2>=9, no disjoint support of size <=10 at any prefix, and 2<=k3<=8. Every original R934 survivor in the new low strata is included: all earlier original low strata and small-support cases were closed by R929–R934. We deliberately do NOT claim this raw superset equals the original R918 transversal-filtered domain.

First author computation: vectorized exact mask intersections, inclusion-minimal residual edges and exact minimal transversals, LP discovery with integer upward rounding at scale 1000, strict capacity and all integer dot products checked. For all positive certificates also exhaust all subthreshold subsets of positive support plus zero-weight vertices against the unminimized bank. Where weights did not exclude, obtain and exactly check integer packing witnesses. 350 distinct (R,minimal residual edge family) keys. Every positive certificate used weight exactly 500 on a subset P. Second author computation: independent scalar traversal of all six-sets and four bank prefixes, replay only the 11 subset masks below using the theorem in section 1, and one packing witness. Identical classification:

k | raw | excluded | packing feasible
3 | 16 | 16 | 0
7 | 52 | 52 | 0
8 | 282 | 198 | 84
total | 350 | 266 | 84

No other k in [2,8] in this raw filter. All 84 residual capacity-feasible cases are certified with the SAME eight-set pattern, with multiplicities. Thus this relaxation cannot exclude those 84, regardless of fractional/integer optimization.

R934 explicitly reports 3 original k3, 8 original k7, 24 original k8. The first two entire raw strata close, so exactly 11 new original exclusions are established by the complete-stratum transfer. No original k8 exclusions counted yet (raw partial count cannot transfer). Direction 11 <=979, direction 12 <=971, combined <=1950. Global <=87534 of 126156, cumulative >=38622 excluded. General fixed-map 17..18 bits unchanged, completed N2<=18 directions 20/59, mother OPEN.

## 3. Exact compact evidence

BEGIN TWO-HIT MASKS
6033536 10092672 12649984 6033920 25838080 9306624 10093056 11893760 27622400 18351104 10510336
END TWO-HIT MASKS

BEGIN PACKING
4608 5120 5120 49152 49152 49152 131584 131584
END PACKING

Scalar replay output (decimal rows in lexicographic six-set order, final newline):
excluded rows (j,s,first valid P in listed order), 266, SHA256 b6cb41fcc6f76149e60bd93845a8e5028efd24f323de79843ff8f220875103ba
witness rows (j,s), 84, SHA256 8ffdbfa206c29af8636f51efd6ba78c31944d0f44f5103388a22b5853f35d524

## 4. Reproduction

Save immutable R927,R930,R932,R934 as r927.md,r930.md,r932.md,r934.md. The following extraction wrapper combines the actually executed frozen-bank parsing and scalar replay; wrapper itself not separately executed. The proof-bearing masks and output hashes are the actual executed evidence.

```python
from pathlib import Path
from collections import Counter
from itertools import combinations
import re,base64,zlib,struct,hashlib
def block(s,a,b):return s.split(a+'\n',1)[1].split(b,1)[0]
notes=[Path(f'r{n}.md').read_text() for n in (927,930,932,934)]
b=base64.b64decode(re.search(r't=11, count=.*?\nheader:[^\n]*\n([A-Za-z0-9+/=]+)',notes[0]).group(1))
assert hashlib.sha256(b).hexdigest()=='1b132c4086d712d7fc84614636c379e3e8ae54d70def192be7723daf34702002'
old=list(struct.unpack('<365I',zlib.decompress(b)))
new,extra,fresh=[list(map(int,block(s,'BEGIN NEW 11','END NEW 11').split())) for s in notes[1:]]
for C,n,h in [(new,59,'a196b3f0f5c397d4bab2f179517292a7bc32961542ee1d4f91096fe3a0c9d9cd'),(extra,39,'27eb1f21a5ed44ec91bd7d693d5f6788ec3aad6027a2884ca3315525e3097517'),(fresh,23,'4f852dac8adf05afa2f19c6667157f29e695aa439325e51e2f451297ea9d27b3')]:
    assert len(C)==n and hashlib.sha256(('\n'.join(map(str,C))+'\n').encode()).hexdigest()==h
P=[6033536,10092672,12649984,6033920,25838080,9306624,10093056,11893760,27622400,18351104,10510336]
W=(4608,5120,5120,49152,49152,49152,131584,131584)
ALL=(1<<26)-1;ct=Counter();rows=[];unresolved=[]
for a in combinations(range(26),6):
    j=sum(1<<i for i in a);s=ALL^j;F=[];small=False
    for i,bank in enumerate((old,new,extra,fresh)):
        for c in bank:
            if not c&j:
                s&=c;F.append(c);small|=c.bit_count()<=10
        if small or (i<3 and s.bit_count()<9):break
    else:
        k=s.bit_count()
        if not 2<=k<=8:continue
        r=ALL^j^s;m=32-3*k
        def passes(p):
            if p&~r or 3*p.bit_count()>=2*m:return False
            q=p;seen=False
            for c in F:
                e=c^s
                if not e&~p:q&=e;seen=True
            return seen and q==0
        ok=next((p for p in P if passes(p)),None)
        if ok is not None:ct[k,'excluded']+=1;rows.append((j,s,ok))
        else:
            assert k==8 and len(W)==m
            assert all(not h&~r and all(h&c for c in F) for h in W)
            assert all(sum(bool(h&(1<<i)) for h in W)<=3 for i in range(26))
            ct[k,'witness']+=1;unresolved.append((j,s))
assert ct=={(3,'excluded'):16,(7,'excluded'):52,(8,'excluded'):198,(8,'witness'):84}
for rs,digest in [(rows,'b6cb41fcc6f76149e60bd93845a8e5028efd24f323de79843ff8f220875103ba'),(unresolved,'8ffdbfa206c29af8636f51efd6ba78c31944d0f44f5103388a22b5853f35d524')]:
    data=''.join(' '.join(map(str,row))+'\n' for row in rs)
    assert hashlib.sha256(data.encode()).hexdigest()==digest
```

## Next

Intersect the 24 original k8 rows with the 84 raw witness rows using the frozen R918 filter (patterns.txt and cap20.txt hashes in R934). Apply phase CSP only where necessary, then prioritize first-support discovery on 636 direction-11 and 730 direction-12 certificate-free k20 candidates. Do not count raw exclusions as original, do not repeat already certified supports. No independent review, formal Result, or native attribution asserted.
