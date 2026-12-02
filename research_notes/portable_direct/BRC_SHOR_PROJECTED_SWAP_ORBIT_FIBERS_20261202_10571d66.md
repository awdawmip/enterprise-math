# BRC–Shor: projected two-band exchange orbit fibers and a pre-read stage certificate
Date 2026-12-02. Independent portable TASK_RESEARCH contribution by ChatGPT, worker 6aca19ad73b48191855f3936035e18f4, platform run 10571d66-0158-8328-aa53-e720c22a1e5a. Native researcher identity and Activity association unconfirmed. No formal Task claim, Result, or Review. Mother OBJ-BRC-SHOR-EXACT-ALLOCATION-COST-20261002.

## Frozen scope and provenance
- Prior durable R6 support extension note: 460a8f225c3e99f57c8e334e3772a0feec1252a5:research_notes/portable_direct/2026-12-01_r6_brc_shor_support_extension.md (blob 3f82e268c0355e79c74944becb3820fff9b7adfd, original author EM-DIRECT-780BBE / RA-0ABD84561C86E53067DB0322).
- Exact taskbook TP2-61935F6466C4DE64B801, 7a19cc17df741f4f41277b9b60484009dccc4dd3:research_tasks/RS-BRC-SHOR-PROJECTED-ALLOCATION-CERTIFICATE-20261002.md (blob 2aee657a9dcadb67ecc897d5a1a8a54bb62e2c38).
- S11 distinct branch: 98b1b5750901763c668d54822ea07d597b26222d:research_notes/BRC_SHOR_ALLOCATION_QUOTIENT_S11_46C44DD0_20260930.md (blob 7c2ec48be5202f34e978147bbffb53a7c9452ec5). S12 distinct branch: f70fffa56cad8d2e993276222df4c27fcc709967:research_notes/BRC_SHOR_EFFECT_CERT_S12_6B33B2CEAEBC_20260930.md (blob 29bf78d9050cd99e10364f43db1a434bcdf4c8a8).
- S14: 56a33d993bc05f53e942b106c61251a60d26a109:research_notes/BRC_SHOR_ONLINE_CALIBRATION_S14_9EB73CFB_20260930.md (blob 28ee28d364a3443a04fe5e8da8f8d483067919cc).
- Original fixed 48-request plan SHA256 dd5b37bd2887317335cb3443c8df03148ea21508e92d0fcc406e88e119087339, parent budgets 65000/195000, 10752 joint rows, original BRC/Ring correctness observer and all previous negative timing results remain unchanged. Current P000, worldview, portable and typed BRC-only constraint read. This contribution concerns management metadata alone, not scientific BRC state. No new scientific input or classical propagation; no original native BRC execution.
- Default-branch GitHub searches for allocation_dp.py and quotient_certificate.py returned no matches in this run. The original code SHA256s remain 4e2a88103fbec9ace91adcf18eef5dfdf4af469348470f7faac8d38b490a8338 and 74eb5ef380affc0998c51b767750faad4cbebc07d254ccb87152518c5f7e3f67; no assertion that original bytes are absent or reconstructed. Both code recovery and original T6 executable checker remain outstanding.

## 1. Exact projection of exchange orbits
Let a fixed oriented two-band family have identical complete band types with a specified bijection of source descriptors between bands. Each band has n active optional keys U and m omitted optional keys M. Fixed free/cached metadata, legal domain and complete joint management observer must be equivariant under one *simultaneous* exchange of bands; the final scalar target or retained joint signature must be invariant (or retain the orientation/action needed to reconstruct it). The active union support is exchange-stable and observer descent through it has been proved by the R6 DAG rule. Cost and additional constraints must either be invariant and descend or have their exact fibers retained. Never swap a subexpression or candidate independently; no implication about actual scientific frequency state. All cardinalities below use the maximal domain |a|=k, 0<=k<=min(4,2(n+m)) (formulas in fact hold at any legal k). Additional legality requires separate proof.

Write S,T for active subsets in the two labeled bands. The legal projected domain is precisely l<=|S|+|T|<=h, where l=max(0,k-2m), h=min(k,2n). Proof is the R6 extension theorem: any such pair can fill d=k-|S|-|T| optional slots from the 2m omitted labeled keys. The projection commutes with swap, hence the image on full exchange orbits is precisely all unordered pairs {S,T} obeying this interval. Every orbit has a concrete labeled extension: pick a deterministic representative order and the first d omitted keys. The oriented projected count L=sum_{r=l}^h binom(2n,r), and the swap-fixed count F=sum_{l<=2i<=h} binom(n,i). Burnside yields H=(L+F)/2. Distinct equal-size masks are counted separately and cannot be replaced by their sizes.

## 2. Orbit fiber multiplicity and stabilizer correction (new combination)
For any projected unordered pair with d=k-|S|-|T| and V=binom(2m,d), put W=1_{d even} binom(m,d/2).
- If S!=T: every full orbit projecting to {S,T} has exactly one representative over a fixed orientation (S,T), because swapping changes the active ordered pair. Thus the number of full exchange orbits in this fiber is V, and the number of labeled full allocations is 2V.
- If S=T: swap preserves the oriented active pair. Its action on omitted subsets fixes precisely identical omitted masks, possible only for even d and counted by W. Burnside gives (V+W)/2 full orbits, and V labeled full allocations.

This distinction is necessary: one cannot divide every oriented multiplicity by two, nor use V for every projected orbit. The sum of labeled fiber multiplicities is binom(2(n+m),k); the sum of full-orbit multiplicities is [binom(2(n+m),k)+1_{k even}binom(n+m,k/2)]/2. Both equalities also follow from the partition by projected orbit. For S=T,d=0, the fiber contains one orbit and one labeled allocation; the naive V/2 rule gives a noninteger. For asymmetric S!=T,d=0, there is one orbit but two labeled allocations. These are distinct counting measures, not interchangeable. This retains the exact omitted residual capacity, label and stabilizer information without expanding all extensions.

If an invariant scalar observer e descends, min over the full allocation domain equals min over projected orbits with the minimum of the full charged cost over each fiber. If cost is not swap-invariant, evaluate both orientations in an off-diagonal fiber (or an exactly equivalent representation of their min); diagonal fibers keep the single oriented cost optimization. Additive omitted key costs are minimized by selecting d cheapest labeled keys, with orientation-dependent active cost included before comparing. Invariant costs make the two off-diagonal minima equal by bijection. Several cost coordinates must retain joint feasible extrema/witnesses rather than coordinatewise minima. Proof: partition by orbit, then minimize inside each fiber; R6 exchange argument for additive fees applies separately to each oriented fiber. Counterexample to dropping orientation: n=1,m=0,k=1, e=constant, cost of selecting band 1 key 9 and band 2 key 1. One projected orbit, but one arbitrary representative can report 9 instead of 1. Thus identical band sizes or free masks alone do not license cost quotient. Also if the target distinguishes left and right, the same example with e=indicator of left selection shows observer descent fails. No scientific state quotient follows.

## 3. Read-before-expansion certificate with exact profile participation
A profile of size i participates iff there is a partner size j in [0,n] and omitted fill in [0,2m] with i+j+d=k. Thus exactly max(0,k-2m-n)<=i<=min(k,n). Let A be the sum of binom(n,i) on this interval. This is sharper than generating all size<=k profiles when capacity is nearly full.
Use one shared profile table only when full type and active descriptor semantics match. Generate these profiles once, with size and stable total-order ID; enumerate compatible size buckets (i<=j), generating all cross-size pairs or the upper triangle on equal-size buckets. Filter bucket pairs by l<=i+j<=h before any pair expansion; emit each canonical pair once. This is a constructive H-terminal traversal; no full Cartesian expansion followed by rejection. A conservative count in the R6/S12 named unit model is P=A, J<=A+H, Q=H, so P+J+Q<=2A+2H. The attachment bound A suffices when each profile is visited once as first element, with compatible partner buckets indexed. Bucket checks, seeking/indexing, metadata validation, witness construction, DAG nodes and actual operation costs remain separately charged. If computing both orientations of an asymmetric cost requires extra folds, the gate must be increased or the costs handled with a separately bounded exact routine; 2A+2H is not an unconditional total cost guarantee. Unknown support, unmatched band types, unproved simultaneous swap, or incomplete charge coverage means retain distinctions or fall back safely.
Compared with the earlier oriented bound 3A+2L (two separately generated identical tables), this bound saves A+L-F units. This follows by substituting 2H=L+F. It is strictly positive except trivial degenerate cases; savings are relative to the declared conservative oriented implementation, not necessarily an optimized one. The S12 existing unprojected exchange method is not new: the incremental result here is its composition with active-support projection, exact residual-fill lower bound and orbit-stabilizer fiber multiplicity. No claim that this is a novel general Burnside theorem.

Synthetic example: each band has 12 optional keys, n active and m=12-n omitted, k=4. The raw labeled domain contains binom(24,4)=10626 allocations. Table columns: n,A,L,F,H,oriented bound,exchange bound.
4 | 16 | 163 | 11 | 87 | 374 | 206
5 | 31 | 386 | 16 | 201 | 865 | 464
6 | 57 | 794 | 22 | 408 | 1759 | 930
7 | 99 | 1471 | 29 | 750 | 3239 | 1698
8 | 163 | 2517 | 37 | 1277 | 5523 | 2880
9 | 256 | 4048 | 46 | 2047 | 8864 | 4606
At n=8, the previous oriented support certificate 5523 fails the 4096 stage gate, but the simultaneous exchange certificate 2880 passes (with 1216 margin). At n=9 even this certificate fails (4606); this is not a lower bound on all algorithms. This synthetic threshold extension is not a measured rescue of the actual S12 raw7157 pack (reported 5006 bound, no actual rescue). Its actual supports and exchange/fee assumptions still require original code and frozen pre-read descriptors. All prior actual negative results remain in force.

## 4. Exact independent metadata verification
V8 exact integer enumeration of all 117 domains n,m=0..4, k=0..min(4,2(n+m)), enumerating 10485 labeled full allocations and 5405 full exchange orbits across domains. For each full allocation use explicit bitmasks and canonical ordering of complete masks, independently tally the projected fiber; compare to both closed formulas, feasible domain, exact profile participation and totals. 1245 nonempty projected orbit fibers, 6468 assertions passed. Binomial arithmetic BigInt; mask universe at most 8 keys per band. Synthetic table verified by exact binomial arithmetic; no native or classical propagation. Finite enumeration checks the combinatorial theorem, not the original candidate evaluator or S11/S12 implementations. Reproduction code below; execute check(). No scientific state arithmetic is implemented.

```js
function check(){
const pc=x=>{let n=0;while(x){x&=x-1;n++}return n};
const C=(n,k)=>{if(k<0||k>n)return 0n;let r=1n;for(let i=1;i<=k;i++)r=r*BigInt(n-i+1)/BigInt(i);return r};
const key=(a,b)=>a<=b?a+":"+b:b+":"+a;
let domains=0,orbits=0,patterns=0,assertions=0,fullAlloc=0;
const eq=(x,y,msg)=>{assertions++;if(x!==y)throw Error(msg+" "+x+" != "+y)};
for(let n=0;n<=4;n++)for(let m=0;m<=4;m++)for(let k=0;k<=Math.min(4,2*(n+m));k++){
 domains++;
 const w=n+m,mask=(1<<n)-1,limit=1<<w,lo=Math.max(0,k-2*m),hi=Math.min(k,2*n);
 const tally=new Map(),ori=new Map(),fullSeen=new Set();
 for(let a=0;a<limit;a++)for(let b=0;b<limit;b++){
 if(pc(a)+pc(b)!==k)continue;
 fullAlloc++;const p=a&mask,q=b&mask,id=key(p,q);
 ori.set(id,(ori.get(id)||0n)+1n);
 const fid=key(a,b);if(fullSeen.has(fid))continue;fullSeen.add(fid);
 tally.set(id,(tally.get(id)||0n)+1n);
 }
 orbits+=fullSeen.size;
 let count=0n,raw=0n,orb=0n;
 const prof=new Set();
 for(let p=0;p<=mask;p++)for(let q=p;q<=mask;q++){
 const r=pc(p)+pc(q),d=k-r,id=key(p,q);
 if(r<lo||r>hi){eq(tally.has(id),false,"illegal projected orbit");continue;}
 patterns++;count++;prof.add(p);prof.add(q);
 const v=C(2*m,d),fixed=d%2===0?C(m,d/2):0n;
 const x=p===q?(v+fixed)/2n:v;
 const y=(p===q?1n:2n)*v;
 eq(tally.get(id),x,"orbit fiber");eq(ori.get(id),y,"oriented fiber");
 orb+=x;raw+=y;
 }
 let L=0n,F=0n,A=0n;
 for(let r=lo;r<=hi;r++){L+=C(2*n,r);if(r%2===0)F+=C(n,r/2)}
 for(let r=Math.max(0,k-2*m-n);r<=Math.min(k,n);r++)A+=C(n,r);
 const H=(L+F)/2n;
 eq(count,H,"projected orbits");eq(BigInt(prof.size),A,"profile participation");
 eq(raw,C(2*w,k),"oriented total");
 eq(orb,(C(2*w,k)+(k%2===0?C(w,k/2):0n))/2n,"orbit total");
 eq(BigInt(fullSeen.size),orb,"enumerated total");
 }
 let examples=[];
 for(let n=4;n<=9;n++){
 const m=12-n,k=4,lo=Math.max(0,k-2*m),hi=Math.min(k,2*n);
 let A=0n,L=0n,F=0n;
 for(let i=Math.max(0,k-2*m-n);i<=Math.min(k,n);i++)A+=C(n,i);
 for(let r=lo;r<=hi;r++){L+=C(2*n,r);if(r%2===0)F+=C(n,r/2)}
 const H=(L+F)/2n;
 examples.push([n,Number(A),Number(L),Number(F),Number(H),Number(3n*A+2n*L),Number(2n*A+2n*H)]);
 }
 return {domains,orbits,patterns,assertions,fullAlloc,examples};
}
```
Observed output:
```json
{
  "domains": 117,
  "orbits": 5405,
  "patterns": 1245,
  "assertions": 6468,
  "fullAlloc": 10485,
  "examples": [
    [
      4,
      16,
      163,
      11,
      87,
      374,
      206
    ],
    [
      5,
      31,
      386,
      16,
      201,
      865,
      464
    ],
    [
      6,
      57,
      794,
      22,
      408,
      1759,
      930
    ],
    [
      7,
      99,
      1471,
      29,
      750,
      3239,
      1698
    ],
    [
      8,
      163,
      2517,
      37,
      1277,
      5523,
      2880
    ],
    [
      9,
      256,
      4048,
      46,
      2047,
      8864,
      4606
    ]
  ]
}
```

## 5. Next problem and status
Recover original source packages by their fixed SHA256; inspect exact actual candidate dependency DAG, band type map and legal key/fill/charge observers. Apply the union-support and exchange-stability checks without reading any new scientific payload; compute pre-expansion bound and verify the real common witness and effect equality using existing T6 checker. Only then compare the same frozen 48 requests and total charged cost as taskbook requires. A synthetic pass is not actual speedup, Shor improvement, general order finding, or factorization. Status AUTHOR_ANALYTIC_PROOF / AUTHOR_EXACT_METADATA_ENUMERATION / CONDITIONAL_OBSERVER_DESCENT / NOT_REVIEWED / NATIVE_RUNTIME_NOT_RERUN. No formal authority or closure. Owner query equal-share-10571d66-owner-inventory returned SUCCEEDED, INV-5a86196c347b18f9d4c46c8c2732f260 as of 2026-12-02T03:19:03.653354Z, RUNNING filter empty; global counts total 552. This is a read snapshot, not current write authority. Independent portable no protected Task mutation.
