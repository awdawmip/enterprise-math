# R937 — Coverage-guided support discovery closes the t=11 six-dirty-group domain

2026-12-01. AUTHOR_ANALYTIC_PROOF / EXACT_FINITE_CERTIFICATE_CHECK / NOT_REVIEWED.

Direct informed continuation of R936@09cf6534a7747417cf36a2290a60e6414f6c8f9e, R935@347f7cf280b1c5954cf8e646b13451f76621b780, R934@2d31e8f1329a28905dfec88197da65012368f65e, R932@dddf4fae6d1c64130dd4f0c62f946c5292824bcf, R930@fe1568ec7bd2b484a19db1475e4a776800ed4664, R927@e29d96346aea2702e0b274691a44fefb9e93738d and R918@4fbb9b34b91a78b578404f5ff9f40500c23d1fa3. Fixed R902@f63f70b18cb3af4c12871c62450ccd6d29ea9e02, R904@737a186195725cb0a0a896121f13cafd6504ca9e, R895 W, M=14 and frozen science a72226e2430ffa4786321ac86e7f0c599d5f0389 unchanged. Static auxiliary finite-field graph, no native BRC or spatial/time dynamics inferred. Global canonical main@ef06bd8604594459a9535d433cfcb0d109938b35 verified both entry blobs (25ae05640c7920104820dba91a1df5e9fafca25e,108cd58e0458070b5f1a8171d2f66c8c3d0aa613), global P000 V4 770e1b157fc10aab7b25d80c2cd52d6fcd07c9dc, frozen P000 V5 dc84bdae6595b5e237a2ad50d8b21916adb2e447, joint observer 3923890d77a02d84b772f789e6912dd14f220d14, ACTIVE worldview and current informed/task/portable/continuation/method rules read. Heartbeat naming companion absent at old pin (404), no scientific rebase. Owner read research3-20261201-1824-active SUCCEEDED, as_of 2026-12-01T10:25:28.053420Z, Source 98b68bb120ea97f6ef00abd4d5edfcb5680c5b47, total 552, RUNNING-filter tasks=[], execution_authorized=false. Own historical recovery r3-20261130-r904-own-recovery returned CONTROL_REQUEST_NOT_FOUND on this transport. No verified own live CLAIM; independent informed research, no shared task mutation; Activity association pending.

## 1. Scope and theorem

For the frozen R904 section/grouping, projected direction t=11 has NO proper 32-coloring with at most two vertices per group-color cell and exactly six dirty groups (a dirty group contains a nonuniversal pair). This closes the entire remaining t=11 original six-dirty domain, not the unrestricted projected coloring or the 17-bit problem. Other dirty-count strata and directions have their own proof obligations.

Proof: R918 gives the universal-pair support bound and original six-set transversal filter. A candidate J of six dirty groups must meet every R918 support obstruction; the other 20 groups K are clean. In a clean group at least 29 colors are pairs, hence at most three colors omit that group in their universal-pair support. Every color's omission set must hit each certified incompatible support C disjoint from J. If |C|<=10 then 32 omissions require more than 3|C|<=30 incidences, impossible. Otherwise intersect all disjoint incompatible supports, S. If |S|<=1, every color supporting 19 clean groups omits a point in S, and no color supports all 20. At most three colors can support 19, while at least four are required to supply 580 clean pair cells (32*18=576). This is R927. Reuse prior verified exclusions of the original 2706 transversal candidates through R936; all 919 remaining are now excluded by these two criteria using the 47 new phase-incompatible masks below. The exact archived R936 surviving-row hash is reproduced, so no already excluded row is counted twice.

## 2. Coverage-guided discovery (new use of support search)

For the 585 previously certificate-free original J, let U denote this exact original candidate set. For any incompatible support C, cov(C)=|{J in U:J intersect C=empty}|. A successful deletion from C cannot decrease cov. Rather than minimize support using fixed group order, order proposed deletions by decreasing cov(C minus {v}), ascending group index for ties. A deletion is accepted ONLY after an exhaustive infeasibility result from the exact R918 phase CSP (cutoff never proves anything). Restart the deletion order after each accepted deletion. Seed a search with K=all groups minus an unresolved J, ranking seed J by sum over currently nonexcluded Q of max(0,3-|J minus Q|); ties in original traversal order. Previously retained masks are reused to update exclusions; if no progress on the seed, block it for that pass. This is a discovery heuristic, not a mathematical optimality claim. Its proof-bearing product is the new independently author-rechecked incompatible supports.

First pass (20 iterations): 19 unique masks, 546/585 reached, 540/585 excluded, 1,927,214 generator nodes, 451 calls (235 feasible, 0 cutoff). Reuse those 19 in second pass: 18 additional masks, all 585 reached, 584/585 excluded; 1,733,668 nodes, 468 calls (236 feasible, 0 cutoff). Last uncovered-by-exclusion seed J=9441696, S=34155551; target K minus the least set bit in S, greedily delete in ascending group order. One size-10 mask 57655296, 110,803 nodes, 20 calls (10 feasible, 0 cutoff) closes the final seed. Thus all 585 formerly certificate-free rows are excluded. The 38-mask bank also closes 322 other previously surviving rows, leaving exactly 12 (k=5:1,9:3,10:2,11:6). Remainder hash b9228306903c0af45f14961a6afe22033e6f6bebd636fde9c15dec6a322e38f8.

For those 12 remaining J,S in lexicographic order, intersect S with every newly disjoint mask. If no size<=10 support and |S|>1 remain, solve K minus the least set bit of S; greedily delete in ascending group order. Nine additional masks (each <=10), 759,117 nodes, 180 calls (88 feasible, 0 cutoff). All 12 closed including shared coverage. Total generator 4,530,802 recursive nodes, 1,119 calls, 569 feasible and no cutoff. The count of negative calls is not the count of distinct certificates. Separate direct four-difference checker with highest-group anchor, reverse ties and phase/step enumeration, no cap, verified every one of the 47 unique new masks: 2,393,648 nodes. Size histogram 9:8,10:34,11:5. Both are author checks, not independent review.

BEGIN NEW 11
33887573
384269
33887637
384273
33633622
33895757
343341
335181
33625239
366893
867152
33891733
34345111
34155551
33891981
34157901
644359
33633359
33894868
34410673
333613
33886573
33887644
33629527
335389
33829301
883136
34148663
333206
77701
33900941
33828493
33680256
875344
597271
34084183
34406749
57655296
49238016
57139200
40886272
24616960
24088576
54112768
45592576
41902080
61760000
END NEW 11
SHA256 3e3b09025a9227e8781038ddc65f376eff7a7471533b9d6f8884f2e1e237187a (decimal one per line, final newline).

## 3. Complete exact original-domain coverage

Rebuilt R902 G3/G4 masks (26,751,368 differences; eligible 17,628/52), R904 quotient (13,342/664 witnesses, plus 650 cross-group zero patterns), patterns.txt SHA256 6d7b422e679fe6a460876ecaa63e744ae77237eb3a5e855502d58b9535cc809f. Rebuilt exact R918 cap20.txt with the original listed code and args 1 60 5 1000000: SHA256 cc749fd3c32bf059a567a5cdf7b3893eb0e08a94047065fb836f221119e94606. All old bank hashes verified (365+59+39+23+6=492 masks). Full lexicographic original-domain traversal gives exactly 2706 original J, 585 certificate-free (SHA256 1bee5afcfa67cd23f87b317b338a0071aa4fbb175e3afd4cb7422fff9bb12de6, decimal J one per line); the 990-row R934 and 919-row R936 survivor hashes reproduced exactly. Scalar and vectorized mask replay independently agree that ALL 919 are now excluded, with prior intersection sizes:
k | excluded | remaining
8 | 28 | 0
9 | 31 | 0
10 | 69 | 0
11 | 199 | 0
12 | 7 | 0
20 | 585 | 0
Total 919/0. Exact exclusion rows (J,old k) SHA256 8d74f9d71f603c97958a09d32bc7cac4861516d614445300bfd529aecde31632; empty remaining file SHA256 e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855.

Global six-dirty candidate remaining upper bound 87474-919=86555 of 126156; cumulative excluded >=39601 (31.3905%). Direction 11 complete within this domain; direction 12 unchanged <=971, including 730 certificate-free. General fixed-map 17..18 bits unchanged. Do not increment the distinct global N2<=18 proof count merely because this narrower six-dirty domain closed. Mother OPEN.

## 4. Exact reproduction

Use R902/R904 immutable listings for patterns, R918 shape.cpp and cap_shape.cpp for filter generation. Use R918 verify_cap.cpp with its cap row loop replaced by t=11, new masks above. For each mask choose highest set-bit anchor, remove it, exhaust all anchor steps. Build compatibility using direct four differences (r+v-s-u modulo 61) for every absolute start s and end r, with u in {0,A[a]}, v in {0,A[b]}. All steps A={1,9,12,13,14,18,24} checked from the original patterns. Run DFS without cutoff; any feasible support invalidates that certificate. The actual independent verifier used these direct absolute compatibility masks, no rotated-mask discovery logic.

Save old immutable notes as r927.md,r930.md,r932.md,r934.md,r936.md; this note as r937.md. This compact extraction/replay gives the proof-bearing calculation; the two author implementations used the same exact data with scalar and vector loops separately.

```python
from pathlib import Path
import re,base64,zlib,struct,hashlib,itertools
from collections import Counter
def block(s,a,b):return s.split(a+'\n',1)[1].split(b,1)[0]
def dig(rows):return hashlib.sha256(''.join(' '.join(map(str,r))+'\n' for r in rows).encode()).hexdigest()
p=[Path(f'r{n}.md').read_text() for n in (927,930,932,934,936,937)]
b=base64.b64decode(re.search(r't=11, count=.*?\nheader:[^\n]*\n([A-Za-z0-9+/=]+)',p[0]).group(1))
assert hashlib.sha256(b).hexdigest()=='1b132c4086d712d7fc84614636c379e3e8ae54d70def192be7723daf34702002'
old=list(struct.unpack('<365I',zlib.decompress(b)))
banks=[list(map(int,block(s,'BEGIN NEW 11','END NEW 11').split())) for s in p[1:]]
for a,h in zip(banks,['a196b3f0f5c397d4bab2f179517292a7bc32961542ee1d4f91096fe3a0c9d9cd','27eb1f21a5ed44ec91bd7d693d5f6788ec3aad6027a2884ca3315525e3097517','4f852dac8adf05afa2f19c6667157f29e695aa439325e51e2f451297ea9d27b3','fa3cf4b0992e1912219b39febd738bceae360ceb75880beb1f86f6ba6441dea7','3e3b09025a9227e8781038ddc65f376eff7a7471533b9d6f8884f2e1e237187a']):
 assert dig([(v,) for v in a])==h
assert list(map(len,banks))==[59,39,23,6,47]
assert hashlib.sha256(Path('patterns.txt').read_bytes()).hexdigest()=='6d7b422e679fe6a460876ecaa63e744ae77237eb3a5e855502d58b9535cc809f'
assert hashlib.sha256(Path('cap20.txt').read_bytes()).hexdigest()=='cc749fd3c32bf059a567a5cdf7b3893eb0e08a94047065fb836f221119e94606'
v=list(map(int,next(l for l in Path('cap20.txt').read_text().splitlines() if l.startswith('11 ')).split()));i=5;B=[]
for _ in range(v[2]):
 z=v[i];i+=1;B.append(sum(1<<j for j in v[i:i+z]));i+=z
assert i==len(v)
X=set(map(int,block(p[3],'BEGIN WEIGHT EXCLUSIONS','END WEIGHT EXCLUSIONS').split()))
H={int(l.split()[0]) for l in block(p[4],'BEGIN TWOHIT ROWS (J S P)','END TWOHIT ROWS').strip().splitlines()}
ALL=(1<<26)-1
orig=[j for q in itertools.combinations(range(26),6) for j in [sum(1<<i for i in q)] if all(j&c for c in B)]
assert len(orig)==2706
C=old+sum(banks[:4],[]);N=banks[4]
assert not set(N)&set(C)
unc=[j for j in orig if all(j&c for c in C)]
assert len(unc)==585 and dig([(j,) for j in unc])=='1bee5afcfa67cd23f87b317b338a0071aa4fbb175e3afd4cb7422fff9bb12de6'
before936=[];rows=[]
for j in orig:
 s=ALL^j;small=False
 for ix,bank in enumerate([old,*banks[:3]]):
  for c in bank:
   if not c&j:s&=c;small|=c.bit_count()<=10
  if ix<2 and s.bit_count()<9:break
  if ix==2 and (s.bit_count()<8 or j in X):break
 else:
  if small or s.bit_count()<=1:continue
  before936.append((j,s))
  if s.bit_count() in (3,7) or j in H:continue
  for c in banks[3]:
   if not c&j:s&=c;small|=c.bit_count()<=10
  if small or s.bit_count()<=1:continue
  rows.append((j,s))
assert len(before936)==990 and dig(before936)=='c1804cfef8f806d83b47b3a6c5cfd0ec6a3d080db101fa2f09e465f9d8ac4764'
assert len(rows)==919 and dig(rows)=='059fbf7c519017dddaa34fca0e77ef7eeecddb116a2756c88481aee95b344bd3'
ex=[];out=[]
for j,s in rows:
 k=s.bit_count();small=False
 for c in N:
  if not c&j:s&=c;small|=c.bit_count()<=10
 if small or s.bit_count()<=1:ex.append((j,k))
 else:out.append((j,s))
assert len(ex)==919 and not out
assert Counter(k for j,k in ex)=={8:28,9:31,10:69,11:199,12:7,20:585}
assert dig(ex)=='8d74f9d71f603c97958a09d32bc7cac4861516d614445300bfd529aecde31632'
```

Actual local executed code SHA256 (local only, not separate remote uploads): patterns.cpp 80b19454f1490eef7bdc1fd8ef72ae412227be0f9da80170cd8b9cb29f200dda; shape.cpp 8f0dd476211160ca6bbe695079bbd00b2d8a2f21b08733214b0936fb0224f624; cap_shape.cpp c997ae00d7e2e4e69473e845b9b6baec5ebc87d7fae54701d7c7350b86ef4a32; candidates.py 30006a1b2b48dae0722f5c59fef02e4b7093795abe82d7b9f04002309f167e2a; discover.cpp eeb659dfe3a65adeba99e8b6c095c81742e1b5ecb3e2dd8799bc202e8c0cf471; continue.cpp 9fcad6083fb3f675164b09c70745d4ef488dbfac8c4286cf355e2d3c6c10e488; target.cpp 7848abdf22148b669ce9d78f0ae603ee4194c0732cc2bb7233ef7fecf92383f8; last.cpp 747145dc56d5e73e90c940bd89300aea8e7fe97c7a74294855ea09a8a945665b; verify.cpp fbd78141e4ceeb82dc15d17715ad19109b8f0fe235b208ce6962e02c153a7f70; update.py 11fcc1dcc576a77a61fd86f6a027ae0a9fca811f710aaa1b440f154fdb73cd9d. The proof does not depend on reproducing heuristic discovery: the immutable input listings, exact masks, unbounded verifier and exact coverage algorithm suffice.

## Next

Use the coverage-guided support discovery on the 730 certificate-free direction-12 rows, followed by targeted completion of any remainder among the 971 original survivors. Do not reopen the now closed t=11 six-dirty domain. Other directions and other dirty-count/shape regimes remain open. Formal Result, independent Review, native attribution and shared task closure not asserted.
