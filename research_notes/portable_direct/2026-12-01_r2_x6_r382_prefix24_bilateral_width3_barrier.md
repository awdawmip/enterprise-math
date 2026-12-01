# X6 R382 — prefix [0,24], bilateral width-three anchor barrier

2026-12-01. Independent informed TASK_RESEARCH, author proof and exact computation; NOT_REVIEWED. Static auxiliary observer algebra, not a native dynamics or typed BRC run. Full joint-observer bank retained. No scientific repin or change to P000. Global canonical main entry blobs 25ae05640c7920104820dba91a1df5e9fafca25e and 108cd58e0458070b5f1a8171d2f66c8c3d0aa613 matched immutable snapshot 51f33e387aa33efb89d181fffc13b8bba760758c. Global P000 V4 770e1b157fc10aab7b25d80c2cd52d6fcd07c9dc, Source V5 bcc2590d3168a28f72e8b9f0f9b1f76faadcd488, ACTIVE worldview human and machine, foundation startup, applicable role, method, continuation and portable rules retrieved. Native original read r2-20261201-1312-x6-read SUCCEEDED at 2026-12-01T05:12:43.620074Z, Source 54fb0c00ced61aa03f38e421af86d36e8dd0e1f6; NO_CANONICAL_PUBLICATION_DIRECTORY, native operational/owner view not evaluated, execution_authorized=false. Identity and Activity unconfirmed, no shared task mutation, no new identity.

Parent b2e70ab6d97e1070c5ed8efa8e1bc7c75679308c:research_notes/portable_direct/2026-12-01_r2_x6_r381_prefix23_mixed_width3_transversals.md, blob 266a9bc8aaf7a7e5a12f539dbbc843b9fae34572 matched current main. R380 ff64d876ef4312fd697af5957c8214e26832e530:research_notes/portable_direct/2026-12-01_r2_x6_r380_prefix22_anchor_width_barrier.md supplies the other three bases.

Frozen inputs a,b,c,d (each exact blob verified):
- 134ba0c52f817fddfbd9afd1a0129513e1999688:research_notes/portable_direct/2026-11-30_r2_x6_r354_first11_closure_cross_parent_witness.md (74919f1ff542f7d56ecb2f55025909937bd2506f)
- f9ef48c530bd2655a0df5a63affd0fdec2167977:research_notes/portable_direct/2026-11-30_r2_x6_r362_prefix02_exact_event_sweep.md (defe86f57fbb7bd577f8c929ee70bd03547b005c)
- dcc3f4fdeffa7b876d5870ddf494b37a902990fe:research_notes/portable_direct/2026-11-30_r2_x6_r365_prefix05_cross_pencil_endpoint_certificates.md (06d85e3cbc2d264cab8beed928498968b5db5b06)
- 9b1aed88a5ee8ba8c3b11b90bc9984d9b9b2513b:research_notes/portable_direct/2026-11-30_r2_x6_r368_prefix08_chamber_local_selective_refinement.md (d66377939827670c70fb4375e90ac7f745b035e8)

## 1. Exact classification

All 325 four-sets [0,24,k,l], 25<=k<l<=50: 71 collinear exclusions, 254 admissible pencils, all initial forced residual rejection. cap=8198 rec=827 open=0 chambers=9025 distinct=8972 checks=674871 calls=2012 hits=689 cross=646 comp=65195 added=132. No hard pencil, fallback or surviving sample. Executed first JS fence of d with a,b,c, replacing "let k=9;k<51;k++" with "let k=25;k<51;k++" and "sets.push([0,8,k,l])" with "sets.push([0,24,k,l])". Cumulative admissible closed=16201=15947+254; geometry exclusions 22323 already globally counted; remaining 211376 of 249900. Mother 1<=K6<=2 unchanged.

## 2. All six anchor witnesses now pass width three

Use the R381 signed transversal lemma, including empty flip and empty opposite-side test. Enumerate all positive triples and all hitting sets of cardinalities 0 through first successful k<=3. Fresh recurrence cache for discovery and verification. Exact BigInt.

New base C (R380 row 2, Z=[0,18,19,25]): U=202c0102c866a208088ffc034 V=1cd34cfc328010a4f30001fca, h=26, 2600 triples, zero failures, opposite side passes. Minimum repair 0; 2372858 successor capacity checks for scan, 2372858 for fresh recheck (2600 positive + 1 negative).

New base D (R380 row 268, Z=[0,18,35,41]): U=2c1100c866a219088ffc034 V=1dd34cfc30001024f30003fca, h=26, 2600 triples, 3 bad masks:
800000000800000000001
2000800000000000000000001
2000800000000800000000000
Scan checks 2047735. No empty hitting set. Exactly one size-one hitting set, mask 800000000000000000000, germ 41->6; passes opposite residual (18 checks). Hence minimum repair exactly 1. Fresh recheck of 2300 positive triples and one negative singleton: all pass, 1979894 checks.

New base E (R380 row 205, Z=[0,18,30,34]): U=200c1102c0662219088ffc034 V=1cc34cfc328010a4f30000fca, h=28, 3276 triples, zero failures, opposite side passes. Minimum repair 0; 2079999 checks for scan and 2079999 for fresh recheck (3276 positive + 1 negative).

All six width-three witnesses now established (old three in R380/R381, new three above). Each has r>=4. This is width-relaxation SAT, not full F5 feasibility or geometric realizability.

## 3. Bilateral anchor barrier

Lemma (both relative orientations): let A=(U0,V0) be a fixed partial base; let B_i=(U_i,V_i) be a finite family on the same germ universe and recurrence. Set B_i^+=(U_i,V_i), B_i^-=(V_i,U_i). A common-base refutation of width w for a cluster with A and any chosen oriented rows uses the componentwise intersection of their fixed signs. If each orientation of each row either contains A or has a width-w SAT witness on A intersect B_i^s, then any cluster whose intersection strictly restricts A has a width-w SAT witness. Proof: a strict restriction implies at least one oriented row fails to contain A. The cluster intersection restricts that pair intersection, so transport its SAT completion by the R379/R380 monotonicity. If a witness is on the reversed base, swap its full completion, using symmetry of the same residual predicate on both signs. This exhausts arbitrary mixtures of relative orientation choices, not just the greedy alignment. It does not exclude proofs with a different anchor or larger width.

Exact experiment: rebuild all 319 oriented R376 gaps with frozen inputs and R379 greedy alignment. Test both relative orientations (preferred, opposite), against the six bases and their global reversals by componentwise inclusion. Preferred has 3 rows containing anchor and 316 additional rows; opposite has 0 containing anchor and 319 other rows. Results per base in order (preferred gross/new, opposite gross/new): 228/228,18/18; 10/10,285/279; 46/15,15/4; 71/8,97/16; 265/53,24/0; 6/2,187/2. Union preferred 316, opposite 319, remaining zero on both. Thus all 635 additional row/orientation routes have width-three SAT witnesses by transport; 3 original oriented rows contain the anchor. All strict-intersection extensions of the R378 anchor within this 319-row family, under either sign alignment for each row, fail as width-three common-base proof routes. This extends R380/R381 from fixed alignment and partial rank-three coverage. No new geometric exclusions from this experiment; all 319 gaps already geometrically excluded in R376. Adaptive experiment, not independent holdout.

## 4. Reproduction

Let fence(s) extract the first JS fence. For the repair run use base=fence(a).split(" const col=")[0], then new Function(base+repair)(). Actual executed repair body follows.

```js

{
const all=(1n<<98n)-1n, B=[["202c0102c866a208088ffc034","1cd34cfc328010a4f30001fca"],["2c1100c866a219088ffc034","1dd34cfc30001024f30003fca"],["200c1102c0662219088ffc034","1cc34cfc328010a4f30000fca"]];const hx=x=>x.toString(16), out=[];
function comb(a,k,fn,i=0,m=0n){if(!k){fn(m);return}for(let j=i;j<=a.length-k;j++)comb(a,k-1,fn,j+1,m|a[j])}
function pc(x){let n=0;while(x){x&=x-1n;n++}return n}
for(let [us,vs] of B){memo=Array.from({length:6},()=>new Map());let start=checks,u=BigInt("0x"+us),v=BigInt("0x"+vs),H=germs.filter(g=>g[2]&(all^u^v)).map(g=>g[2]),bad=[],n=0;
if(!can(v,5))throw Error("opposite base");
comb(H,3,m=>{n++;if(!can(u|m,5))bad.push(m)});
let posChecks=checks-start,res=[],winner=null;
for(let k=0;k<=3;k++){let hits=0,passed=0,s=checks;comb(H,k,m=>{if(!bad.every(b=>b&m))return;hits++;if(can(v|m,5)){passed++;if(winner===null)winner=m}});res.push({k,hits,passed,checks:checks-s});if(winner!==null)break}
let verify=null;if(winner!==null){memo=Array.from({length:6},()=>new Map());let s=checks,positive=H.filter(b=>!(b&winner)),negative=H.filter(b=>b&winner),p=0,q=0;comb(positive,Math.min(3,positive.length),m=>{p++;if(!can(u|m,5))throw Error("positive recheck")});comb(negative,Math.min(3,negative.length),m=>{q++;if(!can(v|m,5))throw Error("negative recheck")});verify={flip:hx(winner),germs:germs.filter(g=>g[2]&winner).map(g=>g.slice(0,2)),p,q,checks:checks-s}}
out.push({u:us,v:vs,h:H.length,n,bad:bad.map(hx),posChecks,res,verify})}return out;
}
}return run(P,E,N,0,0,0);
```

Coverage: regenerate rows from fence(d) by replacing "let k=9;k<51;k++" with "let k=19;k<51;k++", "sets.push([0,8,k,l])" with "sets.push([0,18,k,l])"; truncate at "const hard=rs.filter" and append:
```js
return rs.filter(r=>r.open).flatMap(r=>r.gaps.map((g,i)=>({z:r.z,i,u:g.pos.toString(16)})));
```
Then rows=new Function("a","b","c",code)(a,b,c); run new Function("input",base+coverage)(rows), with actual executed coverage body:

```js

{const all=(1n<<98n)-1n,pc=x=>{let n=0;while(x){x&=x-1n;n++}return n};
const u0=0x202c1102c866a219088ffc034n,v0=0x1dd34cfc328010a4f30003fcan;
const B=[["202c0102c866a208088ffc034","1dd34cfc32801024f30003fca"],["20281102c8622219088ffc034","1dd34cfc328010a4f30003fca"],["20201102c862a219088ffc034","1dd34cfc32801024f30003fca"],["202c0102c866a208088ffc034","1cd34cfc328010a4f30001fca"],["2c1100c866a219088ffc034","1dd34cfc30001024f30003fca"],["200c1102c0662219088ffc034","1cc34cfc328010a4f30000fca"]].map(([u,v])=>[BigInt("0x"+u),BigInt("0x"+v)]);
const R=secondStart.map(r=>{let a=BigInt("0x"+r.u),h=germs.reduce((s,[x,y,b])=>r.z.includes(x)?s|b:s,0n),b=all^h^a;let flip=pc(u0&a)+pc(v0&b)<pc(u0&b)+pc(v0&a);if(flip)[a,b]=[b,a];return {...r,u:u0&a,v:v0&b,ur:u0&b,vr:v0&a}});
const sub=(u,v,a,b)=>(u&a)===u&&(v&b)===v;
const covered=new Set(),rev=new Set(),out=[];let orig=0,revOrig=0;
for(let r of R){if(r.u===u0&&r.v===v0)orig++;if(r.ur===u0&&r.vr===v0)revOrig++}
for(let [u,v] of B){let hits=0,before=covered.size,rb=rev.size,rhits=0;R.forEach((r,i)=>{if(r.u!==u0||r.v!==v0){if(sub(r.u,r.v,u,v)||sub(r.u,r.v,v,u)){hits++;covered.add(i)}}if(r.ur!==u0||r.vr!==v0){if(sub(r.ur,r.vr,u,v)||sub(r.ur,r.vr,v,u)){rhits++;rev.add(i)}}});out.push({hits,new:covered.size-before,rhits,rnew:rev.size-rb})}
return {rows:R.length,orig,revOrig,out,covered:covered.size,reverse:rev.size,remaining:R.length-orig-covered.size,reverseRemaining:R.length-revOrig-rev.size};} }return run(P,E,N,0,input,0);
```

Next: prefix [0,25]. Retire width<=3 strict-intersection growth of the fixed anchor for all orientations on this family; choose independently seeded clusters or a higher-width witness study rather than retrying the closed route. Preserve exact input and scope. Activity association and independent mathematical review pending.
