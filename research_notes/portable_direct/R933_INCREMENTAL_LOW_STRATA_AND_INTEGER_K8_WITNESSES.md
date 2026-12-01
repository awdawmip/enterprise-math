# R933 — Incremental weighted capacity closes four newly exposed original strata; exact k8 relaxation witnesses

2026-12-01. AUTHOR_ANALYTIC_PROOF / EXACT_FINITE_CERTIFICATE_CHECK / NOT_REVIEWED.
Direct informed continuation of R932@dddf4fae6d1c64130dd4f0c62f946c5292824bcf, R931@6132107bfae5d4011ca68427603e233e899be38e, R930@fe1568ec7bd2b484a19db1475e4a776800ed4664, R929@5c5cf25cc7df47a224f03a6e018196205348bcc1, R927@e29d96346aea2702e0b274691a44fefb9e93738d. Fixed R904@737a186195725cb0a0a896121f13cafd6504ca9e, R895 W, M=14, scientific pin a72226e2430ffa4786321ac86e7f0c599d5f0389. Static auxiliary finite graph only; no native BRC execution or geometry/time inference. Global entries checked at immutable main@8f4114bdd4a27b3b5c7799156ea0212201cc2b38; global P000 V4 projection verified canonical blob 770e1b157fc10aab7b25d80c2cd52d6fcd07c9dc, frozen Source P000 V5 dc84bdae6595b5e237a2ad50d8b21916adb2e447, joint observer 3923890d77a02d84b772f789e6912dd14f220d14; ACTIVE worldview, task role, current continuation, portable and method read. The generated foundation startup did not exist at the frozen pin (404); canonical P000 and joint observer read directly instead. No scientific rebase. Current owner read original research3-20261201-1421-live-running is still pending, EVENT_READ_CONTROL_BUSY / SOURCE_LOCK_BUSY with automatic same-read resume at 2026-12-01T06:25:30Z; last R932 observation had empty RUNNING list, not current authority. Historical own recovery r3-20261130-r904-own-recovery returned CONTROL_REQUEST_NOT_FOUND. No own live identity or CLAIM verified; independent informed research only; no shared task-state mutation; Activity association pending.

## 1. Exact raw superset and transfer

Use t=11 only. Retain the 365 R927, 59 R930 and 39 R932 certified incompatible support masks, all three archived SHA256 checks matched. Enumerate all 230230 six-sets J. For each bank prefix let S_i be the intersection of its supports disjoint from J, initially K=all groups minus J; k_i=|S_i|. Mark small if any disjoint support has size <=10. Restrict to k_0>=9 (R927 bank), k_1>=9 (after R930 bank), no small support after R932 bank, and 2<=k_2<=8 (after R932 bank). This includes all R932 original survivors in its newly exposed low strata: R927–929 eliminated old k<9; R930–931 eliminated small support and new original k<=8; R932 eliminated small support or k<=1. We do not assume raw candidates equal the original transversal-filtered domain. A complete raw stratum exclusion transfers; a partial one gives no exact original count.

Let S=S_2, R=K minus S, F=all disjoint masks. Reuse R929: every omission is a hitting set of F and each group has capacity <=3. At most 3k omissions touch S, so at least m=32-3k must be contained in R. With q=1000 and integer nonnegative weights w supported in R, if every hitting set in R has weight >=q and 3(kq+sum w)<32q, J is impossible. To test a certificate exhaust every subset of positive support with weight <q, adjoin all zero-weight vertices of R, and require the resulting set to miss a member of F. This proves the inequality for every possible hitting set, not just the ones found by a solver.

## 2. Executed finite checks

t=11, k, raw count, certified, remaining:
3 232 232 0
4 164 164 0
5 64 64 0
6 101 101 0
7 332 332 0
8 869 505 364
Total 1762 / 1398 / 364. No raw k2 in this filter.

Generate minimal residual edges and minimal transversals by edge-by-edge extension and inclusion-minimization. Use scipy.optimize.linprog on the exact incidence matrix, min sum w with every transversal weight >=1; upward rounding at scale 1000, then check integer dot products and strict capacity. 1676 distinct (R,minimal residual edge family) cache keys. Actual integer subthreshold verification performed 10872 subset tests on all 1398 certified candidates. Then replayed all 1762 with only the 26 distinct integer patterns below and no optimizer; the same counts and identical 364 unresolved raw rows resulted. No inference relies on LP optimality.

The 364 remaining k8 raw cases require m=8 hitting sets in R. A scipy MILP on minimal-transversal multiplicities was used to find witnesses, not as a proof of infeasibility. Every case returned eight sets and passed exact integer verification of each hit and each capacity. Only six distinct sorted witness patterns were needed; a solver-free replay using those six patterns found a valid witness for every one of the 364 cases. Hence this residual capacity relaxation is *exactly feasible* on every remaining raw k8 case. It cannot by itself disprove any of them; phase and/or additional support information is needed. This does not establish actual colorability.

Original-domain transfer using R932's explicitly recorded counts: k3=18, k4=4, k6=2, k7=25 are now closed, exactly 49 newly excluded original candidates. There were no original k5 candidates. The 37 original k8 cases are not counted as excluded, pending intersection with the original R918 filter or new certificates. Direction 11 <=1108, direction 12 <=971, combined <=2079. Global remaining <=87663 of 126156, at least 38493 excluded. General fixed-map 17..18 bits unchanged, completed N2<=18 directions 20/59, mother objective OPEN.

## 3. Compact integer evidence

Each weight pattern has 26 digits, indexing [0,334,500,667,1000]. q=1000.
BEGIN WEIGHTS
00000000000000220202200200 00000000000020000020220000 00000000000020002000004020 00000000000022200000000200 00000000000220000020220020 00000000000220000420220020 00000000000220220222220020 00000000001003130101300300 00000000002000000002200200 00000000002002200000000200 00000000002002200200200000 00000000002002240000000000 00000000002020002200002020 00000000002022200002000200 00000000002220002020222020 00000000002220002024222020 00000000002220002220220020 00000000002220002224220020 00000000020020000022222000 00000000020220000222220020 00000000022002220202000000 00000000022020002200000000 00000000022200000000002020 00000000022200000200000020 00000000022222200002002200 00000000042022200002000200
END WEIGHTS

Each line below is eight decimal group-mask hitting sets, with multiplicity retained:
BEGIN WITNESSES
1152 526336 526336 526336 4194432 4194432 8389632 8389632
3072 4608 4608 6144 132096 132096 4196352 4325888
9216 9216 131584 131584 131584 8912896 8912896 8912896
16640 16640 16640 524800 524800 8519680 8519680 8519680
17408 17408 33024 33024 33024 1179648 1179648 1179648
33280 33280 525312 525312 525312 1179648 1179648 1179648
END WITNESSES

## 4. Exact reproduction (no LP or MILP)

Save the fixed R927, R930 and R932 texts as r927.md, r930.md, r932.md, this note as r933.md. The following consolidated extraction wrapper uses the same raw-filter and solver-free replay algorithm actually executed. The extraction wrapper itself was not separately run before publication. Actual local full generation/replay script SHA256 fa77e76b7de3c0e67ee06914ce48ea743805ac8264231b2d5a692e54721e548f, result JSON SHA256 8201505b3742f11f3796caa5ca572be9196acbe1654c63ee032efb74202c036f, integer witnesses JSON SHA256 75da6a1484e5c20cb8a2b026cee9114fa4e27f9596687994f4492f2adcab89ec. The compact weights and witnesses above retain the actual proof-bearing evidence without a need to regenerate the heuristic solver output.

~~~python
import itertools as it, collections as co, numpy as np, hashlib, re, base64, zlib, struct
from pathlib import Path
prev,last,fresh,note=[Path(f'r{n}.md').read_text() for n in (927,930,932,933)]
def block(s,a,b):return s.split(a+'\n',1)[1].split(b,1)[0]
b=base64.b64decode(re.search(r't=11, count=.*?\nheader:[^\n]*\n([A-Za-z0-9+/=]+)',prev).group(1))
assert hashlib.sha256(b).hexdigest()=='1b132c4086d712d7fc84614636c379e3e8ae54d70def192be7723daf34702002'
old=list(struct.unpack('<365I',zlib.decompress(b)))
new,extra=[list(map(int,block(s,'BEGIN NEW 11','END NEW 11').split())) for s in (last,fresh)]
for C,h,n in [(new,'a196b3f0f5c397d4bab2f179517292a7bc32961542ee1d4f91096fe3a0c9d9cd',59),(extra,'27eb1f21a5ed44ec91bd7d693d5f6788ec3aad6027a2884ca3315525e3097517',39)]:
    assert len(C)==n and hashlib.sha256(('\n'.join(map(str,C))+'\n').encode()).hexdigest()==h
ALL=(1<<26)-1
J=np.array([sum(1<<i for i in q) for q in it.combinations(range(26),6)],dtype=np.uint32)
assert len(J)==230230
S=ALL^J; small=np.zeros(len(J),dtype=bool)
def update(C):
    for c in C:
        d=(J&c)==0;S[d]&=c
        if c.bit_count()<=10:small[d]=True
    return np.array([int(x).bit_count() for x in S])
k0=update(old);k1=update(new);base=(k0>=9)&(k1>=9)&~small
k2=update(extra);cand=base&~small&(k2>=2)&(k2<=8)
vals=[0,334,500,667,1000];P=[]
for a in block(note,'BEGIN WEIGHTS','END WEIGHTS').split():
    assert len(a)==26
    w=[vals[int(x)] for x in a];vs=[i for i,v in enumerate(w) if v]
    p=sum(1<<i for i in vs);low=[]
    for m in range(1<<len(vs)):
        if sum(w[i] for u,i in enumerate(vs) if m>>u&1)<1000:
            low.append(sum(1<<i for u,i in enumerate(vs) if m>>u&1))
    P.append((p,sum(w),low))
assert len(P)==26
W=[list(map(int,l.split())) for l in block(note,'BEGIN WITNESSES','END WITNESSES').strip().splitlines()]
assert len(W)==6
assert all(len(a)==8 and all(sum(bool(h&(1<<i)) for h in a)<=3 for i in range(26)) for a in W)
ct=co.Counter();remaining=0
for j,s,k in zip(map(int,J[cand]),map(int,S[cand]),map(int,k2[cand])):
    r=ALL^j^s;cs=[c for c in old+new+extra if not c&j]
    ok=any(not(p&~r) and 3*(1000*k+tot)<32000 and all(any(not ((r^p)|h)&c for c in cs) for h in low) for p,tot,low in P)
    ct[k,ok]+=1
    if not ok:
        assert k==8 and any(all(not(h&~r) and all(h&c for c in cs) for h in a) for a in W)
        remaining+=1
assert ct=={(3,True):232,(4,True):164,(5,True):64,(6,True):101,(7,True):332,(8,True):505,(8,False):364}
assert remaining==364
print(sorted(ct.items()),remaining)
~~~

## Next

Restore the R918 original transversal filter only to intersect the 37 original k8 cases with the 364 raw relaxation witnesses, count any additional actual exclusions without double counting, and use phase CSP on the remaining original k8 candidates. The six witness patterns locate a concrete relaxation obstruction and avoid another round of weights on the same support bank. Continue first-support discovery for the 735 t11 and 730 t12 original k20 survivors. Do not repeat existing phase proofs. No independent review, formal Result, or native BRC attribution asserted.
